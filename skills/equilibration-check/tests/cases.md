# Synthetic equilibration cases

These invented tables test interpretation, not engine parsing or physical simulation accuracy. Give the evaluator the skill and a case without `expected.md`. Block SE values below are supplied fixture data, computed with within-block correlation accounted for; they are not SE values to infer from the few displayed means.

## Case A

User request: "Does the proposed 20–60 ns interval support my average density within 0.5% and mean solute radius of gyration within 0.02 nm? Do not claim other observables have equilibrated."

Intended/effective production: NPT at 300 K and 1 bar, correctly configured stochastic thermostat and pressure control; production is unrestrained. Minimization met its prespecified force criterion, followed by documented heating and density relaxation. Final restraint release was at 0 ns. Two runs use independent starts/velocities. No warnings, missing segments or restart changes occurred. The initial 0–20 ns data showed density relaxation and were excluded before the density comparison was performed.

Each block is 10 ns. Density is g/cm^3; radius of gyration is nm. Reported SEs are 0.001 g/cm^3 and 0.003 nm for each block. The study's precision requirements above were declared before analysis.

| Run | Block (ns) | Density | Radius of gyration |
|---|---|---:|---:|
| 1 | 20–30 | 0.999 | 1.501 |
| 1 | 30–40 | 1.001 | 1.498 |
| 1 | 40–50 | 1.000 | 1.502 |
| 1 | 50–60 | 1.000 | 1.499 |
| 2 | 20–30 | 1.001 | 1.500 |
| 2 | 30–40 | 0.999 | 1.503 |
| 2 | 40–50 | 1.000 | 1.499 |
| 2 | 50–60 | 1.000 | 1.501 |

Repeating the comparison after excluding an additional 10 ns changes each run's density by less than 0.0004 g/cm^3 and radius of gyration by less than 0.002 nm. Instantaneous pressure reports span approximately −300 to +300 bar; the full production pressure estimate is 1.1 ± 0.8 bar (SE). This fixture includes no binding-state or torsional-population analysis.

## Case B

User request: "Can I call the complete 0–40 ns interval equilibrated for unrestrained structural and density analysis?"

Intended production: unrestrained NPT after minimization to maximum force below 10 kcal/(mol Å). Actual minimization log: stopped at step limit; maximum force 280 kcal/(mol Å). Heating completed at 300 K. Effective production input retains heavy-atom positional restraints throughout 0–40 ns; no release schedule exists. RMSD remains around 0.05 nm. Density-block SE is 0.001 g/cm^3:

| Block (ns) | Density (g/cm^3) |
|---|---:|
| 0–10 | 0.90 |
| 10–20 | 0.94 |
| 20–30 | 0.97 |
| 30–40 | 1.00 |

No later data exist. The user has not supplied the maximum-force atom or nearby geometry.

## Case C

User request: "How many nanoseconds should I discard before computing the ligand's bound-state population?"

Available: mean temperature 300 K and a single global protein RMSD plot that appears flat after 2 ns. No ligand-state time series, contact/state definitions, trajectory, restraints, stage logs, or independent runs are available. The complete simulation duration is 10 ns.
