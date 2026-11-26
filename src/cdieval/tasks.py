"""Load tasks and build the messages a candidate model sees.

Each task lives in ``tasks/<id>/`` with:

- ``task.json``   : id, title, the user turns (prompt files) and optional attachments
- prompt files    : what the candidate model sees
- attachments     : data files appended to the first turn, each introduced by its name
- ``grading.md``  : reviewer-only grading sheet
- ``reference.md``: reviewer-only reference answer

Only the prompt files and attachments are ever used to build candidate messages.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

PITFALL_ROW = re.compile(r"^\|\s*(T\d+-P\d+)\s*\|", re.MULTILINE)


@dataclass(frozen=True)
class Task:
    id: str
    title: str
    root: Path
    turns: tuple[str, ...]
    attachments: tuple[str, ...] = field(default_factory=tuple)
    max_tokens: int | None = None  # raises the answer-length limit for long tasks

    # ---- candidate-visible material -------------------------------------------------
    def user_turns(self) -> list[str]:
        """The user messages, in order. Attachments are appended to the first turn."""
        turns = [_read(self.root / name) for name in self.turns]
        if self.attachments:
            parts = [turns[0]]
            for name in self.attachments:
                parts.append(f"{name}\n{_read(self.root / name)}")
            turns[0] = "\n\n".join(parts)
        return turns

    # ---- reviewer-only material ----------------------------------------------------
    @property
    def grading_sheet(self) -> str:
        return _read(self.root / "grading.md")

    @property
    def reference(self) -> str:
        return _read(self.root / "reference.md")

    @property
    def pitfall_ids(self) -> list[str]:
        """Pitfall IDs listed in the grading sheet's 'Known pitfalls' table."""
        return PITFALL_ROW.findall(self.grading_sheet)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def load_task(root: Path) -> Task:
    meta = json.loads((root / "task.json").read_text(encoding="utf-8"))
    return Task(
        id=meta["id"],
        title=meta["title"],
        root=root,
        turns=tuple(meta["turns"]),
        attachments=tuple(meta.get("attachments", [])),
        max_tokens=meta.get("max_tokens"),
    )


def load_tasks(tasks_dir: Path, ids: list[str] | None = None) -> list[Task]:
    roots = sorted(p for p in tasks_dir.iterdir() if (p / "task.json").exists())
    tasks = [load_task(r) for r in roots]
    tasks.sort(key=lambda t: int(re.sub(r"\D", "", t.id) or 0))
    if ids:
        wanted = {_normalise(i) for i in ids}
        tasks = [t for t in tasks if t.id in wanted]
        missing = wanted - {t.id for t in tasks}
        if missing:
            raise ValueError(f"Unknown task(s): {', '.join(sorted(missing))}")
    return tasks


def _normalise(task_id: str) -> str:
    return task_id if task_id.startswith("task") else f"task{task_id}"
