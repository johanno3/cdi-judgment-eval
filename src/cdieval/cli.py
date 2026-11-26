"""Command-line interface: ``cdieval plan | generate | grade | analyze | balance``."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .analyze import analyse, write_outputs
from .client import APIError, MockClient, OpenRouterClient, load_api_key
from .config import load_config, select
from .ledger import Ledger
from .runner import Runner, existing_answers
from .tasks import load_tasks

ROOT = Path(__file__).resolve().parents[2]

# Rough token assumptions for cost planning
ANSWER_OUT_TOKENS = 2500
GRADE_OUT_TOKENS = 2000


def _common(p: argparse.ArgumentParser) -> None:
    p.add_argument("--run", required=True, help="Run name; results go to results/<run>/")
    p.add_argument("--tasks", nargs="*", help="Task ids, e.g. 1 4 7 (default: all)")
    p.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)


def _exec(p: argparse.ArgumentParser) -> None:
    p.add_argument("--budget", type=float, required=True, help="Stop before total run spend exceeds this (USD)")
    p.add_argument("--limit", type=int, help="Make at most this many jobs in this invocation")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--env-file", type=Path, help="File containing OPENROUTER_API_KEY=...")
    p.add_argument("--mock", action="store_true", help="Use the offline mock client (no API calls)")


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="cdieval", description="CDI research-judgment eval")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("plan", help="Show the job matrix and an estimated cost")
    _common(p)
    p.add_argument("--models", nargs="*")
    p.add_argument("--graders", nargs="*")
    p.add_argument("--samples", type=int, default=1)
    p.add_argument("--env-file", type=Path, help="Use live OpenRouter prices if a key is available")

    p = sub.add_parser("generate", help="Generate candidate answers")
    _common(p)
    _exec(p)
    p.add_argument("--models", nargs="*")
    p.add_argument("--samples", type=int, default=1)

    p = sub.add_parser("grade", help="Grade existing answers")
    _common(p)
    _exec(p)
    p.add_argument("--graders", nargs="*")
    p.add_argument("--candidates", nargs="*", help="Only grade answers from these candidate aliases")
    p.add_argument("--samples-only", nargs="*", type=int, help="Only grade these sample numbers, e.g. 1 or 2 3")

    p = sub.add_parser("analyze", help="Write analysis tables and summary.md")
    _common(p)
    p.add_argument("--samples-only", nargs="*", type=int, help="Only use these sample numbers")
    p.add_argument("--graders", nargs="*", help="Only use grades from these graders")
    p.add_argument("--name", default="analysis", help="Output folder name under results/<run>/")

    p = sub.add_parser("balance", help="Show usage and limit for the API key")
    p.add_argument("--env-file", type=Path)
    return ap


def _client(args):
    if getattr(args, "mock", False):
        return MockClient()
    return OpenRouterClient(load_api_key(args.env_file))


def cmd_plan(args, cfg, tasks) -> int:
    cands = select(cfg.candidates, args.models)
    graders = select(cfg.graders, args.graders)
    prices = {}
    if args.env_file:
        try:
            prices = OpenRouterClient(load_api_key(args.env_file)).model_prices()
        except APIError as e:
            print(f"(live prices unavailable: {e}; using fallback estimates)")
    grading_dir = args.root / "grading"
    fixed = len((grading_dir / "GRADER_INSTRUCTIONS.md").read_text()) + len((grading_dir / "FRAMEWORK.md").read_text())

    def cost(model_id, tin, tout):
        p = prices.get(model_id) or cfg.price(model_id)
        return (tin * p["input"] + tout * p["output"]) / 1e6

    total_a = total_g = 0.0
    print(f"{len(tasks)} tasks x {len(cands)} models x {args.samples} samples; {len(graders)} graders\n")
    print(f"{'task':<7}{'answers $':>11}{'grades $':>11}")
    for t in tasks:
        turns = t.user_turns()
        a = g = 0.0
        for m in cands:
            ctx = 0
            for u in turns:
                ctx += len(u) // 4
                a += cost(m.id, ctx, ANSWER_OUT_TOKENS) * args.samples
                ctx += ANSWER_OUT_TOKENS
            gin = (fixed + len(t.grading_sheet) + len(t.reference)) // 4 + ctx
            for gr in graders:
                g += cost(gr.id, gin, GRADE_OUT_TOKENS) * args.samples
        total_a += a
        total_g += g
        print(f"{t.id:<7}{a:>11.3f}{g:>11.3f}")
    print(f"{'total':<7}{total_a:>11.3f}{total_g:>11.3f}   = ${total_a + total_g:.2f} (estimate)")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.cmd == "balance":
        info = OpenRouterClient(load_api_key(args.env_file)).key_info()
        print(json.dumps({k: info.get(k) for k in ("label", "usage", "limit", "limit_remaining")}, indent=2))
        return 0

    cfg = load_config(args.root / "config" / "models.json")
    tasks = load_tasks(args.root / "tasks", args.tasks)
    run_dir = args.root / "results" / args.run

    if args.cmd == "plan":
        return cmd_plan(args, cfg, tasks)

    if args.cmd == "analyze":
        path = write_outputs(run_dir, analyse(run_dir, args.samples_only, args.graders), args.name)
        print(path.read_text(encoding="utf-8"))
        return 0

    ledger = Ledger(run_dir / "ledger.jsonl", args.budget)
    runner = Runner(_client(args), run_dir, ledger, args.root / "grading", workers=args.workers)
    if args.cmd == "generate":
        jobs = runner.answer_jobs(tasks, select(cfg.candidates, args.models), args.samples)
    else:
        if not existing_answers(run_dir):
            print(f"No answers in {run_dir}; run `generate` first.", file=sys.stderr)
            return 1
        jobs = runner.grade_jobs(tasks, select(cfg.graders, args.graders), args.candidates, args.samples_only)

    print(f"{len(jobs)} {args.cmd} job(s) pending; spent so far ${ledger.spent():.4f} of ${args.budget:.2f}")
    summary = runner.run(jobs, args.limit)
    print(json.dumps(summary, indent=2))
    return 0 if not summary["failed"] else 2


if __name__ == "__main__":
    sys.exit(main())
