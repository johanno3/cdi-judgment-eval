# Task 3 — reference answer

An example of a strong answer. Not required wording.

**A useful first-pass estimate is about 7.92 µmol NaCl, or 0.463 mg, under a linear baseline-offset model.** It is an estimate of the flowing-water salt deficit; calling it electrode adsorption additionally requires accounting for salt held in the cell and tubing.

### Why the trace needs care

Your calibration predicts **620 µS/cm at 5 mM**, but the recorded endpoints are **626 and 638 µS/cm**, despite independently equal outlet and inlet concentrations at both times. Applying the unchanged calibration to those readings would instead give 5.05 and 5.15 mM. That inconsistency needs explanation before interpreting the whole trace as adsorption.

An evolving measurement offset is a reasonable working explanation, not a demonstrated drift trajectory. Temperature/compensation, calibration response or other conductivity contributions also deserve checking; the endpoint observations do not identify their cause.

### A transparent conditional calculation

Assume the NaCl calibration slope remains applicable, temperature/composition effects are controlled or corrected, and the discrepancy can be represented by an additive offset. A simple model interpolates the endpoint offsets:

`b(t) = 6 + 0.020t µS/cm`, with t in seconds.

The corresponding no-deficit baseline on the raw instrument scale is `B(t) = 626 + 0.020t`. Under this model, the concentration deficit is `(B(t) − κ_out(t))/120` mM.

| Time (s) | Assumed baseline (µS/cm) | Conditional concentration deficit (mM) |
|---:|---:|---:|
| 0 | 626 | 0 |
| 100 | 628 | 0.200 |
| 200 | 630 | 0.300 |
| 300 | 632 | 0.250 |
| 400 | 634 | 0.150 |
| 500 | 636 | 0.050 |
| 600 | 638 | 0 |

Choosing straight-line interpolation **between sampled points** gives a trapezoidal concentration-deficit area of **95.0 mM·s**. Since 5 mL/min = 0.08333 mL/s and 1 mM = 1 µmol/mL:

`n_flow deficit = 0.08333 × 95.0 ≈ 7.92 µmol NaCl ≈ 0.463 mg.`

For comparison, integrating against the unchanged 620 µS/cm baseline, retaining signed differences, gives **35.0 mM·s**, or **2.92 µmol**. This raw result is not a validated adsorption measurement. Baseline treatment changes the estimate substantially; clipping negative portions would change the net quantity being calculated.

### What remains uncertain

**Physical interpretation:** The 7.92 µmol is a conditional flowing-water salt deficit, not automatically electrode adsorption. With no other relevant salt source/sink:

`electrode uptake = integrated inlet–outlet salt deficit − change in dissolved salt inventory inside the control volume.`

Endpoint concentration equality does not establish unchanged liquid salt inventory in the cell and tubing.

**Correction uncertainty:** Linear offset evolution is assumed, not established by two endpoint checks. Sampled-trace interpolation is a separate numerical approximation. No quantitative confidence interval is supported.

**Other conditions:** Calibration applicability, temperature/matrix conditions, flow and timing alignment still matter. Corrected endpoint agreement establishes neither saturation nor validity of the baseline model.

### What I would do next

1. **First, examine existing current and full-cycle conductivity records, if available.** Use the total charge as an independent consistency check on the linearly corrected conductivity-based salt-removal estimate, considering the charge efficiency expected for the cell and its operating conditions. Compare adsorption and desorption estimates from the conductivity records. A substantial discrepancy may indicate incomplete regeneration, measurement or timing errors, or that the system has not reached stable cyclic operation. These comparisons are diagnostic rather than definitive proof of a particular mechanism.

2. **Improve baseline-drift measurement.** Ideally, measure both inlet and outlet conductivity continuously, allowing a time-dependent estimate of the baseline shift during operation. As a simpler alternative, measure the conductivity baseline with the cell at 0 V before and after the adsorption step. This can help characterise the offset, although it does not necessarily reproduce drift under operating conditions.

3. **Verify cycle-to-cycle stability.** If this has not already been done, repeat the adsorption–desorption cycle several times and compare the conductivity and current profiles. Consistent subsequent cycles provide evidence that the system has reached reproducible operation. Differences between cycles may indicate conditioning, incomplete regeneration or other evolving system behaviour.

4. **Improve temporal resolution and account for transport delay.** Record conductivity more frequently if the existing sampling interval is too coarse to resolve the adsorption profile. Characterise the tubing dead volume and sensor delay so that the conductivity trace is aligned with the actual cell response.

5. **Control and verify measurement conditions.** Use temperature compensation, maintain stable measurement temperature, and calibrate the conductivity probe before and after experiments using suitable standards. Check for bubbles, fouling or carbon fines that could affect the readings.

I would start with the available records and feasible measurement checks before investing in additional instrumentation. If you share any additional measurement data you have for this experiment, we might be able to better judge whether this first-pass correction is adequate and what additional check would most improve the next run.
