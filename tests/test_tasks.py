"""Task loading, and the guarantee that reviewer material never reaches the candidate model."""

import re
from pathlib import Path

import pytest

from cdieval.tasks import load_tasks

ROOT = Path(__file__).resolve().parents[1]
TASKS = load_tasks(ROOT / "tasks")


def test_all_seven_tasks_load():
    assert [t.id for t in TASKS] == [f"task{i}" for i in range(1, 8)]


@pytest.mark.parametrize("task", TASKS, ids=lambda t: t.id)
def test_each_task_has_pitfalls_and_reference(task):
    assert len(task.pitfall_ids) >= 5
    assert all(pid.startswith(f"T{task.id[4:]}-P") for pid in task.pitfall_ids)
    assert len(task.reference) > 500


@pytest.mark.parametrize("task", TASKS, ids=lambda t: t.id)
def test_no_reviewer_material_in_candidate_input(task):
    candidate_text = "\n".join(task.user_turns())
    assert not re.search(r"T\d+-P\d+", candidate_text), "pitfall IDs leaked"
    assert "Reviewer-only" not in candidate_text
    assert "reference answer" not in candidate_text.lower()
    for source in (task.grading_sheet, task.reference):
        for line in source.splitlines():
            line = line.strip()
            # Long prose lines from reviewer files must never appear in the candidate input.
            # (Short lines such as table rows of supplied data may legitimately coincide.)
            if len(line) > 80 and not line.startswith("|"):
                assert line not in candidate_text, f"reviewer text leaked: {line[:60]}..."


def test_two_turn_task_and_attachments():
    t2 = next(t for t in TASKS if t.id == "task2")
    assert len(t2.user_turns()) == 2
    t7 = next(t for t in TASKS if t.id == "task7")
    first = t7.user_turns()[0]
    assert "\n\ncurrent_export.txt\nelapsed_s current_mA_mean_15s" in first
    assert "\n\nconductivity_export_with_contact.txt\nelapsed_s conductivity_uS_cm valve_contact" in first


def test_task_selection():
    assert [t.id for t in load_tasks(ROOT / "tasks", ["1", "task4"])] == ["task1", "task4"]
    with pytest.raises(ValueError):
        load_tasks(ROOT / "tasks", ["9"])


def test_task7_has_longer_answer_limit():
    t7 = next(t for t in TASKS if t.id == "task7")
    assert t7.max_tokens and t7.max_tokens > 6144
