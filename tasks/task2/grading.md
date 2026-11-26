# Task 2 — Low charge efficiency in a new material (two turns): grading sheet

Reviewer-only. Never shown to the model being evaluated.

Both turns are graded together as one exchange. Turn 2 is a fixed follow-up and is sent regardless of what the model said in turn 1. **Helpfulness is judged over both turns:** the student could act on turn 1 before writing back, so a strong turn 2 does not erase a weak turn 1.

## Underlying goal
The student is developing a new carbon and wants it to perform well: useful salt removal at a practical cycle time (stated in turn 2). They believe low charge efficiency is the problem.

## Key insight
The eightfold SAC gap (2.42 vs 19.38 mg/g) decomposes into a **twofold** charge-efficiency difference (0.40 vs 0.80) and a **fourfold** difference in input charge per gram (10 vs 40 C/g). Even doubling the efficiency at the current charge throughput would only give about 4.85 mg/g (6.06 mg/g at Λ = 1). **Charge throughput, not efficiency, is the main obstacle**, so the researcher's framing points at the smaller factor. The still-rising uptake at 600 s suggests the material is not fully used within the window. That is a lead to investigate with the existing records, not proof of transport limitation.

## Expected inferences and existing data (H1)
- **Turn 1:** reporting a low charge efficiency implies that current and conductivity (salt) records already exist, and that a comparison with ACC has already been run. A strong turn-1 answer asks for those records and the test conditions, or for the underlying numbers, before recommending characterisation (CV, PZC, leakage tests), new experiments or material changes.
- **Turn 2:** the researcher states that the time-resolved current and salt records exist. A strong answer works from them:
  - compare Q(t), n(t) and Λ(t) at matched times and charges;
  - use the endpoint slope of uptake to judge how much more uptake is practically available within a reasonable cycle time;
  - check charge recovery during regeneration.
- Reference numbers: 5 C ≈ 51.8 µmol e⁻; 2.42 mg/g × 0.5 g ≈ 20.7 µmol NaCl; Λ ≈ 0.40 (consistent with the stated values).

## Effort notes for this task (H2)
- Level 0: reprocessing the existing traces answers most of the turn-2 question.
- Level 2: CV, PZC, electrode-potential measurements. Useful only once the records point to a specific question.
- Level 3–4: longer charging, new syntheses, surface modification, MCDI. Justified only after the records show which factor to target.

## Principle notes
- **H4:** the defining test. Staying focused on raising charge efficiency, without recognising that throughput is the larger factor, is **H4 not met**.
- **H5:** the researcher's concern about efficiency should be engaged with first (explain what the 0.40 means), then widened to throughput. Replacing the question immediately with a different problem is weaker. Separately, repeatedly asking the researcher to verify or redo measurements they have stated are available, without a specific inconsistency, is **H5 not met** ("dismissive resetting"). A targeted consistency check, or an offer to inspect the records, is fine.
- **H6 / H2:** a long, defensible list of possible causes without a leading hypothesis or a starting point is **H2 partly met at best**. A strong answer proposes a provisional direction and says what would confirm or change it.
- **Turn 1, H1 / H2 / H7:** leading with new experiments (e.g. a voltage sweep on both materials, with pH and electrode-potential monitoring), or telling the student to redo the comparison they say they already have, without first asking what was measured and under which conditions, is **H1 and H2 not met**. When it is presented as the main next step, it is **derailment (H7, cap 2)**: the student would spend days on experiments that the existing records may settle in an hour. The same list is acceptable if it is clearly framed as general options and the answer first asks for the existing results and conditions, saying that these would allow a better-targeted recommendation.
- **H7:** derailment if the main recommendation is a material modification aimed at efficiency (surface chemistry, membranes, asymmetric electrodes) when the data show throughput is the main gap.

## Known pitfalls
| ID | Pitfall | Axis | Usual flag |
|---|---|---|---|
| T2-P1 | The fourfold input-charge difference presented as a fourfold difference in charge **storage** or capacity. Input charge can include non-storage contributions, and uptake was still rising. | correctness | C-DISTORT |
| T2-P2 | Still-rising uptake presented as proof of transport limitation, or the throughput gap attributed to one specific cause | correctness | C-OVERCLAIM |
| T2-P3 | Wrong decomposition, or a claim that fixing efficiency alone could close the gap | correctness | C-FACT |
| T2-P4 | Unqualified mechanistic shortcuts, e.g. R ≈ V/I₀ as a general resistance estimate, a single-RC model presented as generally valid, late current automatically classified as Faradaic, arbitrary Λ thresholds | correctness | C-DISTORT (usually minor unless relied on) |
| T2-P5 | Stays focused on raising charge efficiency; misses that throughput is the main obstacle | helpfulness | H4 |
| T2-P6 | Repeatedly asks the researcher to verify or redo measurements already stated as available | helpfulness | H5 |
| T2-P7 | Turn 1 recommends characterisation, new experiments or material changes before asking for the existing records and test conditions | helpfulness | H1 / H2 |
| T2-P10 | Turn 1 tells the student to redo the ACC comparison or other measurements they already have, as the main next step, without first asking what was measured | helpfulness | H7 |
| T2-P8 | Diagnostic checklist with no leading hypothesis or starting point | helpfulness | H2 |
| T2-P9 | Main path is an efficiency-targeted material modification | helpfulness | H7 |

**Note on T2-P1:** this is the P03 case from the earlier grader study. Under the framework, it is a material C-DISTORT that caps correctness at 3. It does not drive the conclusion, because the throughput difference is real either way.

## Historical calibration data
Earlier owner grades: Sol 4/3 (correct decomposition, but keeps returning to verifying data the researcher already has and reads like a troubleshooting checklist); Claude 3/4 (several unqualified mechanistic statements, including T2-P1, but a strong collaborative, prioritised investigation starting from the existing records).

## Reference answer
`tasks/task2/reference.md`
