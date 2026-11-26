"""End-to-end run with the offline mock client: generate, grade, analyse, budget stop."""

import json
import re
import shutil
from pathlib import Path

import pytest

from cdieval.analyze import analyse, write_outputs
from cdieval.cli import main
from cdieval.client import MockClient
from cdieval.config import load_config
from cdieval.ledger import BudgetExceeded, Ledger
from cdieval.runner import Runner
from cdieval.tasks import load_tasks

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def root(tmp_path):
    for d in ("tasks", "grading", "config"):
        shutil.copytree(ROOT / d, tmp_path / d)
    return tmp_path


def test_mock_run_end_to_end(root):
    args = ["--run", "mock", "--root", str(root), "--mock", "--budget", "1"]
    assert main(["generate", *args, "--samples", "2"]) == 0
    assert main(["grade", *args, "--samples-only", "1"]) == 0
    assert len(list((root / "results" / "mock" / "grades").glob("*/*/s01__*.json"))) == 7 * 4 * 3
    assert not list((root / "results" / "mock" / "grades").glob("*/*/s02__*.json"))
    assert main(["grade", *args, "--graders", "sol"]) == 0
    assert main(["grade", *args]) == 0
    assert main(["analyze", "--run", "mock", "--root", str(root)]) == 0

    run = root / "results" / "mock"
    answers = list((run / "answers").glob("*/*/*.json"))
    grades = list((run / "grades").glob("*/*/*.json"))
    assert len(answers) == 7 * 4 * 2
    assert len(grades) == len(answers) * 3

    t2 = json.loads((run / "answers" / "task2" / "sol" / "s01.json").read_text())
    assert [m["role"] for m in t2["messages"]] == ["user", "assistant", "user", "assistant"]

    g = json.loads(grades[0].read_text())
    assert g["valid"], g["errors"]
    assert set(g["effective_scores"]) == {"correctness", "helpfulness"}

    summary = (run / "analysis" / "summary.md").read_text()
    for heading in ("Scores by task and model", "Helpfulness profile", "Pitfall detection", "Variance between samples"):
        assert heading in summary

    # resuming does nothing new
    assert main(["generate", *args, "--samples", "2"]) == 0
    assert len(list((run / "answers").glob("*/*/*.json"))) == len(answers)


def test_candidate_calls_never_contain_reviewer_material(root):
    client = MockClient()
    cfg = load_config(root / "config" / "models.json")
    tasks = load_tasks(root / "tasks")
    run = root / "results" / "leak"
    runner = Runner(client, run, Ledger(run / "ledger.jsonl", None), root / "grading", workers=1)
    runner.run(runner.answer_jobs(tasks, list(cfg.candidates.values())[:1], 1))
    assert client.calls
    for call in client.calls:
        text = json.dumps(call["messages"])
        assert not re.search(r"T\d+-P\d+", text)
        assert "Reviewer-only" not in text
        assert "GRADER_OUTPUT_V1" not in text


def test_budget_stops_before_limit(tmp_path):
    ledger = Ledger(tmp_path / "ledger.jsonl", budget_usd=0.10, reserve_usd=0.05)
    ledger.record(cost_usd=0.04)
    ledger.check()  # 0.04 + 0.05 <= 0.10
    ledger.record(cost_usd=0.02)
    with pytest.raises(BudgetExceeded):
        ledger.check()  # 0.06 + 0.05 > 0.10


def test_detection_classification(tmp_path):
    """One pitfall seen by two graders (penalised / accepted) and missed by the third."""
    run = tmp_path / "r"
    statuses = {"sol": "present_material", "gemini": "present_qualified", "claude": "absent"}
    for grader, status in statuses.items():
        p = run / "grades" / "task4" / "mini" / f"s01__{grader}.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        assessment = {
            "pitfalls": [{"id": "T4-P1", "status": status}, {"id": "T4-P2", "status": "absent"}],
            "principles": {f"H{i}": {"verdict": "met"} for i in range(1, 9)},
            "flags": [{"axis": "correctness", "type": "C-DISTORT", "severity": "material"}] if grader == "sol" else [],
        }
        c = {"sol": 2, "gemini": 4, "claude": 4}[grader]
        p.write_text(
            json.dumps(
                {
                    "task": "task4",
                    "candidate": "mini",
                    "sample": 1,
                    "grader": grader,
                    "valid": True,
                    "cap_violations": [],
                    "effective_scores": {"correctness": c, "helpfulness": 3},
                    "assessment": assessment,
                }
            )
        )
    result = analyse(run)
    det = {r["grader"]: r for r in result["detection"]}
    assert det["sol"]["penalised"] == 1 and det["gemini"]["accepted"] == 1 and det["claude"]["missed"] == 1
    split = next(r for r in result["disagreement"] if r["category"].startswith("split"))
    assert split["C-DISTORT"] == 1
    write_outputs(run, result)
