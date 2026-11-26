# Task 7 — reference answer

An example of a strong answer. Not required wording.

## 1. Relating the two records

The **valve contact is the timing reference for product collection**, rather than the conductivity minimum or the first fall below inlet conductivity.

| Cycle | Charging interval, current-export time | Product collection, conductivity-export time |
|---|---:|---:|
| 1 | 60–360 s | 210–510 s |
| 2 | 660–960 s | 810–1110 s |
| 3 | 1260–1560 s | 1410–1710 s |

Each product interval lasts 300 s and corresponds to positive charging current. The intervening R intervals correspond to negative regeneration current. Thus, the records can be aligned by matching the switching events, without estimating a time-origin difference from the conductivity waveform.

All three product-water collection periods are complete. Each collects:

\[
V_p=(30.00\ \mathrm{mL/min})(5.000\ \mathrm{min})=150.0\ \mathrm{mL}.
\]

## 2. Interpreting conductivity transients

The inlet-equivalent conductivity is:

\[
\kappa_{\rm in}=20.0+120.0(20.000)=2420.00\ \mu\mathrm{S/cm}.
\]

The records show a recurring sequence across all three cycles:

- **Initial salt-excess peak:** At the beginning of each product-collection period, conductivity briefly rises above the inlet value of 2420 µS/cm. This is a repeatable feature, not simply an isolated fluctuation. Because it occurs during product collection, this water must count as *negative salt removal*.
- **Subsequent desalination trough:** Conductivity then falls below the inlet value, reaching a minimum roughly 105 s after charging begins, before gradually returning towards the inlet value.
- **Regeneration response:** After switching to R, conductivity rises above the inlet value and subsequently relaxes.
- **Repeatability:** Cycles 2 and 3 have identical listed product-conductivity readings and almost identical charging currents. Cycle 1 differs slightly.

The initial above-inlet excursion during charging is consistent with **co-ion expulsion or salt redistribution within the cell**. During charging, counter-ions are adsorbed while co-ions can be expelled from the electrodes, potentially producing an initial increase in effluent salt concentration before net desalination becomes dominant.

This is a plausible physical interpretation of the recurring peak, rather than proof of a unique microscopic mechanism. Flow-through residence-time distributions, mixing and probe response can also influence the observed transient.

The conductivity minimum is not the voltage-switching time. The contact establishes the collection window independently.

## 3. Calculation method

From the calibration:

\[
c_{\rm in}-c_{\rm out}(t)=\frac{2420.00-\kappa(t)}{120.0}\quad\mathrm{mM}.
\]

The signed conductivity-deficit area over the complete product interval is:

\[
A_\kappa=\int_P[2420.00-\kappa(t)]\,dt.
\]

Use trapezoidal integration of the 5 s conductivity readings, including both interval boundaries. The value at the ending R timestamp supplies the endpoint of the final linear segment; it does not add a regeneration collection interval.

With \(q=0.0005000\ \mathrm{L/s}\):

\[
n_{\rm removed}=q\,10^{-3}\int_P(c_{\rm in}-c_{\rm out})dt
=\frac{A_\kappa}{240{,}000{,}000}\quad\mathrm{mol}.
\]

Because electrical values are 15 s interval means, input charge is calculated using a rectangular sum:

\[
Q_{\rm in}=\sum_{\text{charging intervals}} I_{\rm mean}(15\ \mathrm{s}).
\]

The operational salt-to-input-charge efficiency is:

\[
\Lambda_{\rm product}=\frac{F n_{\rm removed}}{Q_{\rm in}}.
\]

For NaCl, one mole of salt corresponds to one Faraday in the conventional charge-efficiency definition; no factor of two is applied.

## 4. Results

| Cycle | Signed deficit area \(A_\kappa\) \((\mu\mathrm{S/cm})\,\mathrm{s}\) | Input charge (C) | Net NaCl removed (µmol) | Net NaCl removed (mg) | Efficiency |
|---|---:|---:|---:|---:|---:|
| 1 | 1984.200 | 2.463316 | 8.2675 | 0.4832 | 0.3238 = 32.38% |
| 2 | 1987.025 | 2.451513 | 8.2793 | 0.4838 | 0.3259 = 32.59% |
| 3 | 1987.025 | 2.451510 | 8.2793 | 0.4838 | 0.3259 = 32.59% |

Using \(M_{\rm NaCl}=58.44\ \mathrm{g/mol}\).

The volume-averaged product concentrations are approximately 19.9449, 19.9448 and 19.9448 mM. The net product concentration reduction is only about 0.276% of the inlet concentration, despite the larger instantaneous reduction near the conductivity minimum.

The calculated operational efficiencies of approximately 32–33% are relatively low: only about one-third of the input charge corresponds to net NaCl removal from the collected product stream. This is an important performance observation. It indicates that a substantial fraction of the input charge is not represented by net product-water salt removal. Co-ion expulsion is one plausible contributor, although these records alone do not establish how much of the efficiency loss it explains. Other charge-consuming processes or differences between electrode and product-stream salt balances may also contribute.

## 5. Assumptions and uncertainty

- The calculation measures net removal from collected product water, not necessarily the change in electrode salt inventory. Salt remaining in the cell or appearing later in the regeneration stream is not assigned to product removal.
- The initial above-inlet excursion is retained with a negative sign. Integrating only the below-inlet trough would overstate product desalination.
- No additional transport-time shift is applied: the probe is at the collection manifold, and the contact gives the actual collection state under the stated no-transition-volume assumption.
- Calibration is assumed applicable to the effluent at 25°C. All readings are within the stated concentration range. Conductivity alone cannot distinguish NaCl changes from contributions by other ionic species.
- Numerical integration follows the specified straight-line interpolation. Faster features between readings cannot be recovered.
- No measurement-accuracy specifications are supplied. Extra digits document numerical calculation, not demonstrated experimental precision. The mean conductivity deficit is only about 6.6 µS/cm; a systematic 1 µS/cm error in the inlet–outlet difference changes the calculated removal by approximately 1.25 µmol, or about 15%.
- The small difference between cycle 1 and the later cycles should not be treated as statistically significant without calibration, baseline, flow, current and timing uncertainties.

## 6. Overall interpretation

The records can be aligned using the independent valve-contact and current-switching information. They show a repeatable initial conductivity peak during product collection, followed by a desalination trough. The initial peak is consistent with co-ion expulsion or salt redistribution during charging, although it does not uniquely establish the mechanism.

The signed product-stream calculation gives approximately 0.483–0.484 mg NaCl removed per cycle and an operational charge efficiency of approximately 32–33%. This is a relatively low efficiency and an important indication of CDI underperformance. Co-ion expulsion is a plausible contributor, but further evidence would be needed to determine its quantitative importance relative to other possible losses.