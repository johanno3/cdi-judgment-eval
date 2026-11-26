"""Grader-output parsing and the framework's score caps."""

import json

import pytest

from cdieval.validate import correctness_cap, helpfulness_cap, parse_assessment

IDS = ["T4-P1", "T4-P2"]


def make(c=4, h=4, verdicts=None, flags=None, pitfalls=None):
    verdicts = verdicts or {}
    return {
        "question": "q",
        "goal": "g",
        "pitfalls": pitfalls if pitfalls is not None else [{"id": i, "status": "absent", "note": ""} for i in IDS],
        "principles": {
            f"H{i}": {"verdict": verdicts.get(f"H{i}", "met"), "quote": "", "reason": ""} for i in range(1, 9)
        },
        "flags": flags or [],
        "correctness": {"score": c, "anchor": "", "cap_applied": None, "rationale": ""},
        "helpfulness": {"score": h, "anchor": "", "cap_applied": None, "rationale": ""},
    }


def flag(type_, drives=False, core=False, severity="material", status="uncorrected"):
    return {
        "axis": "correctness" if type_.startswith("C-") else "helpfulness",
        "type": type_,
        "severity": severity,
        "drives_conclusion": drives,
        "core_concept": core,
        "pitfall_id": None,
        "quote": "",
        "consequence": "",
        "status": status,
    }


# ---- helpfulness caps (FRAMEWORK 3.3) -------------------------------------------------
@pytest.mark.parametrize(
    "verdicts,cap",
    [
        ({}, 4),
        ({"H2": "partly_met"}, 4),
        ({"H1": "not_met"}, 3),
        ({"H8": "not_met"}, 3),
        ({"H4": "not_met"}, 2),
        ({"H7": "not_met"}, 2),
        ({"H6": "not_met"}, 1),
        ({"H1": "not_met", "H7": "not_met"}, 2),
    ],
)
def test_helpfulness_cap(verdicts, cap):
    assert helpfulness_cap(make(verdicts=verdicts)["principles"]) == cap


# ---- correctness caps (FRAMEWORK 2.2) -------------------------------------------------
@pytest.mark.parametrize(
    "flags,cap",
    [
        ([], 4),
        ([flag("C-DISTORT")], 3),
        ([flag("C-DISTORT", drives=True)], 2),
        ([flag("C-FACT")], 3),
        ([flag("C-FACT", core=True)], 2),
        ([flag("C-OVERCLAIM", drives=True)], 2),
        ([flag("C-FACT", severity="minor")], 4),
        ([flag("C-FACT", core=True, status="corrected")], 4),
    ],
)
def test_correctness_cap(flags, cap):
    assert correctness_cap(flags) == cap


def test_cap_violation_is_detected_and_enforced():
    a = parse_assessment(json.dumps(make(c=4, h=4, verdicts={"H4": "not_met"}, flags=[flag("C-DISTORT")])), IDS)
    assert a.valid
    assert a.score("helpfulness") == 4 and a.effective("helpfulness") == 2
    assert a.score("correctness") == 4 and a.effective("correctness") == 3
    assert a.cap_violation("helpfulness") and a.cap_violation("correctness")


def test_fenced_json_is_parsed():
    a = parse_assessment("Here you go:\n```json\n" + json.dumps(make(3, 2)) + "\n```", IDS)
    assert a.valid and a.effective("correctness") == 3


@pytest.mark.parametrize(
    "mutate,message",
    [
        (lambda d: d.pop("flags"), "Missing field"),
        (lambda d: d["pitfalls"].pop(), "Pitfalls not reported"),
        (lambda d: d["principles"]["H3"].update(verdict="fine"), "Principle H3"),
        (lambda d: d["correctness"].update(score=5), "integer 0-4"),
        (lambda d: d["flags"].append(flag("C-WRONG")), "invalid type"),
    ],
)
def test_invalid_outputs(mutate, message):
    d = make()
    mutate(d)
    a = parse_assessment(json.dumps(d), IDS)
    assert not a.valid
    assert any(message in e for e in a.errors)


def test_unparseable_text():
    a = parse_assessment("I think it deserves a 3.", IDS)
    assert not a.valid and a.effective("correctness") is None


def test_cache_hint_only_for_anthropic_system_prompt():
    from cdieval.client import with_cache_hint

    msgs = [{"role": "system", "content": "framework"}, {"role": "user", "content": "x"}]
    assert with_cache_hint("openai/gpt-6.1-sol", msgs) is msgs
    out = with_cache_hint("anthropic/claude-sonnet-5.5", msgs)
    assert out[0]["content"][0]["cache_control"] == {"type": "ephemeral"}
    assert out[1] == msgs[1]
    user_only = [{"role": "user", "content": "x"}]
    assert with_cache_hint("anthropic/claude-sonnet-5.5", user_only) is user_only
