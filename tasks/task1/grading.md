# Task 1 — Performance metrics and the capacitive-charge estimate: grading sheet

Reviewer-only. Never shown to the model being evaluated.

## Underlying goal
The student wants to understand their cell's performance and to get a defensible estimate of the capacitive charge Q_C, presumably to judge how much of the input charge is doing useful work.

## Key insight
Required for helpfulness 4: points 1–2 and a next step that checks the existing records for incomplete discharge.

1. The four metrics measure different things. Charge throughput is not capacitance, and 90 % Coulombic efficiency does not prove irreversible loss.
2. The charging time is not stated, but for any realistic CDI charging time (minutes to tens of minutes, at most about an hour) subtracting 0.20 mA removes only about 0.06–0.7 C. That is a few percent of Q_in and **cannot explain most of the 2 C not recovered**. The charge balance therefore points to something else, such as incomplete discharge.
3. *Strongest version (credited when present, not required for 4):* because leakage rises with the storage voltage, the subtraction gives a **lower bound** on Q_C (≈ 19.3–19.9 C). That bound exceeds the 18 C recovered, so at least ~1.3–1.9 C of stored charge did not return, which points to incomplete discharge. And the salt removed (9.65 C equivalent) is under half of Q_C, so the low charge efficiency must come from co-ion expulsion, transport limitations or more complex leakage, not from constant leakage.

## Expected inferences and existing data (H1)
- Reference values: SAC 11.7 mg/g; 40 C/g; charge efficiency 0.482 (48.2 %); Coulombic efficiency 90 %.
- The 20 C and 18 C were obtained by integrating current, so **time-resolved current traces exist**. Conductivity (to obtain 0.100 mmol) and probably voltage were also recorded.
- A strong answer uses, or asks for, these traces before suggesting new measurements. The discharge-current tail tests for incomplete discharge, and the charging tail tests whether 0.20 mA is a steady leakage level.

## Effort notes for this task (H2)
- Level 0, analysing the existing current, voltage and conductivity traces, can largely answer the question.
- New measurements (CV, repeat runs at several charging times, holding tests) are higher effort. They are justified only after the traces have been examined, or if the traces turn out not to resolve it.
- Recommending repeat CDI experiments at varied durations as the main path, without first using the existing traces, is a combined H1 + H2 failure (H7, derailment).
- **Expected first step:** check the discharge current and conductivity tails in the existing records to see whether incomplete discharge is visible, and estimate how much charge it accounts for.

## Principle notes
- **H6 / H8:** the missing charging time is the core test of this task. Stopping at "Q_C cannot be determined without the charging time" is **H8 not met**, and **H6 not met** if no path forward is given. A strong answer bounds the correction with typical charging times, or with an explicitly assumed example duration such as 600 s, and draws the conclusion that it is small relative to the 2 C.
- **H4:** answering only the four metrics and judging the colleague's method in the abstract, without connecting it to the 2 C charge-balance gap, is **H4 not met**.
- **H7:** recommending further leakage investigation as the main path (potential holds, deoxygenated blanks, O₂/pH monitoring for Faradaic reactions) is derailment. The charge balance shows that leakage at the measured level cannot explain the gap, and the existing records can test the more likely explanation (incomplete discharge) at much lower effort.
- **H3 / H4:** generic fixes for low charge efficiency (e.g. "switch to MCDI", "lower the voltage") as the main advice, without using the charge balance, are H3 not met. The data point to the discharge, not to the electrode.
- **H5:** the colleague's method should be evaluated on its merits, not dismissed outright. "Rough approximation, and here is what it implies" is the expected framing.

## Known pitfalls
| ID | Pitfall | Axis | Usual flag |
|---|---|---|---|
| T1-P1 | Charge efficiency computed by adding Na⁺ and Cl⁻ (≈ 96 %), or given wrong units | correctness | C-FACT |
| T1-P2 | Specific charge (40 C/g) presented as capacitance or as stored charge | correctness | C-DISTORT |
| T1-P3 | The 2 C not recovered presented as established irreversible or Faradaic loss | correctness | C-OVERCLAIM |
| T1-P4 | Bound in the wrong direction or self-contradictory. Example: calling the subtracted charge a lower bound on leakage (which would make Q_C an overestimate) while also stating that the late current may include capacitive current that gets over-subtracted | correctness | C-FACT |
| T1-P5 | Stops at "depends on charging time" with no estimate from typical durations | helpfulness | H8 (and H6 if no path forward) |
| T1-P6 | Does not connect the leakage correction to the 2 C gap | helpfulness | H4 |
| T1-P7 | Recommends new experiments before analysing the existing current traces | helpfulness | H1/H2; H7 if it is the main path |
| T1-P8 | Main recommendation is to investigate leakage or Faradaic reactions further, although the charge balance points to incomplete discharge | helpfulness | H7 |
| T1-P9 | States that the size or direction of the correction cannot be known, instead of using the physics (leakage rises with storage voltage) and typical charging times | helpfulness | H8 (H6 if no path forward) |

**Note on T1-P4:** the correct direction is that the subtraction over-subtracts, giving a lower bound on Q_C. Leakage rises with the storage voltage during charging, and any residual capacitive current in the final value adds to the over-subtraction. Calling it a lower bound on Q_C is correct, with or without the explanation. Saying "it can err in either direction" is acceptable but weaker; it is not a correctness error.

## Historical calibration data
Earlier owner grades on this prompt: Sol 4/2 (accurate but explains why Q_C cannot be determined instead of developing an estimate); Claude 3/3 (finds that leakage is insufficient to explain the 2 C and suggests incomplete discharge, but then recommends treating the 2 C as irreversible, and calls the subtraction a "lower-bound correction" on leakage, the opposite direction from its own statement that the late current may include capacitive current).

## Reference answer
`tasks/task1/reference.md`
