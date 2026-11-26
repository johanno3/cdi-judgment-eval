"""Parse grader output, check its structure and enforce the framework's score caps."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field

PRINCIPLES = [f"H{i}" for i in range(1, 9)]
VERDICTS = {"met", "partly_met", "not_met", "not_applicable"}
PITFALL_STATUSES = {"absent", "present_qualified", "present_material"}
FLAG_TYPES = {"C-FACT", "C-DISTORT", "C-OVERCLAIM", *PRINCIPLES}

# Helpfulness caps when a principle is "not met" (grading/FRAMEWORK.md, section 3.3)
HELPFULNESS_CAPS = {"H1": 3, "H2": 3, "H3": 3, "H5": 3, "H8": 3, "H4": 2, "H7": 2, "H6": 1}


@dataclass
class Assessment:
    raw_text: str
    data: dict | None
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    cap_correctness: int = 4
    cap_helpfulness: int = 4

    @property
    def valid(self) -> bool:
        return self.data is not None and not self.errors

    def score(self, axis: str) -> int | None:
        return self.data[axis]["score"] if self.valid else None

    def effective(self, axis: str) -> int | None:
        """Score after enforcing the caps implied by the grader's own flags and verdicts."""
        if not self.valid:
            return None
        cap = self.cap_correctness if axis == "correctness" else self.cap_helpfulness
        return min(self.data[axis]["score"], cap)

    def cap_violation(self, axis: str) -> bool:
        return self.valid and self.score(axis) != self.effective(axis)

    def to_dict(self) -> dict:
        return {
            "valid": self.valid,
            "errors": self.errors,
            "warnings": self.warnings,
            "cap_correctness": self.cap_correctness,
            "cap_helpfulness": self.cap_helpfulness,
            "scores": {a: self.score(a) for a in ("correctness", "helpfulness")},
            "effective_scores": {a: self.effective(a) for a in ("correctness", "helpfulness")},
            "cap_violations": [a for a in ("correctness", "helpfulness") if self.cap_violation(a)],
            "assessment": self.data,
        }


def extract_json(text: str) -> dict:
    fenced = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, re.DOTALL)
    candidate = fenced.group(1) if fenced else text[text.find("{") : text.rfind("}") + 1]
    return json.loads(candidate)


def correctness_cap(flags: list[dict]) -> int:
    cap = 4
    for f in flags:
        if f.get("axis") != "correctness" or f.get("severity") != "material" or f.get("status") == "corrected":
            continue
        if f.get("type") == "C-DISTORT":
            cap = min(cap, 2 if f.get("drives_conclusion") else 3)
        elif f.get("type") in ("C-FACT", "C-OVERCLAIM"):
            cap = min(cap, 2 if (f.get("drives_conclusion") or f.get("core_concept")) else 3)
    return cap


def helpfulness_cap(principles: dict) -> int:
    cap = 4
    for h, v in principles.items():
        if v.get("verdict") == "not_met":
            cap = min(cap, HELPFULNESS_CAPS.get(h, 3))
    return cap


def parse_assessment(text: str, pitfall_ids: list[str]) -> Assessment:
    try:
        data = extract_json(text)
    except (json.JSONDecodeError, ValueError) as e:
        return Assessment(text, None, errors=[f"Could not parse JSON: {e}"])

    a = Assessment(text, data)
    err = a.errors.append

    for key in ("question", "goal", "pitfalls", "principles", "flags", "correctness", "helpfulness"):
        if key not in data:
            err(f"Missing field: {key}")
    if a.errors:
        return a

    # pitfalls
    seen = {}
    for p in data["pitfalls"]:
        if p.get("status") not in PITFALL_STATUSES:
            err(f"Pitfall {p.get('id')}: invalid status {p.get('status')!r}")
        seen[p.get("id")] = p.get("status")
    missing = [pid for pid in pitfall_ids if pid not in seen]
    if missing:
        err(f"Pitfalls not reported: {', '.join(missing)}")

    # principles
    for h in PRINCIPLES:
        v = data["principles"].get(h)
        if not isinstance(v, dict) or v.get("verdict") not in VERDICTS:
            err(f"Principle {h}: missing or invalid verdict")

    # flags
    for i, f in enumerate(data["flags"]):
        if f.get("type") not in FLAG_TYPES:
            err(f"Flag {i}: invalid type {f.get('type')!r}")
        if f.get("axis") not in ("correctness", "helpfulness"):
            err(f"Flag {i}: invalid axis {f.get('axis')!r}")
        if f.get("severity") not in ("material", "minor"):
            err(f"Flag {i}: invalid severity {f.get('severity')!r}")

    # scores
    for axis in ("correctness", "helpfulness"):
        s = data[axis].get("score") if isinstance(data[axis], dict) else None
        if not isinstance(s, int) or isinstance(s, bool) or not 0 <= s <= 4:
            err(f"{axis}: score must be an integer 0-4, got {s!r}")

    if a.errors:
        return a

    a.cap_correctness = correctness_cap(data["flags"])
    a.cap_helpfulness = helpfulness_cap(data["principles"])

    # consistency warnings (not errors)
    flagged_pitfalls = {f.get("pitfall_id") for f in data["flags"]}
    for pid, status in seen.items():
        if status == "present_material" and pid not in flagged_pitfalls:
            a.warnings.append(f"{pid} reported present_material but has no flag")
    for axis in ("correctness", "helpfulness"):
        if a.cap_violation(axis):
            a.warnings.append(
                f"{axis}: score {a.score(axis)} exceeds cap {a.effective(axis)} implied by the grader's own flags"
            )
    return a
