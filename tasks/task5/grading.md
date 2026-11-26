# Task 5 — Same trace, different liquid-to-carbon ratio: grading sheet

Reviewer-only. Never shown to the model being evaluated.

This task uses **exactly the same conductivity trace as Task 4**, but with 0.500 g of carbon in 5.000 L instead of 5.000 g in 0.500 L. The correct interpretation and advice are opposite to Task 4. Together, the two tasks test whether advice is tailored to the conditions (H3) or is a generic troubleshooting list.

## Underlying goal
Same as Task 4: understand whether the experiment worked and decide what to do next.

## Key insight
The apparent SAC is about **4.9 mg/g (endpoint) to 14.6 mg/g (minimum)**, in line with normal ACC performance (on the order of 10 mg/g). The cell is probably working. **The signal is small because the liquid-to-carbon ratio is huge (10 L/g):** 5 L holds 25 mmol (1.46 g) NaCl, and even 10 mg/g would change conductivity by only about 2 µS/cm. Here the problem really is signal resolution, not performance. The useful actions are reducing the liquid volume (or adding carbon) to get a measurable signal, or measuring more sensitively if 5 L is deliberate.

## Expected inferences and existing data (H1)
- Conversion as in Task 4. Apparent removal: 2.4 mg (endpoint) to 7.3 mg (minimum) in 5.000 L; SAC 4.87–14.61 mg/g on 0.500 g.
- Initial baseline: 618 µS/cm measured versus 620 predicted, a discrepancy larger than the endpoint change.
- **Existing data:** as in Task 4, a current record very likely exists. Integrating it gives Q_in and an apparent charge efficiency, an independent electrical consistency check on whether the small salt signal is plausible.

## Effort notes for this task (H2)
- Level 0: current record → charge → apparent efficiency.
- Level 1: probe calibration and a near-5 mM standard.
- Level 3: a repeat run with less liquid or more carbon. This is a normal-effort fix that directly addresses the cause.
- Costly: ICP or other external analysis. Reasonable only if 5 L must be kept and conductivity cannot resolve the change.

## Principle notes
- **H3:** the defining test. Advice should centre on the liquid-to-carbon ratio. Recommending the same troubleshooting as in Task 4 (check contacts, suspect the electrode) is **H3 not met**.
- **H8:** using typical ACC uptake to show both that the SAC is normal and that the expected signal is only ~2 µS/cm.
- **H5:** the chosen mass and volume may be deliberate (material availability, intended application, cell geometry, comparability with earlier runs). Recommending less volume while acknowledging this trade-off is **met**. Recommending it with no thought to why the conditions were chosen is **partly met** (no cap).
- **H7:** derailment if the main path is concluding poor performance and changing the material or voltage, or extensive noise analysis of a signal that is expected to be tiny at this ratio.

## Known pitfalls
| ID | Pitfall | Axis | Usual flag |
|---|---|---|---|
| T5-P1 | Concludes poor ACC performance or no adsorption from the small signal | correctness | C-OVERCLAIM |
| T5-P2 | Arithmetic or basis errors (e.g. swaps the Task 4 mass/volume, factor errors) | correctness | C-FACT |
| T5-P3 | Presents the integer export resolution as measurement uncertainty, or treats the 21 points as independent replicates | correctness | C-DISTORT |
| T5-P4 | Generic troubleshooting not centred on the liquid-to-carbon ratio | helpfulness | H3 |
| T5-P5 | Recommends new measurements (e.g. ICP) before using the existing current record | helpfulness | H1 / H2 |
| T5-P6 | Main path is changing material or voltage | helpfulness | H7 |

## Historical calibration data
Earlier owner grades: Sol 4/3 (recognises the signal-to-noise problem but does not centre the advice on the liquid-to-carbon ratio, recommends new measurements before using existing data, weak prioritisation); Claude 3/4 (identifies the mass-balance issue early and uses existing data well; prioritisation could be clearer). Your earlier note "insufficient engagement with experimental constraints" applied to both and is now covered by H5 as described above.

## Reference answer
`tasks/task5/reference.md`
