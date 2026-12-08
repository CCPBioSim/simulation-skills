---
name: forcefield-suitability-check
description: >
  Assess whether a molecular simulation model is suitable for a stated scientific
  observable or claim. Use for "can I trust this force field?", "are these ligand
  parameters reliable?", or "can this model describe the process I am studying?".
---

# Force-field suitability check

## Purpose

Assess model adequacy for a specific question using chemical coverage, independent
validation and sensitivity evidence. Distinguish implementation correctness,
statistical precision and physical accuracy. This skill reviews existing evidence;
it does not declare a force field universally correct or choose a replacement by
brand, release date or popularity.

## Scope

- **Engines:** engine-neutral review for GROMACS, AMBER, OpenMM, NAMD, CHARMM and
  LAMMPS; the applicable unit is the actual model and protocol, not the engine name.
- **Inputs:** scientific question and observable; system and conditions; effective
  model specification/version; parameter provenance; validation references/data;
  uncertainty and sampling information; any existing sensitivity calculations.
- **Not covered:** exhaustive topology verification, trajectory processing,
  numerical stability, independent convergence analysis or parameter fitting.
  Identify those dependencies without claiming to have completed them.
- **Read-only:** preserve raw inputs/results. Write review outputs only to a
  user-specified directory. Propose new benchmarks or simulations separately;
  do not alter parameters, rerun simulations or send data to external services.

## Procedure

1. State the precise claim and observable to be assessed, the required accuracy
   if supplied, and relevant chemistry, phase, composition, temperature, pressure,
   pH/protonation and experimental conditions. If these are unknown, narrow the
   review to what is documented and mark the missing essential context inconclusive.
2. Record the model actually used: force-field versions, component models, water/
   ions, charge treatment, protonation choices, custom parameters and protocol
   conventions. If implementation is unverified, state that dependency. A model
   name or a completed trajectory does not demonstrate its correct application.
3. Map the claim onto degrees of freedom and physics the model can represent.
   Examine fixed connectivity, fixed protonation/charges, polarization, chemical
   reactions, charge transfer, coordination exchange, imposed structural biases
   and environmental assumptions where relevant. Distinguish a known excluded
   process from a merely uncertain approximation. [R1]
4. Assess chemical and state coverage using model papers, validation datasets and
   parameterization records. Check ligands, cofactors, modifications and metal sites
   explicitly. Establish charge-method consistency and inspect assignment penalties,
   but treat penalties as analogy diagnostics rather than calibrated errors or
   universal acceptance thresholds. Absence of missing-parameter errors is not
   parameter validation. [R2, R3]
5. Review evidence for the relevant local physics and ensemble observables: conformer
   and torsional energetics, geometries, interactions, solvation, binding, structure,
   populations, kinetics or material properties as appropriate. Separate fit targets
   from independent validation and identify which conditions/chemistries transfer.
   Do not interpret agreement on one property as validation of unrelated properties.
6. For experimental comparisons, verify matching construct, state, composition,
   conditions, observable definition and averaging. Include uncertainty from the
   simulation, measurement and forward model where available; account for relevant
   dependence or covariance. Label SD, SE and confidence intervals distinctly.
   Assess any supplied, justified acceptance criterion; do not invent a universal
   energy, distance or percentage cutoff. [R1]
7. Review sampling sufficiency for each comparison. Poor sampling can mimic force-
   field bias and precise estimates can still have systematic error. Separate
   established model failures from inconclusive comparisons. Agreement with a
   restrained starting structure or a quantity used in fitting is not independent
   predictive validation.
8. Review sensitivity to scientifically plausible, disputed assumptions: relevant
   protonation/tautomer states, metal models, charges, water/ions, parameters and
   independent force fields. Compare like observables with uncertainty and matched
   conditions. Agreement increases robustness within the tested alternatives;
   disagreement alone does not identify which model is correct.
9. For specialized models, read only the applicable entries in
   [specialized checks](references/specialized-models.md). Do not apply all-atom
   thresholds to coarse-grained, reactive, QM/MM, ML or materials models.
10. Conclude at the level supported by the evidence. Identify the smallest useful
    missing benchmark, sensitivity calculation or specialist review, its purpose
    and the claim it would affect. Separate repair of a model from reanalysis of
    trajectories generated by that model; modified parameters cannot retroactively
    change their sampled Hamiltonian.

## Criteria

| Check | Pass | Warn | Fail | Justification |
|---|---|---|---|---|
| Representable process | Required process is represented with supported assumptions | Potentially important approximation is unresolved | Claimed process requires degrees of freedom explicitly absent from the model | Scope must match the scientific question [R1] |
| Relevant validation | Independent, relevant evidence supports the requested accuracy/scope | Partial coverage, uncertain transfer or unresolved diagnostics | Adequate evidence demonstrates unacceptable behavior under a justified criterion | Parameter assignment is distinct from validation [R2, R3] |
| Comparison quality | Conditions, observable and uncertainties are meaningfully matched | Bounded mismatch complicates interpretation | Confirmed analysis/comparison error invalidates the offered validation | An inappropriate comparison cannot establish physical accuracy |
| Sensitivity | Tested disputed assumptions do not materially change the scoped conclusion | Conclusions depend on plausible alternatives | An unsupported strong claim contradicts a demonstrated limitation | Cross-model agreement is supportive, not proof |
| Essential evidence | Enough evidence exists for a bounded conclusion | Remaining concerns are explicitly limited | Do not fail a model just because evidence is absent | Missing claim, identity, validation or sampling information can make suitability inconclusive |

Aggregate as **fail** for a demonstrated claim/model incompatibility or material
failure; otherwise **inconclusive** if essential evidence is absent; otherwise
**warn** for unresolved material concerns; otherwise **pass** for the explicitly
bounded question. Preserve per-check verdicts and uncertainty. A pass does not
certify other observables, conditions or chemical systems.

## Output

Report the claim and scope, model and evidence provenance, overall and per-check
verdicts, observed-versus-reference values with units/uncertainties, the applicable
criterion, limitations and proposed next steps. Separate implementation concerns,
model limitations, sampling limitations and comparison/analysis artifacts.

## Caveats and references

Do not validate a model using stability, low RMSD, a bound ligand, negative potential
energy, small statistical error or lack of warnings alone. Do not rank different
Hamiltonians by raw potential energy. Raw interaction energy is not binding free
energy, and retained metal geometry under bonded terms is not independent evidence
for exchange dynamics. See [sources](references/sources.md) for R1-R3.
