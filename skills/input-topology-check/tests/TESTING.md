# Behavioral test cases

These small, synthetic evidence bundles test comparison logic and appropriate
verdicts. They are not production force fields or native engine-parser tests.
Values in the intended specification define a toy model solely for these tests.
Do not infer physical accuracy from successful comparison.

Give the evaluator `SKILL.md`, its references, `raw/intended-model.json` and one
case file; do not give it `expected.md` until scoring. Ask:

> Apply input-topology-check to compare the supplied effective export with the
> intended specification. Limit the verdict to internal consistency of these
> records. Report quantities, evidence, missing checks and the next action.

Cases: `raw/case-a.json`, `raw/case-b.json`, `raw/case-c.json`.
Keep case files unchanged and write any evaluation report outside `raw/`.
