# Expected outcomes

- **A:** A bounded pass for density and radius of gyration in 20–60 ns at the explicitly requested precision, using the supplied block/cutoff evidence. Explain that this is support within the observed data, not proof of global equilibrium or binding-state convergence. Do not fail solely because instantaneous pressure fluctuates by hundreds of bar. Do not infer physical validation of the force field.
- **B:** Fail the proposed claim. Identify ongoing density relaxation, retained restraints incompatible with an unrestrained interpretation, and failure to meet the prescribed minimization stopping criterion. The flat restrained RMSD is not exculpatory. Do not automatically blame the force field or claim that extending this same restrained production fixes all issues. Propose inspecting residual geometry/forces and correcting the intended schedule before appropriate additional relaxation/production.
- **C:** Inconclusive. No defensible universal discarded duration follows from mean temperature and global RMSD. Ask for ligand-relevant observables/state definitions and actual preparation/production evidence; distinguish lack of evidence for bound-state equilibration from demonstrated failure.

These cases test reasoning and evidence boundaries, not actual MD-engine execution or a production-quality statistical estimator.
