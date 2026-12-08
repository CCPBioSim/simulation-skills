---
name: analysis-validity-check
description: >
  Audit whether MD analysis computes the intended observable from the correct
  atoms, frames, units and periodic geometry. Use for "is my analysis correct?",
  "check my RMSD/diffusion", or suspicious trajectory-derived results.
---

# Analysis validity check

## Purpose

Trace a reported observable back to its inputs and mathematical definition.
Detect data-mapping, preprocessing, unit, estimator and interpretation errors
before treating a plausible-looking plot as physical evidence.

## Scope

- **Engines supported:** documented outputs from GROMACS, AMBER, OpenMM, NAMD,
  LAMMPS and CHARMM, using engine-native readers, MDAnalysis, MDTraj or equivalent.
- **Inputs expected:** claim and observable definition; topology, trajectory and
  box metadata; scripts/configuration; reference structures; reported results;
  software versions and any preprocessing history.
- **Not covered:** force-field accuracy, chemical preparation, numerical
  stability, or sufficient equilibrium sampling. Those need separate checks.

## Procedure

1. Read [references/analysis-notes.md](references/analysis-notes.md). Write the
   intended observable, formula, atom/state definitions, units and ensemble.
   Establish whether it is structural, thermodynamic, transport or kinetic.
2. Inventory the exact inputs used for each result. Check topology/trajectory
   atom counts and identity/order, including solvent-stripped files. Atom count
   agreement alone does not prove a valid mapping. Inspect residue numbering,
   chain identifiers, virtual sites and changed selections after conversions.
3. Check physical timestamps, output stride, concatenation order, duplicate
   restart frames, missing segments and final-frame inclusion. Record whether
   analysis frames differ from frames used for uncertainty estimation.
4. Trace units through reading, transformations, formulas and plotting. Verify
   distance, time, energy, temperature, pressure and angular conventions where
   relevant. Preserve raw units; make presentation conversion explicit and
   apply it equally to values, uncertainties and differences.
5. Verify periodic-box vectors per frame and the geometry used. Distinguish
   nearest-image distances, whole-molecule reconstruction, continuous unwrapping,
   centering and coordinate fitting. Do not apply one transformed trajectory
   blindly to observables with different geometric requirements.
6. Verify structural alignment and reference choices. Record fit atoms separately
   from measured atoms, mass weighting, atom correspondence and symmetry handling.
   Inspect whether fitting hides the motion being claimed or whether an apparent
   dissociation is only an imaging artifact.
7. Audit the estimator: histogram normalization and binning, probability versus
   density, distance/angle conventions, contact criteria, periodic torsions,
   time averaging, state boundaries and weighting. For `-k_B T ln P`, check
   probability measure, Jacobians if relevant, reference zero and empty bins.
8. Recalculate a small, representative set of values directly from raw inputs
   or an independent implementation. Include a periodic-boundary case, a unit
   conversion and a relevant edge case. Compare with the script and plotted data.
   Do not validate an implementation by merely restating its output.
9. Check whether the estimator supports the physical interpretation. Equilibrium
   populations require appropriate ensemble weights; biased trajectory time is
   not automatically physical kinetic time. For transport and kinetic work,
   apply the conditional checks in the reference.
10. Record missing artifacts. Without the scripts, report which quantities can
    be independently reproduced and which original processing steps remain
    unknown. Do not infer correct preprocessing from a smooth final plot.

## Criteria

Acceptance tolerances must reflect coordinate/output precision, the estimator,
and a stated scientific purpose. Exact invariants such as atom identity or a
unit conversion can be checked directly; arbitrary structural cutoffs cannot.

| Check | Pass | Warn | Fail | Inconclusive |
|---|---|---|---|---|
| Input mapping | Identities/order and frame provenance verified | Ambiguous selections may affect interpretation | Demonstrated wrong atoms, ordering or time mapping | Necessary metadata absent |
| Geometry and units | Appropriate transformations and conversions reproduced | Approximation has an unresolved effect | Wrong periodic treatment or units changes the reported result | Box, units or preprocessing unavailable |
| Estimator | Independent calculation agrees within justified precision | Results depend materially on defensible analysis choices | Formula/weighting/normalization contradicts the stated observable | Formula or required data missing |
| Interpretation | Analysis supports the named type of quantity | Model/dynamics limitations weaken the claim | Observable is presented as a quantity it cannot establish | Physical interpretation cannot be evaluated |

## Output

Give **pass / warn / fail / inconclusive** for the reported observable, with:

- Files, versions, selections, reference, fit procedure, frames, units and formula.
- Independent spot-check values and the reported values they test.
- Any affected figures/tables and the likely direction or size of the error
  where evidence permits; separate demonstrated effects from hypotheses.
- A reproducible correction or targeted next check, without modifying the source
  data or silently replacing the user's analysis.

Inspect read-only. Put requested derived data/scripts in a designated output
directory and retain the original coordinates and analysis history.

## Caveats

A large RMSD can reflect a real change, poor fitting, atom mismatch or imaging.
A small RMSD does not prove correct chemistry, adequate sampling or accurate
binding affinity. Different valid definitions may yield different numbers;
disagreement is an error only relative to the stated definition. Downsampled
coordinates can make fast events or continuous unwrapping unrecoverable.

## References and tests

See [references/analysis-notes.md](references/analysis-notes.md) for engine,
transport and specialist notes. Exercise inputs are in
[tests/cases.json](tests/cases.json); withhold `tests/expected.md` during an
independent forward test.
