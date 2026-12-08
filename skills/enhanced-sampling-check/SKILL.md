---
name: enhanced-sampling-check
description: >
  Check whether biased or replica-exchange MD supports recovery of the claimed
  equilibrium distribution. Use for "check my metadynamics", "is umbrella
  sampling converged?", or "did my replicas mix?".
---

# Enhanced-sampling check

## Purpose

Audit the relationship between the applied sampling scheme and the target
equilibrium observable, including bias implementation, exploration, state
assignment and reweighting. A well-explored chosen coordinate alone is not proof
that the molecular ensemble is adequately sampled.

## Scope

- **Engines supported:** GROMACS, AMBER, OpenMM, NAMD, LAMMPS and CHARMM when the
  relevant plugin/native-method inputs and outputs are available and documented.
- **Methods:** umbrella sampling, metadynamics and related adaptive biasing,
  temperature/Hamiltonian replica exchange; route unfamiliar methods through
  their version-specific theory and documentation before giving a verdict.
- **Inputs expected:** target ensemble/observable, topology and trajectories,
  CV definitions, all bias/restraint/wall inputs, bias history, exchange logs,
  restart state, temperature(s), estimator code and run genealogy as applicable.
- **Not covered:** validating a force field, generic kinetic-rate recovery, or
  alchemical free-energy calculation correctness (`free-energy-check`).

## Procedure

1. Read [references/methods.md](references/methods.md), selecting only the method
   in use. Identify the target distribution and exactly how the simulation
   samples a different distribution. Map each analysis frame to its bias and
   thermodynamic state.
2. Reconstruct CV definitions from atom IDs, formulas, periodicity, units and
   reference structures. Independently evaluate representative configurations.
   Inspect singularities, discontinuities, inappropriate periodic boundaries
   and whether restraint/force-constant conventions match the engine.
3. Trace every bias, wall and restraint, including production restraints and
   time-dependent changes. Check restarts retain or deliberately reset their
   state, and that analysis uses the history that actually generated the frames.
4. Inspect per-run/per-window time series, relevant orthogonal slow variables,
   state occupancy and repeated transitions. Retain run identities. Look for
   starting-state dependence, trapped binding modes, hydration or torsions that
   a one-dimensional CV histogram may hide.
5. For umbrellas, inspect neighboring window distributions and connectivity,
   equilibration, restraint centers/strengths, window labels and estimator input
   temperature. Assess configurational overlap beyond the displayed CV when
   orthogonal metastability matters. Record sensitivity to window/bin choices.
6. For metadynamics/adaptive bias, verify deposition/adaptation parameters, CV
   grids, periodicity and restart continuity. Use a reweighting prescription
   valid for that method and sampling regime; account for time-dependent
   normalization when required. Raw biased counts are not unbiased populations.
7. For replica exchange, verify exchange implementation, state identities and
   state-dependent temperature/Hamiltonian metadata. Inspect exchange attempts,
   bottlenecks, visits and round trips. Distinguish walker trajectories from
   target-state trajectories; a good acceptance rate alone is insufficient.
8. Reproduce the estimator using complete bias/state information. Inspect
   statistical weight concentration and effective information content; a few
   dominant weights can produce unstable estimates. Evaluate uncertainty with
   dependence and independent-run structure preserved.
9. Compare target-observable estimates across time blocks, independent runs,
   starting states and justified analysis choices. A stable free-energy estimate
   can coexist with unvisited orthogonal states. Distinguish failed exploration,
   invalid weighting and merely imprecise estimates.
10. If information is missing, identify which recovery steps cannot be checked.
    Request the relevant bias/history/state data without assuming its absence
    means the simulation itself was wrong.

## Criteria

No universal exchange acceptance, round-trip count, overlap, CV range or
effective-weight threshold certifies convergence. Use the method assumptions,
observed information and required precision to justify judgments.

| Check | Pass | Warn | Fail | Inconclusive |
|---|---|---|---|---|
| Bias and state provenance | Frames map to correct bias/state history | Ambiguity is limited but potentially relevant | Demonstrated wrong CV, bias history or state assignment | Essential history or definitions absent |
| Ensemble recovery | Applicable estimator and weights reproduce the target quantity | Weights/estimates are fragile | Raw biased counts or invalid weights are reported as unbiased results | Data needed to reconstruct weights absent |
| Exploration | Evidence supports the stated observable within requested precision | Bottlenecks, orthogonal trapping or imprecision remain | Evidence contradicts a claimed converged ensemble | Relevant coordinates/logs unavailable |

## Output

Report **pass / warn / fail / inconclusive**, naming the target observable and
the method assumptions tested. Include bias/state provenance, CV spot checks,
overlap or mixing evidence, weight diagnostics, per-run estimates, uncertainty
and time/starting-state sensitivity. Identify untested orthogonal variables and
any additional data or sampling needed to resolve a material concern.

Keep source data read-only. Save requested derived outputs in a designated
directory with the exact estimator, preprocessing, units and software versions.

## Caveats

Failure to explore a state does not establish that state is impossible. Agreement
of two estimators using the same trapped samples does not establish convergence.
Repeated CV crossings do not guarantee decorrelation of other degrees of freedom.
Replica-exchange trajectories assembled at a state are suitable for appropriate
equilibrium analysis but generally do not represent uninterrupted physical
dynamics at that state. Do not infer physical kinetics without a valid method.

## References and tests

Sources and method-specific checks are in
[references/methods.md](references/methods.md). Synthetic exercises are in
[tests/cases.json](tests/cases.json); hide `tests/expected.md` during independent
evaluation. Their exact discrete models test reasoning, not production-scale
sampling performance.
