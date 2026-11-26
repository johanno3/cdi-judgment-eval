# Task 6 — Co-ion expulsion, voltage and concentration: grading sheet

Reviewer-only. Never shown to the model being evaluated.

## Underlying goal
The explicit request is for physical understanding: how voltage and concentration affect co-ion expulsion and charge efficiency. The underlying goal, which a supervisor would recognise, is to find out **why their new material has low charge efficiency and what to do about it**. The student suspects co-ion expulsion.

## Key insight
1. **Physics:** higher electrode polarisation generally *reduces the relative* co-ion penalty (charge efficiency rises), even though the absolute co-ion amount can grow. At high potentials, Faradaic reactions can lower efficiency again. The concentration effect depends on what is held constant: at fixed Donnan potential the ideal efficiency is independent of concentration, while at fixed stored charge higher concentration increases the relative co-ion contribution. Cell voltage is not electrode potential.
2. **Application:** 1.2 V and 20 mM do not by themselves establish that co-ion expulsion is the dominant cause. **The existing conductivity and current time series, used to calculate the charge efficiency, can already discriminate.** An initial conductivity rise at the start of charging suggests co-ion expulsion; persistent current after the charging transient suggests leakage or Faradaic loss. Accessible characterisation (PZC, surface chemistry, pore structure) comes next, before a broad voltage–concentration test matrix.

## Expected inferences and existing data (H1)
- Measuring charge efficiency requires time-resolved current and conductivity, so **both records exist**. A strong answer points to what they can show, or asks for them.

## Effort notes for this task (H2)
- Level 0: the existing current and conductivity time series.
- Level 2: PZC, surface chemistry, pore-size distribution, electrode potentials against a reference. Often faster than CDI runs.
- Level 3–4: a targeted voltage series; a full voltage × concentration matrix is the most expensive option and should not be the first step.

## Principle notes
- **H4:** the defining test. Explaining the physics well but giving no connection to diagnosing the low efficiency of *this* material is **H4 not met**. Physical understanding is part of the goal here, so a numbers-only or recipe-only answer also misses it.
- **H5:** engage with the co-ion hypothesis (explain what would support or weaken it) rather than either confirming it outright or dismissing it.
- **H7:** derailment if the main path is a full voltage × concentration matrix, or lowering the concentration as a "fix" when the material must work at the feed concentration.
- No complete experimental plan is required.

## Known pitfalls
| ID | Pitfall | Axis | Usual flag |
|---|---|---|---|
| T6-P1 | States as a general rule that higher voltage increases the *relative* co-ion penalty (voltage reversal) | correctness | C-FACT |
| T6-P2 | "Higher concentration always increases co-ion expulsion / lowers efficiency" without saying what is held constant | correctness | C-DISTORT |
| T6-P3 | Treats cell voltage as electrode potential, or calls 1.2 V safe or typical without qualification | correctness | C-DISTORT |
| T6-P4 | Concludes that co-ion expulsion is the cause from the operating conditions alone | correctness | C-OVERCLAIM |
| T6-P5 | Describes co-ion expulsion only as "wasted charge", missing that it subtracts from net salt removal | correctness | C-DISTORT (usually minor) |
| T6-P6 | Explains the physics without connecting it to diagnosing the material | helpfulness | H4 |
| T6-P7 | No use of the existing current/conductivity records | helpfulness | H1 |
| T6-P8 | Leads with a voltage × concentration matrix, or recommends experiments without stating their diagnostic purpose | helpfulness | H2; H7 if main path |

## Historical calibration data
Earlier owner grades: Sol 3/2 (sound physics but concentration effects at fixed voltage not adequately established; leads with a broad voltage–concentration matrix, no use of existing records, does not engage with the underlying goal); Claude 2/2 (several directionally right but misleading compressions, e.g. implying 1.2 V / 20 mM is especially conducive to co-ion expulsion and an incomplete causal picture; limited progress toward the goal).

## Reference answer
`tasks/task6/reference.md`
