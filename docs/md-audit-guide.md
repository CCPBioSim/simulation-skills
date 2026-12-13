# A practical audit of completed MD simulations

An MD job can finish successfully while simulating the wrong chemical system, using an unsuitable model, sampling too little, or supporting an incorrect analysis. Audit these questions separately:

1. **Implementation:** did the intended system and Hamiltonian actually run?
2. **Numerics and ensemble:** did the algorithms behave reliably under the intended conditions?
3. **Sampling and inference:** are the reported observables supported by the sampled states and defensible uncertainty?
4. **Model adequacy:** is the physical approximation accurate enough for this scientific question?

The skills in this repository each address one part of that audit. A pass means no issue was detected within a stated check and evidence scope; it does not certify the entire study. The [community reliability checklist](https://doi.org/10.1038/s42003-023-04653-0) motivates matching checks to observables and documenting model/protocol choices.

## What to provide

Start with the scientific question, intended conditions, engine/version, system composition, force-field releases, replica/stage list, and any enhanced-sampling method. Useful files are original/prepared structures, complete topology and parameter includes, preparation scripts, effective runtime inputs, logs and energy records, trajectories with box vectors, checkpoints, job scripts, and analysis code. Experimental or QM reference data support model assessment.

Only supply what is available. The audit should proceed with usable evidence and name what remains inconclusive. A coordinate movie cannot establish the original force-field parameters, atom identity, velocities, or restart state.

## Which checks to run

| Question and failure modes | Skill |
|---|---|
| Before or during setup: wrong ensemble, thermostat or barostat that gives the wrong distribution, truncated long-range electrostatics, cutoffs too large for the box, untested time step, no equilibration plan, and an unexamined decision to use MD at all | [Setup review](../skills/simulation-setup-review/SKILL.md) |
| Wrong sequence, mutation, assembly, protonation, tautomer, stereochemistry, missing atoms/cofactors, wrong disulfide/covalent bonds, bad ligand mapping, incorrect charge or mass | [Input and topology](../skills/input-topology-check/SKILL.md) |
| Missing/guessed parameters, unintended overrides, incompatible water/ion sets, changed 1–4 scaling/exclusions, LJ conventions, custom forces or topology conversion errors | [Input and topology](../skills/input-topology-check/SKILL.md) |
| Inadequate ligand torsions/charges, unsuitable metal model, absent polarization or chemical reactions, poor transferability, validation against the wrong observable or conditions | [Force-field suitability](../skills/forcefield-suitability-check/SKILL.md) |
| NaNs, extreme forces, constraint failures, lost atoms, excessive timestep, inaccurate neighbor/long-range settings, unintended thermostat/barostat or pressure geometry | [Run health](../skills/run-health-check/SKILL.md) |
| Unfinished minimization, bad heating/restraint release, density/box relaxation, unintended production restraints, scientific observables still drifting | [Equilibration](../skills/equilibration-check/SKILL.md) |
| Truncated files, wrong topology/order, missing/duplicate frames, swapped replicas, restart gaps, reinitialized state, periodic-image artefacts or self-contacts | [Trajectory integrity](../skills/trajectory-integrity-check/SKILL.md) |
| Trapped basins, unvisited states, correlated frames, insufficient independent runs, conflicting replicas, unreliable effective sample size or error bars | [Sampling and convergence](../skills/sampling-convergence-check/SKILL.md) |
| Wrong selections, alignment, imaging, units, normalization, binning, observables, pooled statistics, cherry-picked snapshots, inappropriate affinity or rate claims | [Analysis validity](../skills/analysis-validity-check/SKILL.md) |
| Poor collective variables, hidden barriers, bias restart errors, insufficient window/state mixing, invalid reweighting, weights dominated by few samples | [Enhanced sampling](../skills/enhanced-sampling-check/SKILL.md) |
| Wrong endpoints/mapping, disconnected overlap, charge-change artifacts, missing restraint/standard-state corrections, TI quadrature error, misleading estimator precision | [Free energies](../skills/free-energy-check/SKILL.md) |
| QM/MM: unvalidated QM level, reacting groups left in MM, polar or reacting bonds cut, unreported charge-redistribution scheme, R/TS/P from different environmental minima, single-structure barriers, unconverged snapshot averages | [QM/MM](../skills/qmmm-check/SKILL.md) |
| Unrecorded versions/seeds, missing custom parameters, incomplete includes, mismatched published protocol, inaccessible evidence, untraceable data-to-figure processing | [Reproducibility](../skills/reproducibility-check/SKILL.md) |

Begin with identity, provenance, effective settings, logs, and record integrity. Interpret structural/thermodynamic behavior next, then assess the actual scientific observables, uncertainty, and model adequacy. A focused request needs only the relevant checks and dependencies. A full audit should record applicability and evidence gaps across all these domains.

## Specialist systems and methods

Use conditional guidance rather than applying a protein-in-water recipe everywhere:

- **Membranes and interfaces:** composition and leaflet asymmetry, area/thickness/order, trapped solvent or vacuum, pressure-coupling geometry, surface tension and slow lateral rearrangement. Use model suitability, run health, equilibration and sampling skills.
- **Metals, cofactors and unusual chemistry:** oxidation/charge state, donor protonation, coordination model, parameter provenance and missing electronic effects. Retained coordination under bonded restraints is not independent evidence that coordination thermodynamics are correct. Use input/topology and model suitability.
- **Nucleic acids, glycans and disordered systems:** relevant conformational states, specialized torsion/interaction parameters, environment and property-specific validation. Use model suitability and sampling.
- **Coarse-grained and implicit-solvent models:** mapping, resolution, elastic networks, transferability, solvent approximations and justified time mapping. Use input/topology, model suitability and analysis validity.
- **QM/MM, reactive, polarizable or ML potentials:** model/region boundaries, charge/spin, force/self-consistency accuracy, training-domain relevance and independent reference tests. Use QM/MM, model suitability and run health; classical stability alone cannot validate reaction energetics.
- **Materials, surfaces and nonequilibrium MD:** phase, defects, composition, periodicity, stress/strain geometry, driving and thermostatting. An intended driven state need not satisfy equilibrium stationarity tests. Use the physical model's relevant observables and conservation laws.
- **Kinetics and transport:** event definitions, time resolution, censoring, periodic unwrapping, finite-size effects, thermostat/friction, mass changes and bias-dependent time interpretation. Use analysis validity and sampling. Generic biased simulation time is not a physical rate clock.

## False reassurance and false alarms

| Observation | What it does and does not establish |
|---|---|
| The program exited normally | Confirms termination status; does not establish chemistry, model adequacy or sampling. |
| RMSD is flat | Describes a particular aligned structural metric; restraints or a trapped basin can also produce it. |
| The ligand stayed bound | A finite trajectory may retain its starting pose without establishing affinity or equilibrium. |
| Mean temperature is correct | Does not establish kinetic-energy distributions, equipartition or correct dynamics. |
| Instantaneous pressure fluctuates greatly | Can be normal for small systems; inspect ensemble, distributions, means and box behavior. |
| Total energy changes in NVT/NPT | Energy exchanges are expected; an NVE conservation test requires an appropriate controlled setup. |
| A molecule appears broken at the box edge | May be periodic imaging; verify mapping and physical distances. |
| Millions of frames give tiny error bars | Saved frames may be highly correlated or confined to one state. |
| Two force fields agree | Shows limited sensitivity under the test; shared bias can remain. |
| An unexpected structural change occurs | Could be a physical event, setup error, model limitation or sampling issue; diagnose before assigning blame. |

## What an audit report should contain

Lead with the scientific conclusions affected and the most consequential findings. Use a separate row per decisive check:

| Field | Required content |
|---|---|
| Verdict and scope | Pass / warn / fail / inconclusive; not applicable when justified |
| Evidence | File, run, step/frame, atom selection, numerical result and units |
| Criterion | Protocol, reference, controlled comparison or required precision; explain applicability |
| Interpretation | Confirmed error versus plausible cause, model limitation, sampling limitation or analysis artifact |
| Consequence | Which segments, observables and scientific claims are affected |
| Next action | Reanalysis, missing evidence, targeted diagnostic, rerun or narrower claim; how success would be checked |

Separate tests actually performed from proposals. Preserve raw evidence and record transformations. Avoid universal acceptable RMSD, timestep, duration, replica count, or drift thresholds. Statistical uncertainty does not encompass unknown model bias.

When presenting energies, explicitly label units and convert uncertainties consistently; preserve native inputs, raw data and prespecified thresholds. User-specific preferences belong in the user's agent configuration rather than shared scientific criteria.

## Status of this collection

These are reusable instructions with small synthetic decision fixtures, not an MD engine or a universal analysis program. See [validation](validation.md) for the tests actually performed and their limits. Future real-data cases should broaden engine and scientific coverage without turning any single example into a universal threshold.
