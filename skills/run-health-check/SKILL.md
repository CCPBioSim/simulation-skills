---
name: run-health-check
description: >
  Check MD logs, effective runtime settings, and thermodynamic records for numerical instability and unintended ensemble control. Use for requests such as "did my simulation run correctly?", "check these constraint warnings", or "is this energy drift a problem?".
---

# Run health check

## Purpose

Determine whether the available record shows numerical failures or algorithms inconsistent with the intended ensemble. Distinguish a completed job from a numerically sound calculation, and distinguish both from an accurate force field or sufficiently sampled scientific result.

## Scope

- **Engines supported:** evidence-based inspection of GROMACS, AMBER, OpenMM, NAMD, LAMMPS, and CHARMM. This skill supplies no universal parser; use the installed version's inspection tools and documentation. See [evidence and criteria](references/evidence-and-criteria.md).
- **Inputs expected:** engine/version; intended model and ensemble; resolved runtime settings; all stage/segment logs; energy/temperature/pressure/volume records; checkpoints and trajectories with box information when needed. Velocities and correct degrees of freedom are needed for some kinetic tests.
- **Not covered:** proof of force-field accuracy, chemical identity, equilibration of every observable, or convergence of the scientific result. A coordinate-only trajectory cannot recover the full runtime state or establish all ensemble tests.
- **Read-only:** preserve inputs and trajectories. Write derived analyses only to the user-specified output directory. Prepare proposed diagnostic runs separately; run them only within the user's authorized compute scope.

## Procedure

1. **Define what should have run.** Record ensemble, temperature/pressure targets, applied forces/biases, boundaries, topology, timestep, constraints, masses, integrator, thermostat/barostat, coupling groups, and output intervals. Compare intended settings with effective settings echoed or serialized by the engine. Record missing evidence.
2. **Reconcile execution.** Identify each stage and segment, requested/completed steps, start/end times, restart history, exit status, and interruptions. Inspect the full relevant logs and scheduler errors, not only their final lines. An orderly wall-time stop differs from a numerical abort.
3. **Find the first anomaly.** Search for non-finite values, constraint failures, lost atoms, extreme coordinates/forces, bad box vectors, pair-list failures, and engine-specific warnings. Identify the earliest step, affected atoms, and preceding settings or geometry changes. A later crash may be a symptom rather than the initiating problem.
4. **Examine numerical choices.** Check timestep against retained fast motions, constraint accuracy, hydrogen-mass repartitioning, virtual sites, multiple-time-step scheduling, and polarization/SCF convergence where applicable. Inspect force accuracy, cutoff smoothness, neighbor updates, precision, and platform-specific limitations when relevant. Do not prescribe a universal safe timestep.
5. **Inspect time series.** Plot relevant energy components, kinetic energy/temperature, pressure, volume, and box dimensions by stage and segment. Look for discontinuities, runaway trends, anomalous spikes, and correlations with warnings. Verify units, atom counts, normalization, and data cadence before interpreting them.
6. **Assess ensemble control.** Confirm that algorithms, coupling geometry, targets, relaxation settings, and degrees of freedom match the intended system. Account for constraints, virtual sites, frozen atoms, and center-of-mass removal when interpreting temperature. Mean temperature alone does not establish the distribution or equipartition.
7. **Use the right conservation test.** Ordinary total energy need not be constant in NVT/NPT. Where warranted, propose controlled NVE tests or the algorithm's appropriate conserved quantity, from comparable states with matched physical settings. Compare timesteps or force-accuracy settings; report drift and fluctuations, duration, uncertainty, and normalization. Do not invent a universal drift cutoff.
8. **Test distributions when evidence permits.** Kinetic-energy, equipartition, or neighboring-state ensemble tests can diagnose specific numerical/ensemble defects. Use the correct degrees of freedom, adequate overlap, and correlation handling. Missing velocities or insufficient data make a test inconclusive; failure to reject a statistical null does not certify the simulation.
9. **Bound the effect.** Identify which segments and claims are affected. Suggest a discriminating follow-up: geometry/topology inspection, tighter numerical settings, targeted NVE comparison, or verification of an ensemble parameter. Do not hide warnings, loosen tolerances, or change cutoffs merely to make the program continue.

## Criteria

Apply criteria to the requested test and available interval, not as a whole-study guarantee. Numerical tolerances come from the protocol, engine/model documentation, a controlled comparison, or the precision required by the observable.

| Check | Pass | Warn | Fail | Inconclusive |
|---|---|---|---|---|
| Finite, interpretable numerical record | Inspected interval has finite values and no identified numerical failure | Local anomaly or warning needs diagnosis | Non-finite state, demonstrated integration breakdown, or unexplained lost atoms in a closed system | Relevant logs/state absent or unreadable |
| Effective ensemble settings | Resolved settings implement the intended conditions for this test | Algorithm or coupling choice may bias the measured property | Demonstrated mismatch, such as no pressure control where the intended protocol explicitly requires it | Only intended configuration is available |
| Integration accuracy | Relevant controlled tests meet justified accuracy needs | Sensitivity to timestep/force settings could affect the claim | Demonstrated numerical error exceeds the stated accuracy requirement | No suitable diagnostic data or valid comparison |
| Distribution/equipartition test | No discrepancy detected by an applicable, adequately powered test | Suggestive discrepancy or weak power | Reproducible violation under valid assumptions | Wrong/unknown degrees of freedom, missing data, or unmet assumptions |

These criteria follow the distinction between numerical and physical validation in [Merz and Shirts](https://doi.org/10.1371/journal.pone.0202764), supplemented by the engine-specific sources in the reference file.

## Output

- Verdict: **pass / warn / fail / inconclusive**, with a named scope; optionally mark a check not applicable with a reason.
- Intended versus observed runtime settings and completed intervals.
- Evidence table: check, result, units, uncertainty where meaningful, file/step/atom location, affected segment/claim, and explanation.
- Plots or excerpts supporting decisive findings; record analysis commands and software versions.
- Recommended next test or correction, its rationale, and how success would be verified. Separate tests executed from proposals.
- Missing evidence and what remains unassessed. Report a pass as no issue detected within the specified checks, not as a guarantee of correct physics.

## Caveats

- Large instantaneous pressure fluctuations can be normal. Judge the intended ensemble, averages/distributions, and box behavior together.
- A split molecule in a periodic image is not necessarily a broken molecule. Verify periodic geometry before assigning numerical failure.
- Lost atoms may be intentional for open boundaries or explicit removal operations; verify the physical and algorithmic intent.
- A constraint warning may originate from clashes, wrong topology, excessive timestep, or another instability. It does not prove the constraint solver itself is defective.
- Bitwise trajectory agreement across platforms is not generally expected; controlled forces, statistics, and conserved quantities are more useful comparisons.
- Energy offsets and composition differ between Hamiltonians; raw potential energy cannot rank force-field accuracy.
- Numerical stability does not validate kinetics: thermostat friction, modified masses, and other choices may change dynamical observables.

## References and examples

Read [evidence and criteria](references/evidence-and-criteria.md) for engine inputs, conditional systems, and sources. [Synthetic cases](tests/cases.md) exercise reasoning; [expected outcomes](tests/expected.md) are for the evaluator and should not be supplied during an independent forward test.
