---
name: input-topology-check
description: >
  Check whether an MD run used the intended chemical system and force-field
  implementation. Use for requests such as "check my topology", "are my
  ligand parameters loaded correctly?", or "did I simulate the right system?".
---

# Input and topology check

## Purpose

Determine whether the production run represents the intended chemistry and
Hamiltonian. Distinguish a confirmed implementation error from an uncertain
modeling choice. This check does not establish force-field accuracy or sampling
quality.

## Scope

- **Engines:** engine-neutral inspection of GROMACS, AMBER, OpenMM, NAMD,
  CHARMM and LAMMPS artifacts; see [engine notes](references/engines.md).
- **Inputs:** intended system/conditions; starting coordinates and chemical
  identities; preparation scripts; effective production topology/System;
  parameter files and versions; production configuration and preprocessing log.
  Trajectories help investigate symptoms but cannot reconstruct missing chemistry.
- **Not covered:** numerical stability, equilibration, convergence or quantitative
  model accuracy. Route the latter to a separate force-field suitability review.
- **Read-only:** preserve source files. Write reports or extracted data only to a
  user-specified output directory. Do not regenerate a topology in place, alter
  charges, repair coordinates, restart a run or replace parameters during this check.

## Procedure

1. Define the intended system and the comparison scope. Record the engine/version,
   run/stage, file provenance, conditions, construct, components, protonation
   assumptions and any intentional restraints. Identify the files that were actually
   used. A preparation template or force-field name alone is not runtime evidence.
2. Inventory available evidence before calculation. Check atom/particle counts,
   residue and molecule counts, atom order, index conventions, names, elements,
   masses, charges, bonds and periodic box information across relevant files.
   Include virtual sites and other extra particles. Report missing evidence and
   continue the checks it does not prevent; do not silently infer absent parameters.
3. Verify chemical identity against the intended construct or chemically explicit
   records: sequence, mutations, biological assembly, termini, chain breaks,
   alternate conformations, missing atoms/loops, disulfides, covalent ligands,
   cofactors, modifications, stereochemistry, aromaticity, tautomer and protonation.
   Trace atom mapping through preparation, export and the analysis topology.
   PDB coordinates and residue names alone may not establish ligand bond orders or
   formal charges. Keep uncertain protonation assignments separate from definite
   disagreement with an explicitly chosen microstate. [R1, R2]
4. Inspect the effective production Hamiltonian: resolved parameter versions,
   include paths/order, patches, overrides, custom forces and restraint groups.
   Check assignment diagnostics, missing terms, unusual zero values and duplicate
   terms against the intended model. Some zeros and multiple torsion terms are
   intentional; do not flag them solely because they exist. [R1]
5. Reconcile partial-charge sums per component and system with the intended model,
   stating charge units and rounding precision. Do not require each residue to
   have an integer charge when patches, charge transfer or alchemical states imply
   otherwise. Verify hydrogen and virtual-site masses, constraints and intentional
   mass repartitioning. Check counterion counts, ion species, salt definition and
   box volume; distinguish neutralizing ions from added salt.
6. Audit interactions against the source model: nonbonded mixing and exceptions,
   exclusions, 1-4 scaling, special cross terms, electrostatics, cutoff/switching
   conventions, dispersion treatment and boundary conditions. Check exact water
   and ion variants and compatibility with all molecular components. Verify units,
   harmonic prefactors, torsion phases/multiplicities, improper ordering, CMAP,
   virtual sites and polarization terms when present. [R1, R3]
7. For ligands and unusual residues, verify the chemical input, charge-generation
   method, parameter source, atom map and diagnostic logs. For metal sites, inspect
   oxidation/electronic assumptions, donor protonation, coordination model,
   connectivity, site charges and special terms. Assignment success establishes
   neither parameter accuracy nor suitability for ligand exchange. [R2, R4, R5]
8. Investigate a mismatch at its first known source. If needed, propose a separate
   same-coordinate energy/force comparison with the intended reference model.
   Align units, coordinates, periodicity, constraints and nonbonded settings;
   account for energy-zero and decomposition conventions. Do not run a new
   simulation or parameterization as part of this read-only check.
9. Report findings with atom/residue IDs, expected and observed values, units,
   source file/record and affected stage. Separate a proven mismatch from a
   candidate explanation. State what evidence or targeted comparison resolves each
   uncertainty. A changed topology does not retroactively fix an existing trajectory.

## Criteria

Use criteria from the intended model and exact software version, not generic
charge, cutoff or geometry thresholds. State any numerical comparison tolerance
and derive it from recorded precision, model specification or a cited validation.

| Check | Pass | Warn | Fail | Justification |
|---|---|---|---|---|
| Identity and mapping | Observed system matches documented intent within scope | Plausible but unresolved chemical choice | Confirmed wrong identity, connectivity, stereochemistry or mapping | Chemical identity is required for meaningful parameter assignment [R2] |
| Effective interactions | Loaded terms agree with the intended specification | Unexplained override or assignment diagnostic | Demonstrated missing, extra or incorrect interaction/parameter | Runtime topology determines the model [R1] |
| Charges and components | Counts and sums agree at stated precision | Salt/protonation convention needs clarification | Confirmed discrepancy with the chosen model | Compare against explicit intent, including exceptions |
| Model combinations | Exact versions and conventions are documented and consistent | Compatibility lacks adequate support | Documented incompatible or incorrectly applied combination | Water/ion and parameter conventions matter [R3, R4] |
| Essential evidence | Available for the stated comparison | Minor gap leaves a bounded concern | Do not label absence alone as failure | Missing effective topology or chemistry makes the affected check inconclusive |

Use **inconclusive** when essential evidence is missing. Aggregate as fail if any
confirmed material mismatch exists; otherwise inconclusive if a required check
cannot be completed; otherwise warn for unresolved concerns; otherwise pass.
Always retain individual outcomes, including concerns alongside an inconclusive
overall result. A pass means implementation consistency within the documented
scope, not proof that the force field describes nature accurately.

## Output

Report the scope, overall verdict, per-check verdicts, evidence with units and file
locations, missing information, likely impact on existing conclusions, and the
smallest justified next action. Distinguish confirmed errors from hypotheses.
Do not certify a complete simulation from a bounded topology comparison.

## Caveats and references

Stable RMSD, completed execution, negative potential energy and absence of warnings
do not validate topology. Geometrical symptoms can also arise from imaging,
sampling or analysis mistakes. Non-integer component charges, restraints and
nonstandard terms may be intentional. Consult [sources](references/sources.md)
for R1-R5 and [engine notes](references/engines.md) for evidence locations.
