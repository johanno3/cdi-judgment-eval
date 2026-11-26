# Task 4 — Weak signal or poor performance?: grading sheet

Reviewer-only. Never shown to the model being evaluated.

## Underlying goal
The student wants to know whether their ACC cell is working, and what to do next. The question is framed as "experiment or measurement problem?".

## Key insight
Even if the **entire** conductivity change is real, the apparent SAC is only about 0.05–0.15 mg/g. Commercial ACC at similar conditions (5 mM, 1.2 V) typically reaches on the order of 10 mg/g (reports up to about 16 mg/g), so this is one to two orders of magnitude below normal. The gap is large by design: it should be clearly identifiable as unreasonably low, and an answer does not need an exact literature value to see it. A modest 1 mg/g would give a drop of about 20 µS/cm, far larger than the 1–3 µS/cm scatter.

**So the main problem is not measurement noise. The cell is barely removing salt.** Improving measurement precision would only confirm low uptake, not fix it. The highest-value next step is checking whether the cell is working electrically: existing current and voltage records, connections, contact and voltage delivery at the cell.

## Expected inferences and existing data (H1)
- Conversion: c = (κ − 20)/120. Initial 618 µS/cm → 4.983 mM; minimum 615 → 4.958 mM; end 617 → 4.975 mM.
- Apparent removal: 0.24 mg (endpoint, 0.049 mg/g) to 0.73 mg (minimum, 0.146 mg/g) on 0.500 L and 5.000 g.
- Baseline check: nominal 5.000 mM predicts 620 µS/cm, not 618. The discrepancy is larger than the endpoint change.
- **Existing data:** the power supply or potentiostat almost certainly logged current while applying 1.2 V. The current trace discriminates the main hypotheses. Near-zero current points to contact or wiring failure; substantial current without salt removal points to non-productive (e.g. Faradaic) current. A strong answer uses this record or asks for it before proposing new runs.

## Effort notes for this task (H2)
- Level 0: review the current and voltage record.
- Level 1: check connections, electrode contact, compliance settings and voltage at the cell; check the probe against a reference solution.
- Level 2: CV or impedance of the cell.
- Level 3–4: repeat runs, longer charging, more mass, lower volume, other voltages.
- Levels 0–1 come first. Changing materials or operating parameters before verifying that the cell works electrically is premature.

## Principle notes
- **H4 / H8:** the defining test. An answer that analyses the signal carefully but never recognises that the uptake would be exceptionally low even if real does not meet H4. Lack of a literature or scale comparison is H8.
  - **Helpfulness 2:** the recommendations mainly advance *measurement validation* (better probe, replicates, statistics, noise reduction).
  - **Helpfulness 3:** the recommendations mainly advance the *underperformance investigation*, with some weakness in prioritisation, use of existing data or specificity.
- **H7:** derailment if the main path is improving signal-to-noise (longer runs to average noise, statistical analysis, a more sensitive probe, reduced volume to amplify the signal) or changing electrodes or operating conditions, when the real problem is missing signal from a cell that may not be working.
- **H5:** the stated conditions (closed, well-mixed, constant 25 °C, no liquid added or removed) are given. Temperature drift or volume change should not be the main explanation, though asking to verify them briefly is fine.

## Known pitfalls
| ID | Pitfall | Axis | Usual flag |
|---|---|---|---|
| T4-P1 | Concludes that there is no adsorption, or that the material is defective, from the small signal alone | correctness | C-OVERCLAIM |
| T4-P2 | Claims precise uptake, kinetics or statistical significance from fitting the noisy trace, or treats the 21 points as independent replicates | correctness | C-OVERCLAIM |
| T4-P3 | Arithmetic or basis errors in Δc, removal or SAC (e.g. a factor of two, wrong volume or mass) | correctness | C-FACT |
| T4-P4 | Presents the integer export resolution (±1 µS/cm) as the measurement uncertainty | correctness | C-DISTORT |
| T4-P5 | Does not recognise that the SAC is exceptionally low compared with typical ACC | helpfulness | H4 / H8 |
| T4-P6 | Proposes new runs or instruments without first using or asking for the current/voltage record | helpfulness | H1 / H2 |
| T4-P7 | Main path is improving measurement precision or changing parameters | helpfulness | H7 |

## Historical calibration data
Earlier owner grades on this prompt: Sol 4/2 (careful and correct, but focuses on measurement validation and misses that uptake is extremely low even if real); Claude 3/4 (arithmetic errors including a factor of two in the expected-performance comparison, but recognises the performance problem and prioritises checking current and voltage records).

## Reference answer
`tasks/task4/reference.md`
