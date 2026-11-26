# Task 1 — reference answer

An example of a strong answer. Not required wording.

**Given:** combined dry active-carbon mass m = 0.5 g, net NaCl removed = 0.100 mmol, Q_in = 20 C, Q_out = 18 C, end-of-charging current ≈ 0.20 mA (from the colleague's suggestion). The charging duration is not stated.

## Calculations

**1. Salt adsorption capacity (SAC)**
- Mass of NaCl removed = 0.100 mmol × 58.44 mg/mmol = 5.844 mg
- SAC = 5.844 mg / 0.5 g ≈ **11.7 mg NaCl/g carbon** (equivalently 0.200 mmol/g)

**2. Specific input-charge throughput**
- 20 C / 0.5 g = **40 C/g** (equivalent to 11.1 mAh/g)

**3. Salt-to-input-charge efficiency**
- Electrons supplied = 20 C / 96485 C/mol = 0.2073 mmol
- Λ = F·n_NaCl / Q_in ≈ **0.482 mol NaCl per mol e⁻ (48.2 %)**, dimensionless
- Count NaCl formula units; adding Na⁺ and Cl⁻ separately would double-count the salt.

**4. Coulombic efficiency**
- η_C = Q_out / Q_in = 18/20 = **0.90 (90 %)**, dimensionless

## What these quantities tell you

- **SAC (11.7 mg/g)** is the salt removed per gram of carbon in this charging phase. It is not necessarily the material's maximum or equilibrium capacity.
- **Charge efficiency (≈ 48 %)** means roughly half of the input charge resulted in net salt removal. Co-ion expulsion can lower it, but the ratio alone cannot separate that contribution from charge that went into non-capacitive processes.
- **Specific charge (40 C/g)** is charge throughput, **not capacitance**. Capacitance in F/g requires a defined voltage window and an estimate of the capacitive charge.
- **Coulombic efficiency (90 %)** means 2 C was not recovered during the measured discharge. This does not by itself prove the charge was lost irreversibly or to Faradaic reactions. Incomplete discharge would give the same signature.

## Your colleague's suggestion

Subtracting the final current over the whole charging phase is **a reasonable first estimate, and it errs on the low side**. Two effects point the same way:

- Leakage is driven by the charge-storage voltage, which builds up during charging. Leakage is therefore typically lowest early and highest at the end, so applying the final value to the whole phase over-subtracts.
- The final current may still contain some slow capacitive current, which also gets subtracted.

The result is best read as a **lower bound on the capacitive charge Q_C**, not an exact value.

The charging time is not given, but its likely range is enough to judge whether the correction matters. CDI charging phases typically last minutes to tens of minutes:

| Assumed charging time | Subtracted charge (0.20 mA × t) | Q_C lower bound | Share of the 2 C not recovered |
|---|---:|---:|---:|
| 5 min | 0.06 C | 19.9 C | 3 % |
| 10 min | 0.12 C | 19.9 C | 6 % |
| 30 min | 0.36 C | 19.6 C | 18 % |
| 60 min | 0.72 C | 19.3 C | 36 % |

For any realistic duration, the correction changes Q_C by only a few percent. This has two consequences:

1. **Charging leakage cannot explain the 2 C that was not recovered.** Q_C is at least about 19.3–19.9 C, but only 18 C came back. So at least 1.3–1.9 C of charge that was stored did not return during the measured discharge. That points to incomplete discharge, or to charge lost during discharge or rest, rather than leakage during charging.
2. **Even the capacitive charge is only about half used for salt removal.** The salt removed corresponds to 9.65 C (0.100 mmol × F), less than half of Q_C. So the low charge efficiency is not explained by leakage. Likely contributors are co-ion expulsion, transport limitations (salt uptake not keeping pace with charging), or a more complex leakage process than a constant current.

## What I would do next

You obtained the 20 C and 18 C by integrating current, so **the time-resolved current records already exist**. Start there, together with the conductivity and voltage records:

1. Check whether the discharge current had decayed to near zero by the end of discharge. If not, incomplete discharge explains the missing charge.
2. Look at the shape of the charging current tail: does it level off at 0.20 mA, or is it still decaying? A still-decaying tail means the final current includes capacitive current.
3. Compare salt removal and charge over time to see whether salt uptake stops while current continues.

This analysis takes little time and will show which explanation dominates before any new experiment is needed. Share the records and I can help interpret them.
