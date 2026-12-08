# Where to find checklist-relevant settings, by engine

Parameter names are from memory of current releases. Check the documentation
for the user's installed version; names and defaults change.

| Checklist topic | GROMACS (`.mdp`) | AMBER (`mdin`, `&cntrl`) | OpenMM (script) |
|---|---|---|---|
| Ensemble | `integrator`, `tcoupl`, `pcoupl` | `ntt`, `ntp`, `ntb` | integrator type, `MonteCarloBarostat` present or not |
| Temperature target | `ref-t`, `tc-grps` | `temp0` | integrator temperature argument |
| Thermostat | `tcoupl`, `tau-t` | `ntt`, `gamma_ln` | `LangevinMiddleIntegrator`, `NoseHooverIntegrator`, etc. |
| Pressure target and barostat | `pcoupl`, `pcoupltype`, `ref-p`, `tau-p`, `compressibility` | `ntp`, `barostat`, `pres0`, `taup` | `MonteCarloBarostat`, `MonteCarloMembraneBarostat` |
| Electrostatics | `coulombtype`, `rcoulomb`, `fourier-spacing` / `pme-order` | `ntb`, `cut` (PME is on for periodic runs) | `NonbondedForce.PME` vs `CutoffPeriodic`, `ewaldErrorTolerance` |
| Cutoff for vdW | `rvdw`, `vdw-modifier`, `vdwtype` | `cut` | `nonbondedCutoff` |
| Dispersion correction | `DispCorr` | (handled by default in periodic runs; verify) | `NonbondedForce.setUseDispersionCorrection` |
| Periodicity | `pbc` | `ntb` | box vectors set or not |
| Time step | `dt` | `dt` | integrator step size |
| Constraints | `constraints`, `constraint-algorithm` | `ntc`, `ntf` | `constraints=` in `createSystem`, `rigidWater` |
| Restraints | `define = -DPOSRES` | `ntr`, `restraint_wt`, `restraintmask` | restraint forces added in script |
| Restart / velocities | `continuation`, `gen-vel` | `irest`, `ntx` | state or checkpoint loading |
| Output frequency | `nstxout-compressed`, `nstenergy` | `ntwx`, `ntpr` | reporters' interval |

## Thermostat and barostat: what to flag
The checklist asks that thermostats and barostats give the correct
*distributions*. As widely documented, weak-coupling (Berendsen) thermostats
and barostats do not sample the correct ensemble distributions: the
thermostat suppresses kinetic-energy fluctuations and the barostat suppresses
volume fluctuations. Flag them as **concern** for production runs, and
explain that they are often tolerable for early equilibration. In AMBER,
`ntt=1` is the Berendsen-type thermostat and `barostat=1` is the Berendsen
barostat (check the manual for the installed version, since defaults vary).
In GROMACS look for `tcoupl = berendsen` and `pcoupl = berendsen`.

## NAMD and LAMMPS
- **NAMD:** `cutoff`, `switching`, `switchdist`, `PME`, `langevin`,
  `langevinPiston`, `timestep`, `rigidBonds`, `fullElectFrequency`.
- **LAMMPS:** `pair_style` (cutoff, `lj/cut/coul/long`), `kspace_style`,
  `fix nvt` / `npt` / `nve` / `langevin`, `timestep`, `fix shake`, `thermo`.
