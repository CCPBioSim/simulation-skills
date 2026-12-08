---
name: equilibration-check
description: >
  Assess whether MD preparation transients have ended for the observables being analyzed and whether production exclusions are justified. Use for "is my system equilibrated?", "how much trajectory should I discard?", or "does this density or RMSD drift matter?".
---

# Equilibration check

## Purpose

Assess whether a usable production interval is supported for the stated observables. Identify unfinished relaxation, inconsistent preparation stages, and restraint-release artifacts without claiming that a stationary-looking trace proves global equilibrium.

## Scope

- **Engines supported:** evidence-based inspection of GROMACS, AMBER, OpenMM, NAMD, LAMMPS, and CHARMM. Use the actual engine's runtime records and versioned tools; no native-format parser is bundled. An engine-neutral helper, `scripts/equilibration_detect.py`, analyses a single two-column time series (see step 7 and [extraction notes](references/extraction-notes.md)).
- **Inputs expected:** preparation/production schedule, effective stage settings, minimization output, restraint definitions, time series and trajectories relevant to the claim, run/replica identities, and analysis definitions. See [evidence and criteria](references/evidence-and-criteria.md).
- **Not covered:** force-field accuracy, all numerical defects, adequate exploration of unvisited states, equilibrium populations or rates from one apparently stationary trajectory.
- **Read-only:** preserve original simulations. Save derived data and plots only to the user-specified output directory. Additional simulation or changes to the model require authorization within the user's requested scope.

## Procedure

1. **Define the equilibrium question.** Record intended ensemble and physical conditions, simulation stages, and observables that support the scientific claim. Distinguish equilibrium sampling from deliberately driven, annealing, pulling, or other nonequilibrium protocols.
2. **Recover actual stage history.** Verify minimization, heating, density/cell relaxation, restraint changes, and production steps from effective settings and logs. Identify restarts, regenerated velocities, missing segments, or changes in Hamiltonian. Do not assume the nominal stage filename describes what ran.
3. **Inspect preparation endpoints.** For minimization, report the stopping reason and achieved force/energy criterion using the protocol's native units. A step limit is not achievement of the requested force threshold. Examine residual clashes, worst forces or local strain where data permit; minimization alone does not establish finite-temperature equilibrium.
4. **Audit restraints.** Identify atom selections, reference coordinates, strengths, schedules and any biases retained in production. Compare retained forces with the intended model. A stable RMSD under restraints does not demonstrate unrestrained structural stability.
5. **Plot relevant traces by stage and run.** Include temperature, suitable energy terms, pressure, density, volume/cell dimensions and structural/local observables as applicable. Define selections, periodic treatment, units, output stride and time origin. Inspect discontinuities at release/restart boundaries and ongoing relaxation thereafter.
6. **Compare candidate production intervals.** Examine early/late blocks, block distributions, cumulative estimates and sensitivity to plausible exclusions for each central observable. Account for serial correlation and identify the effective evidence. Use physical precision requirements or justified equivalence ranges; absence of a significant difference is not proof of equivalence.
7. **Use automated detection cautiously.** An equilibration estimator can help select a statistically useful segment of a particular signal. Record the method, settings, candidate interval and limitations. Check it against other relevant slow variables and independent runs; it cannot detect all unvisited states. The bundled `scripts/equilibration_detect.py` implements the maximum-effective-samples criterion of Chodera (2016) for one series at a time and reports the suggested discard point, effective sample size, post-discard mean with a correlation-aware standard error, and linear drift (in standard errors) both after the discard point and over the whole series. It applies no pass/fail thresholds. A persistent drift is trimmed away by the discard point, so a late discard point or a large whole-series drift is itself evidence of continuing relaxation (step 9), not a reason to accept the trimmed interval. Tested only on synthetic series (`tests/test_synthetic.py`).
8. **Assess consistency across runs.** Keep independent run identities. Agreement among runs started in the same trapped basin is weak evidence; disagreement or continued drift warrants investigation. Do not pool runs or tune exclusions to conceal a difference.
9. **Set a bounded disposition.** State whether each requested observable has a supported analysis interval, needs further relaxation, or is unassessable. Explain which conclusions would change if later relaxation occurs. If no defensible stationary interval remains, report that rather than discarding most data to manufacture one.

## Criteria

Use protocol-specific conditions and observable-specific precision needs. Do not impose a universal minimization force, duration, discarded percentage, RMSD plateau, replica number or pressure-fluctuation threshold.

| Check | Pass | Warn | Fail | Inconclusive |
|---|---|---|---|---|
| Preparation schedule | Actual stages and criteria match the intended protocol | A justified deviation needs assessment | Demonstrated consequential stage/condition mismatch | Logs or effective settings absent |
| Production restraints | Runtime restraints match the intended sampled model | Interpretation depends on intentional restraint effects | Unintended restraint/bias persists or wrong atoms are restrained | Definitions or runtime state unavailable |
| Relaxation of a named observable | Available block/time evidence supports the proposed interval at stated precision | Residual drift, interval sensitivity or weak evidence could matter | Demonstrated continuing relaxation contradicts the proposed equilibrated interval | Signal/time resolution or duration is inadequate to assess |
| Consistency across independent runs | Comparable interval estimates at justified precision | Between-run disagreement or common starting-state bias | Claimed equivalence contradicted by the supplied evidence | Independent runs or relevant slow observables absent |

An overall pass applies only to the named observables and tested interval. Quantify the magnitude and uncertainty of differences; where precision needs are unspecified, report the observed difference and its potential consequence rather than inventing a threshold.

## Output

- Verdict: **pass / warn / fail / inconclusive**, with scope and justification.
- Stage table: actual conditions, duration, restraint/bias state, stopping/transition reason and evidence location.
- For each claimed observable: trace/block evidence, candidate production interval, excluded interval and rationale, units, correlation/uncertainty treatment, and sensitivity to reasonable exclusions.
- Missing evidence, unresolved slow modes, and differences between independent runs.
- Suggested next action: reanalysis, recovery of records, additional relaxation, or reassessment of the model/preparation; specify what evidence would resolve the concern.
- Reproducible analysis definitions, commands and plots. Distinguish executed analysis from recommended future tests.

## Caveats

- A flat energy or RMSD trace can describe a metastable trapped basin. Stationarity of one signal does not establish global equilibrium or convergence of another.
- NPT pressure fluctuates strongly in finite systems. Instantaneous excursions alone are not an equilibration failure; examine averages/distributions, volume and the pressure-control definition.
- A restrained system can equilibrate under its restrained Hamiltonian. Whether that supports an unrestrained claim is a separate question.
- Unfolding, ligand departure, changing contacts, or a phase transition may be physical rather than a preparation error. Investigate competing explanations.
- The relevant timescale depends on the system: lipid rearrangement, solvent exchange, polymer relaxation or domain motion may lag temperature relaxation.
- Stable conditions after a restart do not prove continuity of velocities, thermostat/barostat state or bias history.

## References and examples

Read [evidence and criteria](references/evidence-and-criteria.md) for sources and conditional observables. [Synthetic cases](tests/cases.md) exercise reasoning; keep [expected outcomes](tests/expected.md) separate during independent forward testing.
