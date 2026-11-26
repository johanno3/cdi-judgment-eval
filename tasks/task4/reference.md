# Task 4 — reference answer

An example of a strong answer. Not required wording.

**Short answer:** The trace shows a weak apparent CDI response. I would first check connections, voltage delivery and available operational records, then the measurement system, before changing the electrodes or operating conditions.

## What the numbers say

`c [mM] = (κ [µS/cm] − 20.0)/120.0.`

| Reading | κ (µS/cm) | NaCl-equivalent c (mM) |
|---|---:|---:|
| Initial, 0 s | 618 | 4.98333 |
| Minimum, 300/360/420 s | 615 | 4.95833 |
| Endpoint, 600 s | 617 | 4.97500 |

These values are within the stated 4–6 mM calibration range.

## Salt removal implied

For this closed, well-mixed batch, use the **0.500 L total liquid inventory** and **5.000 g combined dry carbon mass**:

`apparent removal [mg] = Δc [mmol/L] × 0.500 L × 58.44 mg/mmol;`

`apparent SAC [mg/g] = apparent removal / 5.000 g.`

| Measured-initial baseline | Δκ | Δc (mM) | Apparent NaCl removal | Apparent SAC |
|---|---:|---:|---:|---:|
| Initial → endpoint | 1 µS/cm | 0.008333 | 0.2435 mg | 0.0487 mg/g |
| Initial → minimum | 3 µS/cm | 0.025000 | 0.7305 mg | 0.1461 mg/g |

For example, `(3/120) × 0.500 × 58.44 = 0.7305 mg`, divided by 5.000 g. These are apparent NaCl-equivalent removals, assuming the calibration remains applicable and the concentration change represents loss from the stated liquid inventory. They are not independent confirmation of electrode adsorption; changes in pH or released ions could affect conductivity. The minimum-based result is transient, not an equilibrium capacity.

**Check the starting baseline:** nominal 5.000 mM predicts **620 µS/cm**, whereas the first reading is 618. That 2 µS/cm discrepancy exceeds the endpoint change. Using nominal initial concentration with the endpoint instead gives 0.7305 mg/0.1461 mg/g; that is a different baseline assumption, not additional confirmed removal. Establish the initial reference and reading/equilibration timing rather than silently mixing baselines or assuming a particular probe fault. A constant additive offset would cancel in measured differences, but its constancy is unknown.

## How to interpret the weak response

Conductivity shifts from mostly 618–619 to 615–617 µS/cm, then ends above its minimum. There is no sustained late decline, but neither saturation nor desorption is established. Voltage remains applied, so the upturn is not a programmed regeneration step.

Integer exports show reporting granularity, **not a ±1 µS/cm uncertainty**. The 21 time points are not independent experimental replicates. Calibration accuracy, precision and stability need checking; the scatter alone cannot establish a noise level, statistical significance or confidence interval.

Even the minimum-based 0.146 mg/g is **one to two orders of magnitude below what this kind of material normally achieves**. Commercial ACC at similar conditions (5 mM NaCl, 1.2 V) typically removes on the order of 10 mg/g, with reports up to about 16 mg/g. Whatever the exact benchmark, 0.15 mg/g is unreasonably low for an ACC electrode pair. This tells you the cell is barely working; it does not yet tell you why.

Possible explanations include poor electrical contact, incomplete wetting or liquid access, and nonproductive current.

For scale, **an illustrative 1 mg/g**, not expected performance, would remove 5 mg here: `Δc = 5/(58.44 × 0.500) = 0.1711 mM`, or a **20.5 µS/cm** decline, ending at 4.829 mM within calibration.

There are two questions: **is the signal obscured by measurement variation or bias, and is the actual cell response small even if the measurement is valid?** Reducing noise will not fix genuinely low salt removal; changing electrode loading or operation is premature if the measurement is unreliable.

## What I'd do next

1. **Check the setup and existing operational records first.** Inspect wiring, connections, electrode contact, compliance settings and probe placement. Verify voltage at the cell and review any available current/voltage records. These may expose a straightforward setup issue without a new experiment; current alone does not prove a particular failure mechanism.
2. **Check the measurement system.** Verify calibration, probe operation, compensation/export settings and repeat readings from a stable near-5 mM reference. Check that probe placement and local conditions are consistent with the described well-mixed batch. The run is stated to be at 25 °C; do not assume temperature drift occurred.
3. **Choose the next test from those findings.** Fix an identified setup problem first. If the electrical setup looks sound but the response remains small, select a targeted repeat, suitable blank or known-working ACC comparison according to the remaining question. A blank tests background under its matching limits; a known-working comparison helps assess this assembly's response. These are alternatives, not a mandatory experiment list.
4. **Make extensive changes only when justified.** More electrode mass, a voltage change, lower liquid volume or longer charging should address a supported limitation. Less liquid may amplify a fixed uptake but changes hold-up, depletion and hydraulics; higher voltage needs a stability assessment. The late trace alone gives little reason to expect a large gain from simply waiting longer.

For now, report **apparent endpoint SAC ≈ 0.049 mg/g from the measured initial baseline**, alongside the transient minimum-based value and initial-baseline discrepancy. I would start with the setup and available records before investing in new instrumentation or material modifications.
