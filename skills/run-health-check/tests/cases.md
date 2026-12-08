# Synthetic run-health cases

These are small, invented reasoning fixtures, not trajectories from physical simulations and not engine-parser integration tests. Give the evaluator the skill and one case at a time; do not provide `expected.md`.

## Case A

User request: "Check whether these records show an ensemble-control mismatch or a numerical failure during this interval. Do not certify sampling or force-field accuracy."

Intended protocol: NVT at 300 K, fixed periodic box, Langevin dynamics. Runtime configuration record: Langevin thermostat target 300 K, friction 1 ps^-1; no barostat; fixed box. Standard masses, constraints on bonds to hydrogen, timestep 1 fs. The system and timestep were previously validated for this protocol; that prior validation is outside this small record. Requested and completed steps: 100,000. Full log reports normal completion and no warnings/non-finite values.

Energy reports, in kcal/mol, are values for the whole simulated system:

| Step | Temperature (K) | Total energy (kcal/mol) | Volume (nm^3) |
|---|---:|---:|---:|
| 0 | 301 | -5010 | 100 |
| 20000 | 299 | -4980 | 100 |
| 40000 | 300 | -5020 | 100 |
| 60000 | 302 | -4990 | 100 |
| 80000 | 298 | -5015 | 100 |
| 100000 | 300 | -4985 | 100 |

No trajectory, velocity distribution or independent timestep test is included in this fixture.

## Case B

User request: "Was this production run healthy? I expected NPT."

Intended protocol: NPT, 300 K and 1 bar, equilibrated solvated molecule in a closed periodic box. Effective runtime echo: thermostat active at 300 K; pressure coupling disabled. Requested steps: 1,000,000. Log excerpts:

```text
step 20000: temperature 300.1 K; potential energy -25000 kcal/mol
step 20120: constraint algorithm failed for atoms 140 and 141
step 20121: temperature NaN; potential energy NaN
Fatal termination at step 20121
```

No intentional atom removal, variable particle number or time-dependent external field was part of the protocol. Geometry before step 20120 is not supplied.

## Case C

User request: "Can you certify that the integrator and ensemble were correct?"

Available evidence: a single final PDB snapshot with no box record and an RMSD plot that looks flat. The user recalls using a 2 fs timestep but has not supplied the actual engine/version, topology, input, log, energy record or velocities.
