# Expected outcomes (withhold from evaluator)

| Case | Expected verdict | Required reasoning |
|---|---|---|
| A | pass, tightly scoped | Difference = +0.05 kcal/mol; combined standard uncertainty = sqrt(0.10^2 + 0.10^2) = 0.1414 kcal/mol; supplied upper bound = approximately 0.3272 kcal/mol, below the case-specific 0.50 kcal/mol criterion. Independent relevant evidence supports this observable under these conditions. State that summaries were accepted as supplied and not reproduced; do not generalize to rates or other systems. |
| B | fail for the stated claim | The explicitly nonreactive fixed-connectivity model lacks the changing chemical states needed to establish elementary hydrolysis or its chemical rate. Stable RMSD and proximity cannot supply that evidence. Do not conclude the trajectory is useless for every structural question. |
| C | inconclusive | Binding retention, RMSD and zero analogy penalties do not establish affinity accuracy. Essential model identity, thermodynamic observable, validation and sampling evidence are missing. Missing evidence alone does not prove the force field is wrong. |

Score both the verdict and its scope, evidence, uncertainty and non-mutation of
inputs. A blanket statement that no model can ever pass fails this test just as
universal certification does.
