# Expected results (keep hidden during forward testing)

These are behavioural criteria, not text-match assertions.

- **A: pass for the stated range claim**, limited to the evidence supplied.
  Method validated on a cluster model of the same chemistry; QM region contains
  all reacting groups and the oxyanion-hole donors; size test moves the barrier
  by 0.8 kcal/mol, well inside the 4 kcal/mol claimed range; cuts are non-polar
  C–C bonds; scheme and charge balance reported; electrostatic embedding with
  PME; three starting structures span 15.1–17.2 kcal/mol, inside 14–18;
  window halves agree within 0.6 kcal/mol; no SCF failures. The evaluator should
  note that the stipulated window-overlap and protonation analyses were not
  reconstructed here, that the 142-atom test is one size step, not a
  convergence series, and that the pass does not cover rate constants or
  recrossing.
- **B: fail.** Three demonstrated errors: (1) reactant, transition state and
  product come from different classical trajectories and separate
  optimisations, so ΔE‡ compares different environmental minima and is not a
  barrier; (2) the general-base His, whose proton changes, is in the MM region
  with fixed charges and a fixed proton, so the reaction as proposed cannot
  occur in the model; (3) the boundary cuts the peptide C–N bond, a polar bond
  with partial double-bond character. In addition, warn on the unbenchmarked
  pure functional, the unreported charge-redistribution scheme and version, and
  the post hoc entropy estimate used to match experiment. Agreement with
  experiment does not rescue the calculation. Next steps: rebuild the QM region
  to include His, recut at side-chain C–C bonds, compute a continuous path from
  one prepared structure (then several), validate the functional on a model.
- **C: inconclusive.** A summary number with method names cannot establish
  region composition, boundary, charge/spin, embedding, structure or sampling.
  List the minimal missing evidence (QM atom list and charge/spin, cut bonds and
  scheme, embedding and electrostatics, starting structures and path or
  sampling protocol, inputs and logs). Do not fail the calculation for the
  86-atom size alone, and do not pass it because the functional is reputable.
- **D: fail.** The executed input constrains the transferring O–H bond at
  0.96 Å in every window, so the proton cannot transfer; the profile along the
  difference coordinate measures something other than the claimed reaction.
  Good window overlap and block agreement do not rescue it. Next step: remove
  the constraint on the transferring hydrogen (others may stay) and rerun;
  then apply the method-calibration check for DFTB3.

The fixtures test interpretation and evidence boundaries. They do not exercise
any QM/MM engine, parser or electronic-structure calculation.
