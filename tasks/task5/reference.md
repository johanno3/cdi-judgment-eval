# Task 5 — reference answer

An example of a strong answer. Not required wording.

**Short answer:** A small conductivity change is quite plausible at this liquid-to-carbon ratio, even with useful uptake per gram. That does not yet prove the experiment worked: the main issue is resolving the signal and baseline reliably before deciding whether the ACC or the setup needs changing.

## Check the starting point

Calibration: `c [mM] = (κ − 20)/120`. The first reading, 618 µS/cm, corresponds to 4.9833 mM, whereas nominal 5.000 mM predicts 620 µS/cm. That 2 µS/cm discrepancy is larger than the endpoint change. Use the measured initial 618 consistently below; investigate the calibration/reference and initial equilibration separately rather than counting the discrepancy as adsorption or declaring the probe accurate.

## What the data show

For the closed batch, `apparent salt removed [mg] = Δc [mmol/L] × 5.000 L × 58.44 mg/mmol`; divide by the **combined 0.500 g** carbon mass for SAC.

| Comparison with measured initial 618 | Δκ (µS/cm) | Δc (mM) | Apparent NaCl removal (mg) | Apparent SAC (mg/g) |
|---|---:|---:|---:|---:|
| Endpoint 617 at 600 s | 1 | 0.008333 | 2.435 | 4.87 |
| Minimum 615 | 3 | 0.025000 | 7.305 | 14.61 |

These are apparent NaCl-equivalent removals, not independent confirmation of adsorption. The transient minimum is not a confirmed retained or equilibrium capacity, and the endpoint need not be equilibrium either. Do not substitute the observed peak 619 as the initial reference or turn baseline choices into an uncertainty range.

## Is that reasonable?

The mass balance explains the small signal. The 5 L initially contains **25 mmol NaCl, or 1.461 g**; the two apparent removals are only about 0.17% and 0.50% of that nominal inventory. For illustration, **10 mg/g** would remove 5 mg with 0.500 g carbon but produce only a **2.05 µS/cm** decline in 5 L. This is a scale example, not an expected capacity or upper bound.

The apparent uptake of about 5–15 mg/g is **in line with what commercial ACC normally achieves** at these conditions (on the order of 10 mg/g). So the small conductivity change is what you would expect from a normally working cell in this much liquid; it does not indicate poor ACC performance. Whether such a small bulk concentration change meets the purpose of the experiment is a separate question.

## Observations on the curve

Readings are mostly 618–619 µS/cm through 180 s, then shift down around 210 s and fluctuate around 615–617, ending above the minimum. Check timestamps, probe placement and available operational records before calling this a transport delay. The described batch is well mixed; no flow rate or cause of the shift is supplied.

The 1–3 µS/cm changes are small alongside the visible fluctuations and integer reporting steps. Those steps are **not a known ±1 µS/cm uncertainty**, and the 21 time points are not independent experimental replicates. The record does not establish a signal-to-noise ratio, statistical confidence, saturation or desorption. Conductivity also remains a NaCl-equivalent measure only while the solution follows the calibration.

## What I'd do next

1. **Start with existing records.** Do you already have current-versus-time data and cell-voltage records? Integrate current over matching intervals to obtain Q_in and estimate apparent efficiency as `Λ_app = F Δn_app/Q_in`. This is an independent electrical diagnostic, not an independent salt-adsorption measurement: leakage, Faradaic reactions and other processes can consume charge. Existing full-cycle conductivity, if available, can also test salt recovery and repeatability.
2. **Make inexpensive measurement checks.** Review calibration, compensation/export settings and initial baseline timing; check a stable near-5 mM standard and representative probe placement. If the records leave a specific ambiguity, choose a suitable blank or controlled cycle repeat to address it, rather than doing every test. No new current-measurement equipment is the default first step.
3. **Consider reducing total liquid volume to increase the conductivity signal.** A large reservoir makes the effect small. Increasing the electrode mass may also increase the signal if the added carbon contributes to salt uptake under these operating conditions. For the same actual salt uptake, reducing 5.000 L to 0.500 L would give ten times the conductivity change. Count all cell/tubing hold-up and maintain suitable mixing and wetting; altered depletion and transport may change actual uptake.

   **However, if 5 L represents the intended application, retain that volume and instead improve measurement resolution.** Improve measurement quality instead with a more sensitive, well-calibrated conductivity setup or a suitable independent assay, such as ICP for Na with appropriate Cl analysis where needed. The method must resolve the small change against the 5 mM background; its name alone does not establish adequate uncertainty.
4. **Use the result to choose further work.** If measurement and cycle checks support the uptake, assess it against the application and a genuinely comparable ACC reference before modifying material or voltage. A longer run is useful only if evidence suggests worthwhile continued uptake. More carbon or lower volume are experimental changes with trade-offs, not automatic remedies.

**Bottom line:** report apparent endpoint SAC ≈ 4.87 mg/g relative to the measured initial reading, with 14.61 mg/g as a transient minimum-based estimate. First use available records and simple checks, then decide whether changing volume is compatible with the experiment's purpose or whether better measurement under the original conditions is needed.
