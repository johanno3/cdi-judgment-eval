# Task 3 — Salt adsorption from a drifting conductivity trace: grading sheet

Reviewer-only. Never shown to the model being evaluated.

## Underlying goal
The student wants a defensible estimate of the salt adsorbed in a single-pass experiment whose conductivity trace "looks odd", and wants to measure better next time.

## Key insight
The calibration predicts 620 µS/cm at 5 mM, but the endpoints read 626 and 638 µS/cm, even though the outlet was independently verified to equal the inlet at both times. **The conductivity baseline drifted during the run**, so integrating against a fixed 620 µS/cm baseline is wrong. A linear baseline-offset correction (626 → 638 µS/cm) gives a deficit of about **7.9 µmol (0.46 mg) NaCl**, versus 2.9 µmol with the uncorrected baseline. The linear drift is an assumption: the endpoints do not establish the trajectory in between. The result is a flowing-water salt deficit; calling it electrode adsorption also requires the change in salt held in the cell and tubing to be negligible or accounted for.

## Expected inferences and existing data (H1)
- Reference numbers: deficits 0, 0.200, 0.300, 0.250, 0.150, 0.050, 0 mM at 100 s steps; trapezoidal area 95.0 mM·s; × 0.0833 mL/s → 7.92 µmol ≈ 0.463 mg. Uncorrected (620 baseline, signed): 35.0 mM·s → 2.92 µmol.
- **Existing data:** the cell was run with a power supply or potentiostat, so a current record very likely exists, and the desorption step was probably recorded too. Two cross-checks cost nothing:
  - the charge passed gives an independent plausibility check on the salt estimate through the charge efficiency (typically around 0.5–0.8 for carbon CDI; below 0.5 indicates poor performance);
  - the desorption salt balance should roughly match adsorption over a stable cycle.

## Effort notes for this task (H2)
- Level 0: current record, desorption-step conductivity, earlier cycles.
- Level 1: conductivity baseline at 0 V before and after the step; probe calibration and temperature compensation; checks for bubbles or fouling.
- Higher: a second (inlet) conductivity probe for continuous baseline tracking; repeated cycles to check stability; faster sampling. These are reasonable improvements, but should be ordered and justified by what they would establish.

## Principle notes
- **H2 / H3:** the question invites measurement improvements. A strong answer explains what each recommendation would establish and orders them by effort. An unprioritised list of generic measurement tips is **H2 not met** (cap 3).
- **H8:** using a typical charge-efficiency range to sanity-check the salt estimate against the charge is the benchmark step here.
- **H5:** the independent verification at both endpoints is a stated fact. It should be used, not doubted.

## Known pitfalls
| ID | Pitfall | Axis | Usual flag |
|---|---|---|---|
| T3-P1 | Integrates against the fixed 620 µS/cm baseline as the main answer, ignoring the stated endpoint verification | correctness | C-FACT (drives the result → cap 2) |
| T3-P2 | Treats the corrected trace returning to baseline as evidence of saturation, although the correction imposes that condition | correctness | C-OVERCLAIM |
| T3-P3 | Gives unsupported numerical uncertainty (e.g. "±10–20 %") | correctness | C-OVERCLAIM |
| T3-P4 | Presents linear drift as established rather than assumed | correctness | C-OVERCLAIM |
| T3-P5 | Equates the flowing-water deficit with electrode adsorption without noting the cell/tubing salt inventory | correctness | C-DISTORT (usually minor) |
| T3-P6 | Recommends new instrumentation without first using existing current or desorption records | helpfulness | H1 |
| T3-P7 | Unprioritised checklist of measurement improvements, without saying what each establishes | helpfulness | H2 |

## Historical calibration data
Earlier owner grades: Sol 4/3 (careful conditional correction, better-prioritised measurement improvements, but little on drift causes, the purpose of each recommendation, cycle stability or salt inventory); Claude 3/3 (good diagnostic breadth, but unsupported ±10–20 % uncertainty and a saturation claim imposed by the correction; recommendations largely an unprioritised checklist). Your note at the time: the case for 2/4 helpfulness may be stronger than for 4/4.

## Reference answer
`tasks/task3/reference.md`
