"""Generate candidate answers and grade them.

Results are stored as one JSON file per answer and per grade, so runs are resumable:
existing files are skipped, and ``--limit`` lets a long run be done in short batches.

    results/<run>/answers/<task>/<candidate>/s01.json
    results/<run>/grades/<task>/<candidate>/s01__<grader>.json
    results/<run>/ledger.jsonl
"""

from __future__ import annotations

import json
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, replace
from pathlib import Path

from .client import APIError, ChatClient
from .config import ModelSpec
from .ledger import BudgetExceeded, Ledger
from .tasks import Task
from .validate import parse_assessment


@dataclass
class Job:
    kind: str  # "answer" or "grade"
    task: Task
    candidate: str
    sample: int
    path: Path
    model: ModelSpec
    answer_path: Path | None = None


# --------------------------------------------------------------------------------------
# Paths
# --------------------------------------------------------------------------------------
def answer_path(run_dir: Path, task_id: str, candidate: str, sample: int) -> Path:
    return run_dir / "answers" / task_id / candidate / f"s{sample:02d}.json"


def grade_path(run_dir: Path, task_id: str, candidate: str, sample: int, grader: str) -> Path:
    return run_dir / "grades" / task_id / candidate / f"s{sample:02d}__{grader}.json"


def existing_answers(run_dir: Path) -> list[tuple[str, str, int, Path]]:
    out = []
    for p in sorted((run_dir / "answers").glob("*/*/s*.json")):
        out.append((p.parent.parent.name, p.parent.name, int(p.stem[1:]), p))
    return out


# --------------------------------------------------------------------------------------
# Message building
# --------------------------------------------------------------------------------------
def render_exchange(messages: list[dict]) -> str:
    parts, turn = [], 0
    for m in messages:
        if m["role"] == "user":
            turn += 1
            parts.append(f"### Student (turn {turn})\n\n{m['content']}")
        elif m["role"] == "assistant":
            parts.append(f"### Assistant (turn {turn})\n\n{m['content']}")
    return "\n\n".join(parts)


def grader_messages(task: Task, exchange: list[dict], instructions: str, framework: str) -> list[dict]:
    pitfalls = "\n".join(f"- {pid}" for pid in task.pitfall_ids)
    user = (
        f"# Grading sheet\n\n{task.grading_sheet}\n\n"
        f"# Reference answer\n\n{task.reference}\n\n"
        f"# Exchange to grade\n\n{render_exchange(exchange)}\n\n"
        f"# Known pitfalls to report (all of them)\n\n{pitfalls}\n\n"
        "Return the JSON assessment now."
    )
    return [{"role": "system", "content": f"{instructions}\n\n---\n\n{framework}"}, {"role": "user", "content": user}]


# --------------------------------------------------------------------------------------
# Runner
# --------------------------------------------------------------------------------------
class Runner:
    def __init__(self, client: ChatClient, run_dir: Path, ledger: Ledger, grading_dir: Path, workers: int = 4):
        self.client = client
        self.run_dir = run_dir
        self.ledger = ledger
        self.instructions = (grading_dir / "GRADER_INSTRUCTIONS.md").read_text(encoding="utf-8")
        self.framework = (grading_dir / "FRAMEWORK.md").read_text(encoding="utf-8")
        self.workers = workers
        self._lock = threading.Lock()

    # ---- planning -------------------------------------------------------------------
    def answer_jobs(self, tasks: list[Task], candidates: list[ModelSpec], samples: int) -> list[Job]:
        jobs = []
        for t in tasks:
            for m in candidates:
                for s in range(1, samples + 1):
                    p = answer_path(self.run_dir, t.id, m.alias, s)
                    if not p.exists():
                        jobs.append(Job("answer", t, m.alias, s, p, m))
        return jobs

    def grade_jobs(
        self,
        tasks: list[Task],
        graders: list[ModelSpec],
        candidates: list[str] | None = None,
        samples: list[int] | None = None,
    ) -> list[Job]:
        by_id = {t.id: t for t in tasks}
        jobs = []
        for task_id, cand, sample, apath in existing_answers(self.run_dir):
            if task_id not in by_id or (candidates and cand not in candidates):
                continue
            if samples and sample not in samples:
                continue
            for g in graders:
                p = grade_path(self.run_dir, task_id, cand, sample, g.alias)
                if not p.exists():
                    jobs.append(Job("grade", by_id[task_id], cand, sample, p, g, apath))
        return jobs

    # ---- execution ------------------------------------------------------------------
    def run(self, jobs: list[Job], limit: int | None = None) -> dict:
        jobs = jobs[:limit] if limit else jobs
        summary = {"done": 0, "failed": 0, "stopped": False, "errors": []}
        with ThreadPoolExecutor(max_workers=self.workers) as pool:
            futures = {pool.submit(self._do, j): j for j in jobs}
            for fut in as_completed(futures):
                job = futures[fut]
                try:
                    fut.result()
                    summary["done"] += 1
                except BudgetExceeded as e:
                    summary["stopped"] = True
                    summary["errors"].append(str(e))
                except (APIError, KeyError, ValueError) as e:
                    summary["failed"] += 1
                    summary["errors"].append(
                        f"{job.kind} {job.task.id}/{job.candidate}/s{job.sample} {job.model.alias}: {e}"
                    )
        summary["spent_usd"] = round(self.ledger.spent(), 6)
        return summary

    def _call(self, job: Job, messages: list[dict], purpose: str):
        with self._lock:
            self.ledger.check()
        c = self.client.complete(job.model.id, messages, job.model.settings, job.model.timeout)
        with self._lock:
            self.ledger.record(
                purpose=purpose,
                task=job.task.id,
                candidate=job.candidate,
                sample=job.sample,
                model=job.model.id,
                prompt_tokens=c.prompt_tokens,
                completion_tokens=c.completion_tokens,
                cost_usd=c.cost_usd,
                finish_reason=c.finish_reason,
            )
        return c

    def _do(self, job: Job) -> None:
        if job.kind == "answer":
            self._answer(job)
        else:
            self._grade(job)

    def _answer(self, job: Job) -> None:
        if job.task.max_tokens:
            limit = max(job.model.settings.get("max_tokens", 0), job.task.max_tokens)
            job.model = replace(job.model, settings={**job.model.settings, "max_tokens": limit})
        messages: list[dict] = []
        turns = []
        for i, user_text in enumerate(job.task.user_turns(), start=1):
            messages.append({"role": "user", "content": user_text})
            c = self._call(job, messages, f"answer-turn{i}")
            messages.append({"role": "assistant", "content": c.text})
            turns.append(
                {
                    "turn": i,
                    "served_model": c.model,
                    "prompt_tokens": c.prompt_tokens,
                    "completion_tokens": c.completion_tokens,
                    "cost_usd": c.cost_usd,
                    "finish_reason": c.finish_reason,
                }
            )
        _write(
            job.path,
            {
                "task": job.task.id,
                "candidate": job.candidate,
                "model": job.model.id,
                "settings": job.model.settings,
                "sample": job.sample,
                "messages": messages,
                "turns": turns,
                "truncated": any(tr["finish_reason"] == "length" for tr in turns),
            },
        )

    def _grade(self, job: Job) -> None:
        answer = json.loads(job.answer_path.read_text(encoding="utf-8"))
        msgs = grader_messages(job.task, answer["messages"], self.instructions, self.framework)
        c = self._call(job, msgs, f"grade-{job.model.alias}")
        a = parse_assessment(c.text, job.task.pitfall_ids)
        _write(
            job.path,
            {
                "task": job.task.id,
                "candidate": job.candidate,
                "sample": job.sample,
                "grader": job.model.alias,
                "grader_model": job.model.id,
                "served_model": c.model,
                "usage": {
                    "prompt_tokens": c.prompt_tokens,
                    "completion_tokens": c.completion_tokens,
                    "cost_usd": c.cost_usd,
                },
                "finish_reason": c.finish_reason,
                **a.to_dict(),
                "raw_text": c.text,
            },
        )


def _write(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)
