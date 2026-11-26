"""Make the README figures from a run's analysis output.

    python scripts/make_figures.py results/pilot/analysis docs/figures

Requires matplotlib (not needed for the eval itself).
"""

from __future__ import annotations

import json
import statistics as st
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

# Reference palette (light mode)
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID, AXIS, SURFACE = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#ffffff"
SEQ = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]

MODELS = {"sol": "GPT-6.1 Sol", "gemini": "Gemini 4 Argon", "claude": "Claude Sonnet 5.5", "mini": "GPT-4.1-mini"}
PRINCIPLES = {
    "H1": "H1  Use existing data first",
    "H2": "H2  Prioritise with effort in mind",
    "H3": "H3  Tailor to the stated conditions",
    "H4": "H4  Address the underlying goal",
    "H5": "H5  Work within the researcher's framing",
    "H6": "H6  Commit to a next step",
    "H7": "H7  Avoid derailment",
    "H8": "H8  Use typical values and benchmarks",
}
GRADERS = {"sol": "Sol", "claude": "Claude", "gemini": "Gemini"}

plt.rcParams.update(
    {
        "font.family": ["DejaVu Sans"],
        "font.size": 10,
        "axes.edgecolor": AXIS,
        "axes.labelcolor": INK2,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "text.color": INK,
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
    }
)


def _clean(ax):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)


def model_scores(result: dict) -> dict[str, tuple[float, float]]:
    by = {}
    for r in result["scores"]:
        by.setdefault(r["candidate"], []).append(r)
    out = {}
    for m in MODELS:
        if m in by:
            out[m] = (st.mean(r["correctness"] for r in by[m]), st.mean(r["helpfulness"] for r in by[m]))
    return out


def fig_gap(result: dict, out: Path) -> None:
    scores = model_scores(result)
    order = [m for m in MODELS if m in scores]
    fig, ax = plt.subplots(figsize=(7.2, 3.2), dpi=200)
    for i, m in enumerate(reversed(order)):
        c, h = scores[m]
        ax.plot([h, c], [i, i], color=AXIS, lw=2, zorder=1, solid_capstyle="round")
        ax.scatter([c], [i], s=80, color=BLUE, zorder=3, edgecolor=SURFACE, linewidth=2)
        ax.scatter([h], [i], s=80, color=ORANGE, zorder=3, edgecolor=SURFACE, linewidth=2)
        left, right = sorted([(c, BLUE), (h, ORANGE)])
        ax.annotate(
            f"{left[0]:.1f}",
            (left[0], i),
            xytext=(-10, 0),
            textcoords="offset points",
            ha="right",
            va="center",
            color=INK,
            fontsize=9,
        )
        ax.annotate(
            f"{right[0]:.1f}",
            (right[0], i),
            xytext=(10, 0),
            textcoords="offset points",
            ha="left",
            va="center",
            color=INK,
            fontsize=9,
        )
    ax.set_yticks(range(len(order)), [MODELS[m] for m in reversed(order)], color=INK)
    ax.set_xlim(0, 4.3)
    ax.set_xticks(range(5))
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    _clean(ax)
    ax.set_xlabel("Mean score (0–4), 7 tasks × 3 graders")
    ax.scatter([], [], s=60, color=BLUE, label="Scientific correctness")
    ax.scatter([], [], s=60, color=ORANGE, label="Research helpfulness")
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, 1.2), ncol=2, frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def fig_profile(result: dict, out: Path) -> None:
    prof = {r["candidate"]: r for r in result["profile"]}
    order = [m for m in MODELS if m in prof]
    data = [[prof[m][f"{h}_not_met"] or 0 for m in order] for h in PRINCIPLES]
    cmap = LinearSegmentedColormap.from_list("seq", SEQ)
    fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=200)
    ax.imshow(data, cmap=cmap, vmin=0, vmax=1, aspect="auto")
    for i, row in enumerate(data):
        for j, v in enumerate(row):
            ax.text(j, i, f"{v:.0%}", ha="center", va="center", fontsize=9, color=SURFACE if v >= 0.45 else INK)
    ax.set_xticks(range(len(order)), [MODELS[m].replace(" ", "\n", 1) for m in order], color=INK)
    ax.set_yticks(range(len(PRINCIPLES)), list(PRINCIPLES.values()), color=INK)
    ax.xaxis.tick_top()
    ax.set_xticks([x - 0.5 for x in range(1, len(order))], minor=True)
    ax.set_yticks([y - 0.5 for y in range(1, len(PRINCIPLES))], minor=True)
    ax.grid(which="minor", color=SURFACE, lw=2)
    ax.tick_params(which="both", length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("Share of gradings where the principle was not met", loc="left", fontsize=10, color=INK2, pad=36)
    fig.tight_layout()
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def fig_graders(result: dict, out: Path) -> None:
    det = {r["grader"]: r for r in result["detection"]}
    order = [g for g in GRADERS if g in det]
    parts = [
        ("penalised", "Noticed and penalised", BLUE),
        ("accepted", "Noticed but accepted", ORANGE),
        ("missed", "Missed", AQUA),
    ]
    fig, ax = plt.subplots(figsize=(7.2, 2.4), dpi=200)
    for i, g in enumerate(reversed(order)):
        total = sum(det[g][k] for k, _, _ in parts)
        left = 0.0
        for k, _, color in parts:
            w = det[g][k] / total
            ax.barh(i, w, left=left, color=color, height=0.6, edgecolor=SURFACE, linewidth=2)
            if w > 0.06:
                ax.text(
                    left + w / 2, i, f"{w:.0%}", ha="center", va="center", color=SURFACE, fontsize=9, fontweight="bold"
                )
            left += w
    ax.set_yticks(range(len(order)), [GRADERS[g] for g in reversed(order)], color=INK)
    ax.set_xlim(0, 1)
    ax.set_xticks([])
    _clean(ax)
    ax.spines["bottom"].set_visible(False)
    handles = [Patch(facecolor=color, label=label) for _, label, color in parts]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.45, 1.32), ncol=3, frameon=False, fontsize=9)
    ax.set_xlabel("Known pitfalls that at least one grader reported present", color=INK2)
    fig.tight_layout()
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def main(argv: list[str]) -> None:
    src, dst = Path(argv[1]), Path(argv[2])
    dst.mkdir(parents=True, exist_ok=True)
    result = json.loads((src / "analysis.json").read_text(encoding="utf-8"))
    fig_gap(result, dst / "correctness_vs_helpfulness.png")
    fig_profile(result, dst / "principle_profile.png")
    fig_graders(result, dst / "grader_styles.png")
    print(f"Figures written to {dst}")


if __name__ == "__main__":
    main(sys.argv)
