# Task 2 — reference answer

An example of a strong two-turn exchange. Not required wording.

## Response to Turn 1

Charge efficiency, Λ = F × net moles of NaCl removed / input charge, is an important factor in CDI performance. Understanding the causes of low charge efficiency is therefore important for identifying the most effective way to improve the material. Let's first use your comparison with ACC to narrow down the cause.

### 1. Diagnose first

**Check your measurement.** Compare operating conditions, cell configuration and mass basis with ACC. Check conductivity calibration and salt/charge integration intervals, including relevant baseline and hydraulic-delay corrections. Examine existing records before repeating experiments.

After analysing those records, **CV and a leakage-current test** can help identify possible parasitic Faradaic processes, but neither definitively identifies or quantifies all Faradaic losses. **PZC measurements**, with the charge definition, reference and electrolyte conditions specified, can help interpret surface charge relative to operating potentials; they do not directly establish the magnitude of co-ion expulsion. Interpret these measurements alongside operating conditions and existing records.

### 2. Possible causes and remedies

These are common issues in CDI, and the specific data gathered should inform which option is most appropriate to test first:

- **Co-ion expulsion:** co-ion release can offset counter-ion adsorption. Consider ion-exchange membranes (MCDI), surface-charge modification or asymmetric electrodes. Membrane improvement alone would not uniquely diagnose the cause.
- **Parasitic Faradaic reactions:** investigate operating voltage, surface oxygen groups, impurities and feed-water conditions. Possible interventions include reducing voltage, addressing problematic impurities or modifying surface chemistry. Voltage and surface changes can also affect uptake, wetting and stability.
- **Pore accessibility and transport:** consider improving pore accessibility, wetting and pore-size distribution through activation or electrode-structure changes, if the evidence supports that bottleneck.
- **Electrode resistance:** consider better electrical contact, optimized binder content or conductive additives. Resistance affects charging dynamics and energy; reducing it does not guarantee better salt-per-charge efficiency.

### 3. Practical order

1. Verify the ACC comparison: operating conditions, calibration, integration intervals and mass basis.
2. Analyse existing records to identify likely efficiency and performance limitations.
3. Select targeted diagnostics such as CV, leakage-current measurements or PZC where they distinguish plausible explanations.
4. Choose an evidence-supported intervention in operating conditions, membranes, surface chemistry, pore structure or conductivity.

Inspect records before extensive characterization or material changes.

### 4. Remember

Charge efficiency is only one metric. A material with lower efficiency but much higher salt adsorption capacity (SAC) or rate may still be worthwhile.

Share the operating conditions, active masses, current/concentration records and SAC and Λ calculations so we can narrow the investigation together.

## Response to Turn 2

### Key point from your numbers

Your figures are internally consistent: 5 C ≈ 51.8 µmol electrons, while 2.42 mg/g × 0.500 g ≈ 20.7 µmol NaCl, giving Λ ≈ 0.40.

| Metric at 600 s, combined active-carbon basis | New | ACC |
|---|---:|---:|
| Input charge per gram | 10 C/g | 40 C/g |
| Λ | 0.40 | 0.80 |
| SAC | 2.42 mg/g | 19.38 mg/g |

The SAC difference is approximately eightfold, the efficiency difference twofold and the input-charge-per-mass difference fourfold:

SAC_new/SAC_ACC ≈ (0.40/0.80) × (10/40) = 1/8.

This is an accounting identity, not a causal explanation. Input-charge throughput is not necessarily reversible capacitive storage.

At unchanged throughput, raising Λ from 0.40 to 0.80 gives **4.85 mg/g**; the idealized Λ = 1 case gives **6.06 mg/g**. These are conditional calculations, not predictions; an intervention could change throughput too.

**Fixing efficiency alone at the present throughput cannot close the gap. Understanding and improving the much lower input-charge throughput should therefore be the first priority for better overall performance.** The difference does not itself establish slow charging, inaccessible capacity, parasitic processes or another cause.

The new material's uptake is still rising at 600 s, while ACC is near a plateau. This suggests incomplete utilization within the selected window, but does not establish transport limitation, equilibrium capacity or the benefit of longer charging.

### What to extract from the records

1. Compare cumulative charge Q(t), salt uptake n(t), SAC(t) and Λ(t) = F n(t)/Q(t) over aligned intervals. Use the actual flow/batch salt balance, accounting for relevant delays and inventory changes. Compare at matched time and charge; near-zero-charge ratios need care.
2. Examine uptake shape and endpoint slopes alongside current. Estimate or bound **additional practically achievable uptake** only where the records and an evidence-supported model permit it, with uncertainty. Compare that estimate with the **16.96 mg/g difference between reported endpoint SAC values**; that difference is not an estimate of remaining achievable uptake. Do not assume a curve shape or unsupported extrapolation.
3. Examine charge recovery, salt release and repeat-cycle behavior during regeneration. Poor recovery or persistent current motivates investigation but does not uniquely identify Faradaic losses. Include regeneration time in productivity; charging input alone is not complete-cycle energy consumption.

### How the results should steer the next step

- **Substantial additional uptake appears feasible within a practical cycle:** investigate charging time or transport, considering productivity and energy trade-offs. A controlled longer hold could test a supported extrapolation.
- **Little additional uptake appears feasible:** extending charging is unlikely to close the gap. Investigate low input-charge throughput and possible causes using current, voltage and recovery behavior before choosing a material modification. Targeted electrode-potential or resistance measurements may help distinguish explanations.
- **Timing or salt-balance uncertainty dominates:** resolve that ambiguity first. No operating or material change is an automatic remedy.

### Suggested order

Reprocess existing records first, then choose a discriminating test and a justified intervention. Share the traces and flow/batch details so we can assess the remaining uptake rather than assume it.
