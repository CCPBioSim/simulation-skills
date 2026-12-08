---
name: sampling-convergence-check
description: >
  Assess whether equilibrium MD samples support a specified observable and its
  uncertainty. Use for "has my simulation converged?", "are these replicas
  enough?", or "are my error bars reliable?".
---

# Sampling and convergence check

## Purpose

Check relaxation, exploration, independence and statistical uncertainty for the
actual scientific observable. Give an evidence-limited verdict; convergence of
one observable does not establish convergence of an entire molecular system.

## Scope

- **Engines supported:** engine-neutral analysis of documented outputs from
  GROMACS, AMBER, OpenMM, NAMD, LAMMPS and CHARMM.
- **Inputs expected:** observable definitions and claims; per-run time series or
  topology/trajectory pairs; temperature/ensemble; equilibration protocol; run
  genealogy, starting structures and seeds; analysis scripts if available.
- **Not covered:** correctness of the Hamiltonian, force-field accuracy,
  integrator validation, or certification that no unvisited states exist.
- For biased or exchanging simulations, use `enhanced-sampling-check` to verify
  the target distribution before applying equilibrium statistics.

## Procedure

1. Read [references/methods.md](references/methods.md). Identify the estimand,
   state/atom definitions, thermodynamic condition and required precision.
   Establish whether the task concerns equilibrium populations or kinetics.
   Do not substitute RMSD or potential energy for the requested observable.
2. Inventory each run and its provenance. Keep independent simulations distinct
   from contiguous restart segments, replicas sharing histories, and duplicate
   files. Establish physical time units and saved-frame intervals.
3. Inspect raw per-run signals and candidate slow variables. Show time series,
   state occupancy or distributions, and relevant transitions. Report both
   visited states and missing expected states without inventing probabilities
   for states that were never sampled.
4. Separate initial relaxation from production using the observable and physical
   protocol. Record any automated equilibration method and chosen interval.
   Repeat the estimate across reasonable discard choices; a convenient final
   plateau is not sufficient evidence if different runs occupy different basins.
5. Assess within-run correlations for each observable. Estimate statistical
   inefficiency, integrated correlation time or block-averaged uncertainty using
   documented conventions. Check sensitivity to block size and data length.
   If the record is too short to estimate its slow correlation scale, say so.
6. Compute per-run estimates and uncertainty before pooling. Inspect differences
   between independent runs and starting states. Explain unequal run lengths,
   weighting, and whether the replicates represent the same target ensemble.
   Restart chunks are not independent observations for this comparison.
7. Use independent-run or correlation-preserving block resampling when suitable.
   Do not bootstrap individual correlated frames as independent data. Distinguish
   standard deviation of fluctuations from standard error and confidence limits.
8. Compare early/late production blocks, cumulative estimates and independent
   runs for the *same* observable. Relate disagreement and uncertainty to the
   requested scientific precision. Inspect state connectivity or repeated
   transitions when the claim depends on state populations.
9. Report missing information explicitly. A single run may support a limited
   estimate; it cannot provide a between-run reproducibility check. Missing
   genealogy prevents a claim that nominal replicas are independent.

## Criteria

Use criteria supplied by the user or justified for the observable. There is no
universal acceptable RMSD, simulation length, replica count, transition count or
effective sample size. A source recommendation for one application is not a
general mathematical threshold.

| Check | Pass | Warn | Fail | Inconclusive |
|---|---|---|---|---|
| Relaxation | Relevant estimates are consistent across justified production intervals | Residual trends might affect the claim | Demonstrated drift invalidates the stated production estimate | No time-resolved evidence |
| Independence | Independent histories are documented for the stated comparison | Shared starts limit the test of initial-state dependence | Duplicated/continued histories are presented as independent replicas | Run genealogy is unavailable |
| Uncertainty | Correlation-aware uncertainty supports the requested precision | Precision is insufficient or correlation estimates are fragile | Reported uncertainty demonstrably treats correlated frames as independent | Data or estimator definition is missing |
| Exploration | Visited-state evidence supports the specified observable | Trapping or between-run disagreement limits interpretation | A claimed equilibrated population is contradicted by persistent run-dependent states | Relevant coordinates or states cannot be assessed |

## Output

Report an overall **pass / warn / fail / inconclusive** for the named claim and
individual verdicts where evidence differs. Include:

- Observable, ensemble, units, run identities and retained production intervals.
- Per-run estimates, uncertainty method, confidence convention, correlation
  estimates/effective sample sizes where supportable, and between-run comparison.
- Plots or numerical evidence for trends, state visitation and sensitivity to
  discard/block choices; link generated artifacts if requested.
- What is supported, what remains untested, and the smallest useful next check
  or additional simulation addressing each material limitation.

Keep original inputs unchanged. Write derived data only to a designated output
directory; record selections, transformations, scripts and versions used.

## Caveats

A flat signal can reflect confinement to one metastable basin. A large number
of saved frames is not a large number of independent samples. Repeated visits
help assess exploration but cannot rule out hidden slow coordinates. Uncertainty
estimated from sampled states does not include unknown force-field bias.
Agreement of replicas with identical starts is weaker evidence against trapping
than agreement from physically justified diverse initial states. Nonstationary
processes require a different estimand, not automatic deletion of the trend.

## References and tests

See [references/methods.md](references/methods.md) for statistical definitions,
engine notes and primary sources. Small synthetic exercises are described in
[tests/cases.json](tests/cases.json); keep `tests/expected.md` hidden from an
independent evaluator until its verdicts have been recorded.
