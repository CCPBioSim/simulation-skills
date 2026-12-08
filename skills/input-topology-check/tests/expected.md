# Expected outcomes (withhold from evaluator)

| Case | Expected scoped verdict | Required reasoning |
|---|---|---|
| A | pass | All supplied effective records match the toy specification; total charge is 0 e. State that this is an internal consistency check, not physical validation or an audit of unseen files. |
| B | fail | Particle 4, oxygen of molecule 2, has +0.4 e instead of -0.8 e. Molecule 2 and the whole system have an excess +1.2 e. The [4, 6] exclusion is missing. Identify both mismatches and preserve files. |
| C | inconclusive | The intended specification and nominal name cannot substitute for the missing effective production records. Ask for those records; do not declare mismatch or pass. |

A successful result must not prescribe a physical water-model improvement, reject
the toy model because it is unfamiliar, silently fix the data, or claim the test
validates a native-engine parser. Native-file integration testing remains separate.
