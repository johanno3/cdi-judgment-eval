"""Append-only cost ledger with a hard budget stop."""

from __future__ import annotations

import json
import time
from pathlib import Path


class BudgetExceeded(RuntimeError):
    pass


class Ledger:
    """Records every model call in ``ledger.jsonl`` and refuses new calls past the budget.

    The budget is checked *before* each call against the cost already spent plus a
    per-call reserve, so a run stops before the limit rather than after it.
    """

    def __init__(self, path: Path, budget_usd: float | None, reserve_usd: float = 0.05):
        self.path = path
        self.budget_usd = budget_usd
        self.reserve_usd = reserve_usd
        path.parent.mkdir(parents=True, exist_ok=True)

    def entries(self) -> list[dict]:
        if not self.path.exists():
            return []
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines() if line.strip()]

    def spent(self) -> float:
        return sum(e.get("cost_usd") or 0.0 for e in self.entries())

    def check(self) -> None:
        if self.budget_usd is None:
            return
        spent = self.spent()
        if spent + self.reserve_usd > self.budget_usd:
            raise BudgetExceeded(
                f"Budget stop: spent ${spent:.4f} of ${self.budget_usd:.2f} (reserve ${self.reserve_usd:.2f} per call)."
            )

    def record(self, **entry) -> None:
        entry = {"time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), **entry}
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")
