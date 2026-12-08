---
name: reproducibility-check
description: >
  Audit the provenance and reporting of an MD study, including effective inputs,
  versions, seeds, restart genealogy, custom parameters, and analysis recipes.
  Use for "can someone reproduce this simulation?" or a pre-publication MD audit.
---

# MD provenance and reproducibility

## Purpose

Determine whether another researcher can identify the simulated model, repeat the protocol, and reproduce the reported analysis within its stated scope. Reproducible calculations can still contain a model error; this check does not certify physical accuracy.

## Scope

- **Engines supported:** GROMACS, AMBER, OpenMM, NAMD, LAMMPS, CHARMM, and other engines with equivalent provenance. This is a document/file audit, with no native parser supplied.
- **Inputs expected:** project inventory, original/prepared structures, complete topology/parameters, effective inputs and scripts, logs, stage/run manifest, checkpoints, trajectories or persistent data locations, analysis scripts and outputs, software environment, and manuscript methods if relevant.
- **Not covered:** guaranteeing identical floating-point trajectories, validating a force field, or independently reproducing a calculation without the resources required to run it.
- **Read-only:** inspect source files; write manifests and reports to the selected output directory. Do not overwrite inputs, publish data, contact collaborators, or launch simulations simply to complete this audit.

## Procedure

1. Identify the scientific claims and the requested reproduction level: model reconstruction, protocol rerun, exact restart, analysis regeneration, or statistical replication. Establish the evidence available locally and any access restrictions. Record a check as inconclusive when essential evidence is unavailable.
2. Reconcile sample labels and run identities with sequence/mutations, assembly, molecule counts, charges, protonation assumptions, water/ion/membrane composition, box, conditions, restraints, and chemical state. Verify that file naming does not conceal swapped conditions.
3. Trace the effective Hamiltonian: exact force-field files/versions, included files, custom parameters, preparation tools, topology conversions, overrides, and constructed/compiled runtime settings. A family name or nominal input file alone cannot establish what executed.
4. Trace each simulation stage and restart: executable/version/build, command line, working directory, input arguments, seeds and their roles, integrator/timestep, constraints, cutoffs/long-range methods, thermostat/barostat settings, biasing, restraints, targets, steps, output cadence, and completed duration. Check logs against intended settings.
5. Record hardware/platform, precision and relevant parallelism where needed to interpret exact restart or implementation comparisons. Explain that stochastic and chaotic dynamics can differ while statistical predictions remain compatible. Do not promise bitwise replication from a seed alone.
6. Build a file/run manifest and identify missing or unresolved dependencies. Record hashes for decisive configuration, parameter and script files; for large data state whether full hashes or a limited integrity check were used. Hash equality establishes byte identity, not scientific validity.
7. Trace analysis from raw data to final figures/tables: run and frame selections, equilibration exclusion, periodic transformations, units, observables, estimator, uncertainties, exclusions, scripts, software versions, and any manual processing. Preserve independent-run identities and reported numerical precision.
8. Check deposition/readability within the user's authorized access: complete includes/custom files, persistent identifiers, licenses and restrictions, format/version information, and reasonable data provenance. If data cannot be shared, state the reproducibility limitation and what metadata or reduced evidence could be shared; do not infer permission to upload it.
9. Compare the methods description and claimed reproducibility with actual artifacts. Separate missing documentation, missing data, and contradictions. Identify the smallest additions needed, and distinguish those additions from physical reruns.

## Criteria

| Check | Pass | Warn | Fail | Source / justification |
|---|---|---|---|---|
| Effective inputs | Required model/protocol dependencies traceable | Nonessential metadata missing for the requested scope | Documented input/condition contradicts the claimed study | Executed evidence and requested claim |
| Analysis regeneration | Supplied inputs and recipe reproduce the checked result, or complete traceability is explicitly the assessed scope | Recoverable gaps or documented access restriction | Verified script/data mismatch invalidates a reported result | Data-to-result provenance |
| Availability | Required artifacts locatable and accessible in the assessed scope | Accessibility is limited or not yet independently checked | A tested deposit/manifest demonstrably points to wrong or corrupted evidence | Repository records and file checks |
| Exact restart claim | Necessary supported state and environment available for the specified engine | Only statistical reproducibility is expected | Claimed exact restart contradicts recorded state regeneration | Engine documentation |

Use **inconclusive** if a required dependency cannot be inspected; missing evidence alone does not prove scientific failure. Scope pass precisely: a traceable manifest is not a reproduced calculation. Do not use a documentation-completeness percentage to conceal a decisive missing parameter file.

## Output

Report pass / warn / fail / inconclusive for the requested reproduction level, with a manifest, contradictions and unresolved paths, evidence locations, checks actually executed, and proposed next steps. Distinguish archival completeness, rerun reproducibility, analysis reproducibility, and physical validity. State what another researcher would still need.

## Caveats and references

Do not execute arbitrary project scripts before inspecting them. An archived executable or a successful old run does not establish current portability. Do not upgrade dependencies or regenerate parameters silently to make a reproduction work.

See [evidence and sources](references/evidence.md). The case files in `tests/` are synthetic provenance audits; evaluate them before reading `tests/expected.md`.
