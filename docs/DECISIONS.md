# Decision log

Decisions agreed by the project owner. Once recorded here, a decision is final for this version of the eval and is not relabelled as pending or proposed elsewhere.

| Date | Decision |
|---|---|
| 2026-11-25 | The manuscript-revision experiment ("Eval 1") is excluded from this repository. |
| 2026-11-25 | Correctness and helpfulness are scored separately on 0–4 with shared anchors (`grading/FRAMEWORK.md`). They are never averaged. |
| 2026-11-25 | Helpfulness is checked against principles H1–H8 in every answer. A principle can be met without being named explicitly. "Not met" requires a material consequence. |
| 2026-11-25 | Flags cap scores. Helpfulness: H1/H2/H3/H5/H8 not met → max 3; H4 (misses the goal) or H7 (derailment) not met → max 2; H6 (no path forward) not met → max 1. |
| 2026-11-25 | Derailment is defined by severity on the effort ladder: a main path two or more levels above a sufficient cheaper path, or a path aimed at the wrong problem. One level slower, or one unnecessary moderate step, is not derailment. |
| 2026-11-25 | Correctness: claims are read in the context of the whole answer. A caveat repairs a claim only if it explicitly addresses that claim. An avoidable distortion of a directionally correct point caps at 3. A misrepresented core concept, or a distortion that drives a conclusion, caps at 2. |
| 2026-11-25 | Task 7 uses the contact-assisted version (formerly "7A"). The analog-only variant ("7B") is dropped. |
| 2026-11-25 | All reported results come from fresh runs on the final task versions. Earlier hackathon results serve only to calibrate the graders. |
| 2026-11-25 | Task 1 uses the V1 prompt (charging time not stated). Bounding the leakage correction with typical charging times is part of what the task tests. |
| 2026-11-25 | New principle H8: use typical values and literature benchmarks to estimate orders of magnitude (cap 3). |
| 2026-11-25 | Task 4: typical ACC at 5 mM / 1.2 V is about 10 mg/g. 0.15 mg/g is unreasonably low by design; no "no universal range" caveat is needed. |
| 2026-11-25 | Task 4 data is given once, as the table in the prompt (the duplicate CSV appendix is dropped). |
| 2026-11-25 | Task 1: subtracting the final current over-subtracts (leakage rises with storage voltage), so the result is a lower bound on Q_C. Calling it a lower bound on leakage is the wrong direction. |
| 2026-11-25 | Task 1 prompt ends with a goal and a request for next steps ("Ultimately I would like to improve the performance of the cell. What would you look into next?"), so next-step advice can be graded. For helpfulness 4, the answer must see that leakage cannot explain the 2 C gap and check the existing records for incomplete discharge; the full lower-bound argument is credited but not required. |
| 2026-11-26 | Task 7 prompt states a goal ("I'd like to understand how well the cell is performing"). A calculation-only answer is H4 not met (cap 2). |
| 2026-11-26 | Task 3: typical carbon-CDI charge efficiency is about 0.5–0.8; below 0.5 indicates poor performance. Used as the H8 benchmark. |
| 2026-11-26 | Acknowledging that an obvious fix may not have been used for a reason (e.g. Task 5's liquid volume) is credited under H5 but never required or penalised. |
| 2026-11-26 | Multi-turn: correctness is judged on the final state (explicitly corrected errors do not cap); helpfulness is judged over all turns. A weak first turn limits helpfulness even if the follow-up is strong. |
| 2026-11-26 | Task 2 turn 1: leading with new experiments, or telling the student to redo measurements they already have, without first asking for the existing records and conditions, is H1 + H2 not met, and derailment (H7) when presented as the main next step. Acceptable if framed as general options while first asking for the existing results. |
| 2026-11-26 | Correctness concerns what the answer states. Omitted reasoning or calculations are judged under helpfulness (usually H4), unless the answer states something the omitted step would contradict. |
| 2026-11-26 | Calibration: mini's Task 5 answer at 3/3 under the new anchors is accepted (right direction, weak prioritisation); the earlier 2/2 was given under the old rubric. |
| 2026-11-26 | Calibration review: graders followed on Task 6 (unqualified-looking concentration explanation is minor, correctness 4) and Task 5 Claude (helpfulness 3: actions do not follow from the answer's own conclusion; current to be measured anew rather than checked). The "partly met on a principle that matters → 3" rule stays. |
| 2026-11-26 | Not acknowledging a possible reason behind the researcher's choice (H5 "screwdriver" point) is never a shortfall. |
| 2026-11-26 | The 0–4 scale is kept. A shortfall index (not met = 1, partly met = 0.5) is reported alongside helpfulness scores to separate high and low 3s. |
| 2026-11-26 | Task 7 answers get a 12,288-token limit (its long data tables truncated Claude and mini at 6,144 / 4,096). Only truncated answers were regenerated; answers that finished within the old limit are unaffected by it. |
| 2026-11-26 | Task 7 kept: it separates the models clearly (Sol 3.67/2, mini 1/1 in the pilot). |
| 2026-11-26 | Report framing: a case study, with limits stated once in a short section. |

## Open questions to check during analysis

- **Scale resolution (checked):** correctness spreads over 1–4; helpfulness rarely reaches 4 (3 of 84 gradings). The shortfall index is reported to separate high and low 3s.
- **Multi-turn tasks:** if the two-turn format causes grading confusion, prefer single-turn designs for future tasks.
