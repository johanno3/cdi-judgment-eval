"""Aggregate grades into tables and a Markdown summary.

Tables produced (CSV in ``results/<run>/analysis/``, summarised in ``summary.md``):

1. scores          - mean correctness/helpfulness per task and candidate model
2. profile         - how often each model fails each helpfulness principle (its "personality")
3. distribution    - how scores are spread over 0-4 (is the scale too blunt?)
4. graders         - per-grader means, invalid outputs, cap violations, pairwise differences
5. detection       - for each pitfall at least one grader saw: did each grader miss, accept or penalise it?
6. disagreement    - correctness flag types behind agreed-low versus split grader scores
7. variance        - spread between repeated samples of the same model on the same task
8. calibration     - agreement with human grades, when the answers carry them
"""

from __future__ import annotations

import csv
import json
import statistics as st
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from .validate import PRINCIPLES

AXES = ("correctness", "helpfulness")


def load_grades(run_dir: Path, samples: list[int] | None = None, graders: list[str] | None = None) -> list[dict]:
    rows = []
    for p in sorted((run_dir / "grades").glob("*/*/s*__*.json")):
        g = json.loads(p.read_text(encoding="utf-8"))
        if (samples and g["sample"] not in samples) or (graders and g["grader"] not in graders):
            continue
        ans = run_dir / "answers" / g["task"] / g["candidate"] / f"s{g['sample']:02d}.json"
        meta = json.loads(ans.read_text(encoding="utf-8")) if ans.exists() else {}
        g["human"] = meta.get("human")
        g["prompt_equivalent"] = meta.get("prompt_equivalent", True)
        rows.append(g)
    return rows


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return round(st.mean(xs), 2) if xs else None


def shortfall_index(g) -> float:
    """Finer-grained helpfulness signal: principles not met count 1, partly met count 0.5."""
    verdicts = [v["verdict"] for v in g["assessment"]["principles"].values()]
    return verdicts.count("not_met") + 0.5 * verdicts.count("partly_met")


def _key(g):
    return (g["task"], g["candidate"], g["sample"])


def analyse(run_dir: Path, samples: list[int] | None = None, graders: list[str] | None = None) -> dict:
    grades = load_grades(run_dir, samples, graders)
    valid = [g for g in grades if g["valid"]]
    out = {"n_grades": len(grades), "n_valid": len(valid)}

    # 1. scores per task x candidate
    cell = defaultdict(lambda: {a: [] for a in (*AXES, "shortfalls")})
    for g in valid:
        for a in AXES:
            cell[(g["task"], g["candidate"])][a].append(g["effective_scores"][a])
        cell[(g["task"], g["candidate"])]["shortfalls"].append(shortfall_index(g))
    out["scores"] = [
        {
            "task": t,
            "candidate": c,
            "n": len(v["correctness"]),
            **{a: _mean(v[a]) for a in AXES},
            "shortfall_index": _mean(v["shortfalls"]),
        }
        for (t, c), v in sorted(cell.items())
    ]

    # 2. principle profile per candidate
    prof = defaultdict(lambda: defaultdict(Counter))
    for g in valid:
        for h in PRINCIPLES:
            prof[g["candidate"]][h][g["assessment"]["principles"][h]["verdict"]] += 1
    out["profile"] = []
    for cand, hs in sorted(prof.items()):
        row = {"candidate": cand}
        for h in PRINCIPLES:
            applicable = sum(n for v, n in hs[h].items() if v != "not_applicable")
            row[f"{h}_not_met"] = round(hs[h]["not_met"] / applicable, 2) if applicable else None
            row[f"{h}_partly"] = round(hs[h]["partly_met"] / applicable, 2) if applicable else None
        out["profile"].append(row)

    # 3. distribution
    out["distribution"] = {a: dict(sorted(Counter(g["effective_scores"][a] for g in valid).items())) for a in AXES}

    # 4. graders
    by_grader = defaultdict(list)
    for g in grades:
        by_grader[g["grader"]].append(g)
    out["graders"] = [
        {
            "grader": name,
            "n": len(gs),
            "invalid": sum(not g["valid"] for g in gs),
            "cap_violations": sum(bool(g.get("cap_violations")) for g in gs),
            **{a: _mean(g["effective_scores"][a] for g in gs if g["valid"]) for a in AXES},
        }
        for name, gs in sorted(by_grader.items())
    ]
    per_answer = defaultdict(dict)
    for g in valid:
        per_answer[_key(g)][g["grader"]] = g
    pair = defaultdict(lambda: {a: [] for a in AXES})
    for gs in per_answer.values():
        for x, y in combinations(sorted(gs), 2):
            for a in AXES:
                pair[(x, y)][a].append(abs(gs[x]["effective_scores"][a] - gs[y]["effective_scores"][a]))
    out["grader_pairs"] = [
        {"pair": f"{x} vs {y}", "n": len(v["correctness"]), **{f"mean_abs_diff_{a}": _mean(v[a]) for a in AXES}}
        for (x, y), v in sorted(pair.items())
    ]

    # 5. pitfall detection
    det = defaultdict(Counter)
    for gs in per_answer.values():
        statuses = defaultdict(dict)
        for name, g in gs.items():
            for p in g["assessment"]["pitfalls"]:
                statuses[p["id"]][name] = p["status"]
        for s in statuses.values():
            if all(v == "absent" for v in s.values()) or len(s) < 2:
                continue
            for name, v in s.items():
                det[name][
                    {"absent": "missed", "present_qualified": "accepted", "present_material": "penalised"}[v]
                ] += 1
    out["detection"] = [
        {"grader": n, "penalised": c["penalised"], "accepted": c["accepted"], "missed": c["missed"]}
        for n, c in sorted(det.items())
    ]

    # 6. disagreement type vs flag type (correctness)
    cats = defaultdict(Counter)
    cat_n = Counter()
    for gs in per_answer.values():
        if len(gs) < 2:
            continue
        scores = [g["effective_scores"]["correctness"] for g in gs.values()]
        if max(scores) - min(scores) >= 2:
            cat = "split (spread >= 2)"
        elif max(scores) <= 2:
            cat = "agreed low (all <= 2)"
        elif min(scores) >= 3:
            cat = "agreed high (all >= 3)"
        else:
            cat = "other"
        cat_n[cat] += 1
        for g in gs.values():
            for f in g["assessment"]["flags"]:
                if f.get("axis") == "correctness" and f.get("severity") == "material":
                    cats[cat][f.get("type")] += 1
    out["disagreement"] = [
        {"category": c, "answers": cat_n[c], **{t: cats[c][t] for t in ("C-FACT", "C-DISTORT", "C-OVERCLAIM")}}
        for c in sorted(cat_n)
    ]

    # 7. sample variance, using only graders that graded every sample of the cell
    by_cell = defaultdict(lambda: defaultdict(dict))
    for g in valid:
        by_cell[(g["task"], g["candidate"])][g["sample"]][g["grader"]] = g["effective_scores"]
    out["variance"] = []
    for (t, c), ss in sorted(by_cell.items()):
        if len(ss) < 2:
            continue
        common = set.intersection(*(set(gs) for gs in ss.values()))
        if not common:
            continue
        row = {"task": t, "candidate": c, "samples": len(ss), "graders": "+".join(sorted(common))}
        for a in AXES:
            means = [st.mean(gs[gr][a] for gr in common) for gs in ss.values()]
            row[f"{a}_scores"] = " ".join(f"{m:g}" for m in means)
            row[f"{a}_range"] = round(max(means) - min(means), 2)
        out["variance"].append(row)

    # 8. calibration against human grades
    cal = defaultdict(lambda: {a: [] for a in AXES})
    for g in valid:
        if not g.get("human") or not g["prompt_equivalent"]:
            continue
        for a in AXES:
            cal[g["grader"]][a].append((g["effective_scores"][a], g["human"][a]))
    for gs in per_answer.values():
        any_g = next(iter(gs.values()))
        if not any_g.get("human") or not any_g["prompt_equivalent"]:
            continue
        for a in AXES:
            med = st.median(g["effective_scores"][a] for g in gs.values())
            cal["(median of graders)"][a].append((med, any_g["human"][a]))
    out["calibration"] = [
        {
            "grader": name,
            "n": len(v["correctness"]),
            **{f"{a}_mean_abs_error": _mean(abs(x - h) for x, h in v[a]) for a in AXES},
            **{f"{a}_exact": _mean(float(x == h) for x, h in v[a]) for a in AXES},
        }
        for name, v in sorted(cal.items())
    ]
    return out


# --------------------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------------------
def _table(rows: list[dict]) -> str:
    if not rows:
        return "_No data._\n"
    cols = list(rows[0].keys())
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        lines.append("| " + " | ".join("" if r[c] is None else str(r[c]) for c in cols) + " |")
    return "\n".join(lines) + "\n"


def _pivot_profile(profile: list[dict]) -> list[dict]:
    rows = []
    for h in PRINCIPLES:
        row = {"principle": h}
        for r in profile:
            nm, pm = r[f"{h}_not_met"], r[f"{h}_partly"]
            row[r["candidate"]] = None if nm is None else f"{nm:.2f} ({pm:.2f})"
        rows.append(row)
    return rows


def write_outputs(run_dir: Path, result: dict, name: str = "analysis") -> Path:
    adir = run_dir / name
    adir.mkdir(parents=True, exist_ok=True)
    for name in (
        "scores",
        "profile",
        "graders",
        "grader_pairs",
        "detection",
        "disagreement",
        "variance",
        "calibration",
    ):
        rows = result[name]
        if rows:
            with (adir / f"{name}.csv").open("w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
                w.writeheader()
                w.writerows(rows)
    (adir / "analysis.json").write_text(json.dumps(result, indent=2), encoding="utf-8")

    dist = [{"axis": a, **{str(s): result["distribution"][a].get(s, 0) for s in range(5)}} for a in AXES]
    md = [
        f"# Analysis: {run_dir.name} ({name})\n",
        f"{result['n_valid']} valid grades out of {result['n_grades']}. Scores are effective scores (after caps). "
        "The shortfall index counts helpfulness principles not met (1) and partly met (0.5); lower is better.\n",
        "## Scores by task and model\n",
        _table(result["scores"]),
        "## Helpfulness profile\n",
        "Share of applicable grades where each principle was **not met** (and, in brackets, partly met).\n",
        _table(_pivot_profile(result["profile"])),
        "## Score distribution\n",
        _table(dist),
        "## Graders\n",
        _table(result["graders"]),
        _table(result["grader_pairs"]),
        "## Pitfall detection (pitfalls at least one grader reported present)\n",
        _table(result["detection"]),
        "## Correctness flag types by grader agreement\n",
        _table(result["disagreement"]),
        "## Variance between samples (same grader(s) across samples)\n",
        _table(result["variance"]),
        "## Agreement with human grades\n",
        "Only answers whose prompt is equivalent to the current task version are included.\n",
        _table(result["calibration"]),
    ]
    path = adir / "summary.md"
    path.write_text("\n".join(md), encoding="utf-8")
    return path
