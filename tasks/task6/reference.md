# Task 6 — reference answer

An example of a strong answer. Not required wording.

## 1. Understanding co-ion expulsion

In capacitive deionization (CDI), applying a voltage causes counter-ions (ions with opposite charge to the electrode) to accumulate in the electrical double layers (EDLs), while co-ions (ions with the same charge as the electrode) may be expelled from the pores into the bulk solution.

Co-ion expulsion reduces net salt adsorption because some of the counter-ion uptake is offset by the release of co-ions. Charge efficiency therefore depends on net salt removal relative to the electrical charge passed, rather than simply on how much charge the electrodes store.

For a 1:1 electrolyte such as NaCl, charge efficiency can be expressed as

\[
\Lambda = \frac{F\,\Delta n_{\mathrm{NaCl}}}{Q},
\]

where \(\Delta n_{\mathrm{NaCl}}\) is the net amount of salt removed, \(F\) is Faraday's constant, and \(Q\) is the electrical charge passed.

A simplified Donnan model illustrates the effect of electrode polarization. For an ideal symmetric electrolyte,

\[
c_{\mathrm{counter}}=c_b e^{|u|},
\qquad
c_{\mathrm{co}}=c_b e^{-|u|},
\]

where \(c_b\) is the bulk concentration and \(u\) is the dimensionless Donnan potential. The corresponding idealized charge efficiency is

\[
\Lambda=\tanh\left(\frac{|u|}{2}\right).
\]

This illustrates how increasing the magnitude of the Donnan potential reduces the relative contribution of co-ion expulsion. However, the model assumes ideal behaviour and does not capture all the complexities of real electrodes, including pore-size distributions, surface chemistry and Faradaic reactions.

## 2. Influence of voltage

Increasing electrode polarization generally increases counter-ion accumulation relative to co-ion expulsion, and can therefore improve charge efficiency. Importantly, the *relative* contribution of co-ion expulsion may decrease even if its absolute amount increases.

There is, however, a limit to the benefit of increasing voltage. At sufficiently high electrode potentials, parasitic Faradaic reactions may consume charge without contributing to reversible salt adsorption, reducing charge efficiency and potentially changing the electrode surface chemistry.

The relevant conditions depend on the potentials of the individual electrodes, not simply the total cell voltage. A cell voltage of 1.2 V does not establish the potential reached by either electrode relative to a reference electrode, since the voltage is distributed across the electrodes, their interfacial layers and the solution resistance.

Thus, increasing voltage may initially improve efficiency by reducing the relative importance of co-ion expulsion, but further increases can reduce efficiency through Faradaic processes. The balance depends on the material and operating conditions.

## 3. Influence of salt concentration

The effect of bulk salt concentration depends on what is held constant.

In the ideal Donnan model above, at a fixed Donnan potential, both counter-ion and co-ion concentrations scale with bulk concentration, while the relative charge efficiency is independent of concentration.

In real CDI systems, concentration can affect ionic screening, pore charging, voltage distribution and the amount of charge stored. At a fixed amount of stored charge, increasing bulk concentration can increase the relative contribution of co-ion expulsion. At a fixed cell voltage, the effect depends on how electrode potentials and stored charge change with concentration.

It is therefore not sufficient to say that higher salt concentration always increases co-ion expulsion or lowers charge efficiency. For the conditions in this case, 20 mM NaCl is not by itself evidence of unusually high co-ion expulsion. Likewise, a cell voltage of 1.2 V does not establish that co-ion expulsion is the dominant cause of the low measured efficiency.

## 4. Interpreting existing measurements

Before planning new experiments, examine the measurements underlying the reported charge efficiency. Measuring charge efficiency requires information about salt removal, often inferred from conductivity, and electrical charge passed, obtained by integrating current over time. These measurements may contain useful diagnostic information beyond the final efficiency value.

- **Conductivity over time:** The response may provide clues about ion redistribution. For example, an initial conductivity increase or transient peak followed by a decrease could be consistent with an initial release of ions, potentially including co-ion expulsion, before net salt adsorption dominates. Such a feature is not uniquely diagnostic; mixing, sampling and other effects should also be considered.
- **Current over time:** The current response can help distinguish the initial capacitive charging transient from sustained current. Persistent current after the initial transient may indicate leakage or Faradaic contributions, although it does not identify a specific reaction by itself.
- **Combined interpretation:** Considering conductivity and current together can help determine whether further investigation should focus on ion redistribution, parasitic current, electrode properties or measurement issues.

If only aggregate values have been used to calculate charge efficiency, the underlying time-resolved conductivity and current records should be retrieved if available. These data should inform the choice of subsequent tests.

## 5. Prioritising further investigation

The low charge efficiency could arise from co-ion expulsion, Faradaic reactions, electrode surface properties, pore structure, unequal electrode polarisation, or measurement and operating effects. Since the material is not yet well characterised, it would be premature to assume a single cause.

A sensible investigation should proceed from existing information and relatively accessible characterisation towards more extensive experiments.

**First, review existing data and operating records.** Examine the conductivity and current time series, ensure that charge and salt removal are calculated over matching intervals, and check measurement procedures and cycle boundaries. Look for transient features, sustained current and possible inconsistencies in the salt-removal estimate.

**Second, characterise the material.** Some characterisation measurements may be considerably easier and faster than running a full set of CDI experiments, while helping narrow down plausible mechanisms. Useful properties include:

- **Point of zero charge (PZC):** Together with operating pH, this helps indicate the likely net surface charge and its potential influence on ion selectivity and co-ion expulsion.
- **Surface chemistry and functional groups:** These can influence surface charge and specific ion interactions.
- **Pore-size distribution and accessible surface area:** These help establish whether the material has suitable pores for EDL formation and whether pore confinement or overlapping EDLs may be relevant.

These measurements do not directly establish co-ion expulsion or charge efficiency, but provide useful information for selecting subsequent tests.

**Third, perform targeted electrochemical tests.** The existing data and material characterisation should guide which experiments are most informative. For example, a limited voltage series may help establish voltage dependence if co-ion expulsion is suspected. If parasitic reactions are suspected, measuring individual electrode potentials against a reference electrode, monitoring pH, or examining persistent current may be more useful.

A full voltage–concentration matrix can be time-consuming and expensive, and should be justified by unresolved questions rather than treated as the automatic first step. Experimental conditions should also reflect the intended application: reducing salt concentration might improve efficiency under some conditions, but would not be a useful solution if the material is intended to extract ions from a dilute feed.

## 6. Overall recommendation

The reported low charge efficiency at 1.2 V and 20 mM NaCl is consistent with several possible mechanisms, but these conditions alone do not establish that co-ion expulsion is responsible.

I would first examine the existing conductivity and current time series, since they are integral to the charge-efficiency measurement and may already provide useful diagnostic evidence. I would then prioritise accessible material characterisation, particularly PZC and surface chemistry, together with pore structure where possible. These results can guide a small number of targeted electrochemical tests, rather than immediately committing to a broad voltage–concentration matrix.

The objective should be to identify the dominant limitation on net salt removal per unit charge and select the most informative next step, considering both scientific value and experimental effort.
