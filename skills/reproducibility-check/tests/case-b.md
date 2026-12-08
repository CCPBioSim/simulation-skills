# Synthetic evidence case B

Request: assess whether the protocol description and archived inputs describe the same study.

Methods say: all production simulations used 300 K and no ligand position restraints. Saved effective production input and the execution log both specify a temperature target of 330 K and an active position-restraint force on ligand atoms. The archive's only ligand parameter include points to `/home/example/private/ligand.params`, which is absent. A README labels `run2` and `run3` as independent seeds; their job scripts instead continue the final checkpoint of `run1` sequentially. All jobs report successful termination.

No other production input, log, custom parameter file, or replica seed record is supplied.
