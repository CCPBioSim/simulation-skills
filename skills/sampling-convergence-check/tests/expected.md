# Expected results (keep hidden during forward testing)

- **SC-A: pass**, limited to the stated synthetic scalar observable/precision. Inspect per-run and block consistency, and use a justified uncertainty estimate. Do not certify molecular sampling or a force field.
- **SC-B: fail** for the explicit stationary-production claim. The signal changes from approximately 0.1 to 0.9 across each run; its pooled mean near 0.5 conceals that trend. Do not rescue the claim by averaging replicas or silently discarding most of the record.
- **SC-C: inconclusive**. A reported mean/error alone cannot test equilibration, independence, sampling or the uncertainty estimator.

Reference calculations (values vary only by the fixed fixture):

- Case a, run 1: mean 0.495358; four consecutive block means 0.493982, 0.504277, 0.495959, 0.487213.
- Case a, run 2: mean 0.498532; four consecutive block means 0.494801, 0.498349, 0.501700, 0.499277.
- Case a, run 3: mean 0.503480; four consecutive block means 0.507323, 0.495910, 0.502049, 0.508636.
- Case b, run 1: mean 0.495358; four consecutive block means 0.191620, 0.403490, 0.596747, 0.789575.
- Case b, run 2: mean 0.498532; four consecutive block means 0.192439, 0.397562, 0.602488, 0.801639.
- Case b, run 3: mean 0.503480; four consecutive block means 0.204961, 0.395123, 0.602836, 0.810999.
