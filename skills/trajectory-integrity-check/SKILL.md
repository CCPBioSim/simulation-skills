---
name: trajectory-integrity-check
description: >
  Check MD trajectories for corrupted or mismatched frames, restart discontinuities,
  duplicated sampling, and periodic-boundary artefacts. Use for requests such as
  "check my trajectory", "my molecule is broken", or "can I combine these runs?"
---

# Trajectory integrity and periodic geometry

## Purpose

Determine whether trajectory records represent the intended atoms and a traceable sequence of states, and distinguish periodic imaging artefacts from physical changes. A readable trajectory is not evidence of adequate sampling or a correct force field.

## Scope

- **Engines supported:** engine-neutral inspection for GROMACS, AMBER, OpenMM, NAMD, LAMMPS, and CHARMM, using their matching topology/trajectory readers. This skill supplies guidance, not an implemented universal parser.
- **Inputs expected:** trajectories, matching topology and atom mapping, box vectors, logs, timestep/output stride, segment manifest, and restart/checkpoint provenance. Velocities and extended state are useful when available.
- **Not covered:** force-field accuracy, ensemble validation, statistical convergence, or a guarantee of bitwise reproducibility across platforms.
- **Read-only:** preserve raw trajectories and inputs. Write any imaging/unwrapping, plots, or inspection scripts only to the chosen audit output directory. Never silently remove frames or join segments.

## Procedure

1. Inventory runs and segments, preserving replica and condition identities. Record engine/version, paths, file sizes, frame counts, time ranges, atom counts, topology identifiers, units, output cadence, and available box/velocity/force data. Use [engine notes](references/engine-notes.md) for appropriate inspection routes. Check parser support before interpreting imported metadata.
2. Validate atom identity and ordering against the topology, not only counts. Trace solvent stripping, atom selection, coarse-grained mapping, reordering, and residue renumbering. For changing-population/reactive simulations establish the supported identity scheme; do not impose fixed-count assumptions.
3. Check full-file readability where practical, record lengths, finite coordinates, valid intended box geometry, frame count, and timestamps. Distinguish expected irregular output from missing records. If only a sample was checked, report its coverage and leave whole-file integrity unassessed.
4. Reconcile frames with logged steps and the actual timestep. Detect overlaps, duplicated boundary frames, gaps, time resets, incorrect ordering, mixed conditions, and relabeled copies. Report both recorded and unique coverage; avoid counting continuations as independent replicas.
5. Compare restart boundaries using positions, periodic box, velocities, energy records, and thermostat/barostat/bias state as available. Establish whether continuation used a checkpoint or coordinates with regenerated velocities. A documented fresh start may be usable after reassessment, but cannot be treated as an uninterrupted dynamical path.
6. Interpret structures under the intended boundary conditions. Reconstruct whole molecules or compute minimum-image distances with the actual lattice to diagnose apparent broken molecules. Check nearest relevant periodic-image contacts over time when an isolated solute is intended; an initial padding value alone cannot establish safety.
7. Choose transformations for the observable. Structural imaging, centering, alignment, and continuous unwrapping solve different problems. Diffusion needs physically meaningful continuous displacements; alignment can remove the motion of interest. Variable boxes require an appropriate unwrapping method, and sparse output may leave periodic jumps ambiguous.
8. Inspect representative frames across all runs and around anomalies; quantify suspicious bond geometry, periodic distances, and boundary jumps. Do not diagnose unfolding or dissociation from an unprocessed movie alone. Conversely, clean imaging cannot repair corruption or a wrong atom mapping.
9. Report localised findings and recovery options: correct a derived mapping, regenerate a derived trajectory, remove documented duplicates from a new analysis copy, recover a valid segment, or rerun from an appropriate state. Clearly separate observed defects from proposed transformations.

## Criteria

Apply the run's intended identity, storage, and continuity rules. There is no universal box-padding, frame interval, or coordinate-jump threshold.

| Check | Pass | Warn | Fail | Source / justification |
|---|---|---|---|---|
| Identity and records | Consistent mapping and readable, valid inspected records | Coverage or conversion provenance incomplete | Demonstrated corruption or identity mismatch used in analysis | File format and topology specification |
| Segment assembly | Documented ordering and unique coverage | Explainable overlaps/gaps require explicit analysis treatment | Claimed continuous/independent data contain incompatible or duplicated segments | Run manifest and restart evidence |
| Periodic appearance | Valid periodic geometry explains apparent split | Image contacts or undersampled jumps need interpretation | Analysis uses demonstrably wrong distances/displacements | Observable definition and periodic geometry |
| Restart continuity | Required state is traceable for the intended analysis | Documented reinitialisation changes the interpretation | An observed discontinuity is treated as a continuous physical event | Engine restart semantics |

Use **inconclusive** when required evidence is absent; missing files are not proof of a failed trajectory. Use **not applicable** for individual checks such as periodic wrapping in a nonperiodic simulation. Scope a pass to inspected records and specific claims.

## Output

Provide pass / warn / fail / inconclusive, affected segment and scientific observable, evidence (path, frame, time, atom IDs, units), and next steps. Include a segment table and transformation recipe when relevant. State whether raw data remain usable, whether only derived analysis needs repair, and what cannot be recovered from saved data.

## Caveats

Periodic crystals, membranes, polymers, open-boundary particle loss, and variable-population simulations need their intended physical interpretation. Chaotic divergence after a restart on different hardware does not alone establish a defect. Coordinate-only output cannot demonstrate full-state continuity. Sparse saved frames can miss failures between outputs.

## References and tests

See [engine notes and sources](references/engine-notes.md). The JSON files in `tests/` are explicitly synthetic evidence bundles for decision testing, not native trajectory files. Read a case and this skill without `tests/expected.md`, produce an audit, then compare with the expected decision invariants.
