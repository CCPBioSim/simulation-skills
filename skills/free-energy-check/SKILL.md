---
name: free-energy-check
description: >
  Audit alchemical MD free-energy estimates, their thermodynamic cycle, sampling
  overlap and corrections. Use for "check my FEP/TI/MBAR result", "is this
  binding free energy reliable?", or suspected sign and standard-state errors.
---

# Alchemical free-energy check

## Purpose

Check whether an alchemical free-energy estimate represents the stated physical
process and whether its numerical evidence supports the reported precision.
Separate incorrect definitions/processing from limited sampling and model bias.

## Scope

- **Engines supported:** documented alchemical outputs from GROMACS, AMBER,
  OpenMM, NAMD, LAMMPS and CHARMM where the relevant method is implemented.
- **Inputs expected:** thermodynamic cycle and sign convention; endpoint and
  intermediate Hamiltonians/topologies; lambda schedule; reduced energies or
  derivatives/work data; temperatures; restraints/corrections; trajectories;
  analysis scripts, run history and reported values/uncertainties.
- **Methods:** equilibrium FEP, BAR, MBAR and TI; nonequilibrium estimates require
  the additional method-specific checks in the reference.
- **Not covered:** certifying force-field accuracy, treating MM/PBSA or MM/GBSA
  as equivalent rigorous estimators, or general PMF convergence. For biased
  coordinate sampling, use `enhanced-sampling-check` as appropriate.

## Procedure

1. Read [references/methods.md](references/methods.md). State the physical process,
   ensemble, temperature, units, endpoints and sign convention. Use the appropriate
   thermodynamic potential (for example Helmholtz F in NVT, Gibbs G in NPT). Draw or tabulate
   each cycle leg and its algebraic contribution to the reported result.
2. Verify chemical identities, atom mapping and the actual endpoint Hamiltonians,
   including charge states, protonation/tautomers, bonded terms, exclusions and
   restraints. Check endpoint equivalence to the intended physical systems.
3. Inspect the lambda schedule and intermediate potentials, including soft-core
   treatment where needed and possible endpoint singularities. Check each saved
   energy/derivative column against its sampled and evaluated state; do not
   infer column order from filenames alone.
4. Check temperature, beta, energy units and definition of reduced potential.
   Confirm all required terms for the ensemble are included. Distinguish
   dimensionless reduced free energy from an energy and verify sign and conversion
   through every leg, correction and final plot.
5. Verify equilibration and sample independence per state/run. Inspect slow
   structural variables that energy-based burn-in detection may miss: ligand
   orientations, torsions, binding-site water, protein rearrangement and ions.
   Keep independent runs distinct from concatenated continuations.
6. Inspect statistical overlap and connectivity of intermediate states; identify
   bottlenecks, weight concentration and inadequate effective samples. For TI,
   inspect the derivative curve and integration-rule/lambda-spacing sensitivity.
   A small estimator error does not compensate for missing overlap or states.
7. Reproduce the estimate from raw values with a justified estimator. Compare
   estimators when their required data are available, and compare time blocks,
   independent repeats and forward/reverse evidence as methodologically valid.
   Explain disagreement rather than choosing the most favorable estimate.
8. Check restraint attachment/release, reference-state, symmetry and analytical
   corrections where required by the defined cycle. Avoid double-counting.
   For charge-changing transformations, assess electrostatic finite-size and
   treatment-of-net-charge effects using the specific setup and estimator.
9. Assess whether plausible preparation choices or unsampled states could change
   the conclusion. Statistical confidence intervals do not include all
   force-field, protonation, binding-mode or experimental-reference uncertainty.
10. Record absent inputs and the conclusions they prevent. A final free-energy
    number and standard error alone cannot establish valid overlap, endpoint
    definitions or a correct thermodynamic cycle.

## Criteria

Judge precision against the requested scientific question. No universal lambda
count, simulation length, overlap value or cycle-closure tolerance certifies
reliability. A justified method-specific diagnostic is evidence, not a guarantee.

| Check | Pass | Warn | Fail | Inconclusive |
|---|---|---|---|---|
| Physical definition | Endpoints, cycle and required corrections reproduce the stated quantity | Preparation/model choices materially uncertain | Wrong endpoint, sign, unit or omitted required correction demonstrated | Cycle/endpoints/corrections undocumented |
| Estimation | Applicable estimator and correctly mapped inputs reproduce the number | Estimator sensitivity or weight concentration limits precision | Incorrect estimator/columns/normalization demonstrably change the result | Required energy/derivative/work data unavailable |
| Sampling | Overlap and independent/time-block evidence support claimed precision | Bottlenecks, disagreement or unresolved slow modes remain | Claimed converged result contradicted by sampling evidence | No adequate overlap or time-resolved evidence |

## Output

Report **pass / warn / fail / inconclusive** for the named free-energy quantity.
Include the cycle with signed legs, temperatures, units, corrections, raw-data
mapping, retained intervals, overlap/weight diagnostics, estimator and uncertainty
method. Show per-run/time-block comparisons and any independently recomputed
values. Identify assumptions and the smallest targeted check or new sampling
needed to resolve a limitation.

Keep source inputs unchanged. Write requested derived outputs in a designated
directory and retain exact scripts/settings for reproducing the calculation.

## Caveats

Agreement between estimators using the same incomplete samples can be misleading.
Cycle closure is a useful internal check but cannot exclude shared systematic
errors. Short repeat calculations may agree because they share a trapped start.
An apparently precise free energy can still describe the wrong protonation state,
Hamiltonian or standard state. Report energy units explicitly and honor the
user's requested presentation units without changing native inputs.

## References and tests

Read [references/methods.md](references/methods.md) for corrections, method
branches and sources. Exercises are in [tests/cases.json](tests/cases.json).
Withhold `tests/expected.md` during an independent forward test. The synthetic
constant-offset Hamiltonian checks algebra and evidence handling, not realistic
binding-site sampling or force-field performance.
