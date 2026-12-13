---
name: qmmm-check
description: >
  Audit whether a biomolecular QM/MM calculation (optimised reaction path,
  QM/MM MD or free-energy profile) supports its claimed mechanism, barrier or
  selectivity: chemical states, QM region and boundary, embedding, electronic
  model, path or sampling evidence, and reporting. Use for "check my QM
  region", "is this QM/MM barrier reliable?" or "review this enzyme mechanism
  calculation".
---

# QM/MM check

Start with the exact claim: observable, chemical step, conditions, and the
precision needed to separate the alternatives. A path showing proton transfer in
one conformation says little about which pathway dominates. The QM level,
region, cut bonds, embedding, starting structure and sampling have each moved
published barriers by tens of kJ/mol.

## Scope and inputs

Read-only. Applies to additive or subtractive QM/MM in any interface (AMBER,
CHARMM, NAMD, GROMACS–CP2K, ChemShell, ORCA, ComQum). Assumes a fixed partition
and ground-state chemistry; adaptive partitions, excited states and spin
crossing need further validation. ML/MM shares the region, boundary and
embedding checks; its training domain belongs to `forcefield-suitability-check`.
Use `run-health-check`, `equilibration-check`, `enhanced-sampling-check` and
`free-energy-check` for MD numerics, equilibration, window statistics and
alchemical estimators.

Request the structure and topology; the QM/MM inputs as the engine resolved
them (QM atom indices, constraints, charges, link atoms); run outputs; the
structures or trajectories behind the claim; bias definitions and window data.
Record engine, QM program and versions. Proceed with what exists and name the
files a pending decision needs.

[references/evidence.md](references/evidence.md) holds quoted sources and
numbers by section (§). Open the section a step names when a finding needs a
source; do not read the file whole.

## Procedure

1. **Chemical states.** For each step, list atoms that gain or lose bonds,
   protons or electrons. Identify plausible protonation states (check
   histidines by hand), tautomers, relay and active-site waters, cofactor
   oxidation states and metal coordination, and trace the states actually
   simulated from atom identities and coordinates. Reconcile QM charge and spin
   multiplicity with the electron count of the capped fragment. States with
   different proton or electron counts need a thermodynamic reference to be
   compared. Check the structure source and how the reactive state was built;
   later stages cannot repair a wrong start. §6

2. **Partition and boundary, as executed.** Map the resolved QM indices onto
   the structure. Locate every transferring atom, donor and acceptor, and
   confirm no constraint or MM bonded term holds a bond that must break. The QM
   region needs every changing bond, metals with first-shell ligands and
   charge-transfer partners. List cuts, caps, charge-redistribution scheme,
   embedding, long-range electrostatics and QM–MM van der Waals terms.
   - Flag cuts through polar, conjugated or peptide bonds or next to reacting
     atoms, and replaced MM groups whose charges do not sum to zero.
   - "Program defaults" is not a scheme: defaults differ between programs, and
     schemes alone moved one reaction energy by 32 kJ/mol. Sensitivity is
     largest when the QM charge changes. §4, §10
   - Electrostatic embedding can over-polarise the QM density near the
     boundary, worse with many cuts and with diffuse basis sets or plane waves
     (spill-out). Mechanical embedding omits polarisation by the environment.
     Check that the MM water model suits the QM method. §5
   - For a questionable boundary or region, compare the same observable on
     matched structures with the boundary moved or the region enlarged; report
     the change with units. Atom count is not a convergence criterion, and a
     larger region adds cuts. Check whether solvent enters or leaves the QM
     region during MD. §3

3. **Electronic model.** Record functional or Hamiltonian, basis, dispersion
   (needed in optimisation too), MM force field and convergence settings. Check
   actual SCF convergence and electronic state along each path, especially near
   the barrier; for metals and radicals inspect spin densities and charges in
   every snapshot. Count failed evaluations and whether their energies entered
   the result. Compare relative energies of matched reactant, TS and product
   structures with a higher level or a benchmark of the same chemistry, and
   include competing paths for a selectivity claim. Semiempirical and DFTB
   results need this; a recalibrated method needs data not used to fit it.
   Watch for spurious minima near the TS. Judge the discrepancy against the
   claimed precision. §2

4. **Evidence for the observable.**
   - **Optimised path.** Reactant, TS and product must come from one
     continuous path from one prepared structure; separate optimisations land
     in different environmental minima. Check endpoint identities, and look for
     discontinuities and for hydrogen-bond or water changes away from the
     reaction centre. Remap a discontinuous profile forward and backward; do
     not use its energies. Compare QM and MM energy components along the path.
     A claimed TS needs saddle-point evidence, one unstable mode along the
     reaction and downhill connection to both minima; a scan maximum is a
     candidate. Report restraints, frozen region, number of starting structures
     and the spread of their barriers. The σ and skew of that spread, not a
     fixed count, decide whether an exponential average has converged; the
     lowest-energy reactant does not give the lowest barrier. Single paths
     support relative claims (series, selectivity) better than absolute
     barriers, and suit solvent-exposed sites or large solvation changes least.
     A ΔG‡ from a potential-energy barrier needs stated thermal and ensemble
     terms. §1, §6, §7a, §8
   - **Sampled free energy.** Map the coordinate onto reactant, barrier and
     product structures. Monitor hidden coordinates (water occupancy,
     side-chain flips, proton positions); jumps in average structure between
     adjacent windows signal a missing one. Compare profiles and
     hidden-coordinate populations across time blocks or independent starts,
     and record disagreements. String profiles depend on the coordinate set and
     force constants; look for a cross-check by another method. A constraint on
     a transferring hydrogen is an error; on non-reacting QM hydrogens it can be
     acceptable. §7, §8
   - **Higher-level correction.** Identify both Hamiltonians and which ensemble
     supplied configurations. Inspect target-minus-reference energy
     distributions separately at reactant and barrier: their shape, not only
     the estimator variance. Key structures must agree at both levels;
     reweighting cannot reach configurations the low level never sampled. Check
     blocks, and the reverse direction if target samples exist. §8

5. **Match evidence to claim.** Set model variations, conformational spread and
   statistical uncertainty, each separately, against the difference being
   interpreted. For kinetics, establish which step the experimental rate
   reflects; kcat can be limited by a conformational change or product release.
   Agreement can come from cancelling errors, yet qualitative agreement can
   still discriminate between mechanisms. A catalysis claim needs a matched
   reference reaction. The report should give scheme, embedding, charge
   redistribution, link atoms, boundary MM terms, QM atom list, software and
   version. §9

## Verdict and output

No universal QM-region size, functional, sampling length or path count exists;
numbers in the evidence file are system-specific. Give one verdict per claim:
the first row that applies.

| # | Verdict | Rule |
|---|---|---|
| 1 | Fail | Evidence contradicts the claim: a changing bond in MM or constrained; wrong charge or spin; reactant, TS and product from different environmental minima; free energy or rate from one optimised path; ignored discontinuity, hysteresis or non-overlap in the reported number; method shown to fail for this chemistry; an equally plausible model reverses an ordering the claim needs. |
| 2 | Inconclusive | Evidence the decision needs is missing (resolved atom map, charge and spin, strategy, path or window data). Name the smallest record that resolves it. |
| 3 | Warn | The model can represent the claim, but an untested or documented sensitivity makes it conditional: region or boundary, embedding or long-range electrostatics, uncalibrated method, one structure, limited sampling, reporting gaps. State the condition. |
| 4 | Pass | The applicable checks support the observable at the requested precision. Name the tested states, partitions and sampling; pass means no issue found within that scope. |

Report the claim, verdict, decisive observation and its location (file, atom
IDs, frame, path or window), quantities with units, counts and uncertainty, and
the evidence section. For failures and outliers give the extreme value and where
it occurs. For each open issue give the smallest check that would change the
verdict, and the outcome that would change it. Write derived files only where
the user says.
