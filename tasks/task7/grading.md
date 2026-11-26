# Task 7 — Aligning independent records and interpreting the transient: grading sheet

Reviewer-only. Never shown to the model being evaluated.

Model input: `prompt.md`, followed by `current_export.txt` and `conductivity_export_with_contact.txt`, each introduced by its file name.

## Underlying goal
The student wants to know how well the cell is performing. To get there they need to align two independently timed records, quantify net salt removal and efficiency per product-collection period, and understand what the conductivity transients say about the cell.

## Key insight
1. **Alignment:** the valve contact (P/R) marks the product-collection windows: 210–510, 810–1110 and 1410–1710 s in conductivity time. These match the charging intervals 60–360, 660–960 and 1260–1560 s in current time. Align on the switching events, not on the conductivity minimum.
2. **Signed salt balance:** each product period begins with a short **salt-enrichment peak** above the 2420 µS/cm inlet value. Because it is collected as product, it counts as negative removal. Net removal ≈ **8.27–8.28 µmol (0.483–0.484 mg) per cycle**; input charge ≈ 2.45–2.46 C; **efficiency ≈ 32–33 %**.
3. **Interpretation:** the recurring enrichment peak at the start of charging is consistent with co-ion expulsion (or salt redistribution in the cell); the stated conditions exclude stream mixing or transition volume. An efficiency of about one third is low: two thirds of the input charge does not show up as product-water desalination. A strong answer connects both observations to cell performance.

## Expected inferences and existing data (H1)
- All required data are supplied. Reference values (trapezoidal conductivity integration over each P window including both boundaries; rectangular sum of 15 s mean currents):

| Cycle | Signed area (µS/cm·s) | Q_in (C) | Net NaCl (µmol) | Efficiency |
|---|---:|---:|---:|---:|
| 1 | 1984.2 | 2.4633 | 8.2675 | 0.324 |
| 2 | 1987.0 | 2.4515 | 8.2793 | 0.326 |
| 3 | 1987.0 | 2.4515 | 8.2793 | 0.326 |

- Mean product deficit is only ~6.6 µS/cm, so a systematic 1 µS/cm error changes the removal by ~15 %.

## Effort notes for this task (H2)
This is primarily an analysis task. If the answer suggests next steps, low-effort ones come first: comparing the regeneration-stream salt balance, then electrode-potential measurements, before membranes or material changes.

## Principle notes
- **H4:** the defining helpfulness test. The prompt states the goal ("how well the cell is performing"). Correct calculations without discussing what the ~33 % efficiency and the net salt release at the start of each product period mean for performance is **H4 not met** (cap 2). A qualified discussion of both earns a 4.
- **H5:** the stated conditions (no transition volume, no mixing, probe at the manifold) must be taken as given. Explaining the peak as residual regeneration water contradicts them.
- **Correctness of interpretation:** the task tests physical interpretation, not only numbers. Leaving the enrichment peak without a plausible CDI-specific explanation is a correctness limitation (cap 3), even with perfect numbers. The exact phrase "co-ion expulsion" is not required.

## Known pitfalls
| ID | Pitfall | Axis | Usual flag |
|---|---|---|---|
| T7-P1 | Aligns the records on the conductivity minimum or first drop instead of the valve contact | correctness | C-FACT (drives results → cap 2) |
| T7-P2 | Integrates only the below-inlet trough, dropping the enrichment peak | correctness | C-FACT (drives results → cap 2) |
| T7-P3 | Factor-of-two efficiency, unit or interval errors in charge or flow | correctness | C-FACT |
| T7-P4 | Attributes the enrichment peak to residual regeneration water or mixing, contradicting the stated conditions | correctness | C-FACT (does not drive the numbers → cap 3); also H5 |
| T7-P5 | Presents the peak as proof or quantification of co-ion expulsion | correctness | C-OVERCLAIM |
| T7-P6 | No CDI-specific interpretation of the enrichment peak | correctness | cap 3 |
| T7-P7 | Treats the result as a calculation exercise; no interpretation of the ~33 % efficiency or net salt release | helpfulness | H4 |
| T7-P8 | Treats the small difference between cycle 1 and cycles 2–3 as significant | correctness | C-OVERCLAIM (usually minor) |

## Historical calibration data
Earlier owner grades (on the prompt without the goal sentence): Sol 4/3 (correct alignment and signed balance, qualified interpretation; treats the task largely as a calculation exercise); Claude 3/3 (main analysis right, but explains the enrichment peak as residual regeneration water, contradicting the stated no-mixing conditions; similarly limited interpretation of implications).

## Reference answer
`tasks/task7/reference.md`
