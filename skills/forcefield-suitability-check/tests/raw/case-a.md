# Synthetic evidence bundle A

Claim: the fixed-charge toy model F1 predicts the equilibrium free-energy
difference G(B)-G(A) for conformers A and B of toy ligand L in solvent S at 300 K,
within the criterion below. Both conformers have identical connectivity,
protonation, charge and electronic state. No kinetics or reaction is claimed.

The stated model version, chemical identity, water/solvent combination and runtime
implementation have been independently checked for this exercise. The model's
documented coverage includes L-like chemistry and these conditions. The observable
was not used in parameter fitting. Validation used the same construct, solvent,
temperature, state definitions and standard-state convention as the simulation.
Relevant plausible protonation alternatives have negligible populations under
these stated conditions, supported by independent evidence supplied in the case.

| Evidence | Value | Uncertainty |
|---|---:|---|
| Independent reference G(B)-G(A) | 1.20 kcal/mol | Standard uncertainty 0.10 kcal/mol |
| Simulation G(B)-G(A) | 1.25 kcal/mol | Standard uncertainty 0.10 kcal/mol |

Reference and simulation uncertainties are independent and approximately normal;
no additional forward-model uncertainty applies to the supplied reference.
Independent starts, repeated transitions, block and replica estimates support the
reported simulation uncertainty for this exercise. These summaries have not been
reproduced by the evaluator.

Prespecified, case-specific acceptance criterion: the upper 95% uncertainty bound
on the absolute simulation-reference difference, computed as
`abs(difference) + 1.96 * combined_standard_uncertainty`, must be at most
0.50 kcal/mol. This criterion is a supplied decision requirement, not a universal
force-field accuracy threshold. All conclusions must remain limited to the
specified equilibrium conformer difference and conditions.
