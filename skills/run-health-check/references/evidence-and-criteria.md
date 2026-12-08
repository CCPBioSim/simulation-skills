# Numerical evidence and engine notes

Use manuals for the installed version, not undocumented defaults recalled from another release. The routes below identify useful evidence; they are not claims that every format or feature has an implemented parser in this skill.

## Engine evidence

| Engine | Inspect | Particular interpretation risks |
|---|---|---|
| GROMACS | Production `.tpr`, original/resolved `.mdp`, `.log`, `.edr`, `.cpt`, trajectories and topology; use documented `gmx dump`, `gmx energy`, and file checks as appropriate | Logs and compiled inputs reveal actual integrator/coupling settings. LINCS/SETTLE/SHAKE warnings can be downstream symptoms. Check restart continuity and which energy quantity is reported. |
| AMBER | `mdin`, runtime echo and diagnostics in `mdout`, `mdinfo`, topology, restart and trajectory files; record sander/pmemd variant and version | Match intended control parameters with values actually used. Inspect SHAKE failures, temperature/energy anomalies, output stride and stopping status. Consult the versioned reference manual for parameter semantics and defaults. |
| OpenMM | Construction script, serialized `System`/integrator if saved, force field and custom force definitions, platform properties, checkpoint/state, reporter output | A construction script can differ from the executed context. Check integrator and barostat settings, masses/constraints, custom forces, and what the reporters actually saved. Coordinate-only output is insufficient for many tests. |
| NAMD | Configuration including sourced Tcl, startup log and energy column headers, restart coordinates/velocities/cell state, DCD/XST where present | Read column definitions; atomic and group pressure are different outputs. Check multiple-time-step and rigid-bond settings, pressure coupling geometry, and restart state. |
| LAMMPS | Input script and included files, log/thermo output, data/restart files, dump with atom IDs and cell information | Establish `units`, boundary conditions, active fixes, computes and groups. Interpret lost atoms against intended evaporation/open boundaries. Inspect neighbor lists and communication cutoffs; ignoring the error does not fix instability. |
| CHARMM | Input/stream files, resolved parameters/PSF, output, trajectory, restart and crystal/image definitions | Inspect dynamics/integrator choices, constraints, nonbonded/image settings, ensemble controls and warning levels. Suppressed warnings do not establish acceptable dynamics. |

Engine sources: [GROMACS errors](https://manual.gromacs.org/current/user-guide/run-time-errors.html), [GROMACS algorithms](https://manual.gromacs.org/current/reference-manual/algorithms/molecular-dynamics.html), [AMBER manuals](https://ambermd.org/Manuals.php), [OpenMM running simulations](https://docs.openmm.org/latest/userguide/application/02_running_sims.html), [NAMD pressure control](https://www.ks.uiuc.edu/Research/namd/3.0/ug/node39.html), [LAMMPS error details](https://docs.lammps.org/Errors_details.html), and [CHARMM dynamics documentation](https://www.charmm-gui.org/charmmdoc/dynamc.html). The online CHARMM documentation is versioned and may be older than the user's installation.

## Choosing useful numerical tests

- **NVE:** establish an appropriate conserved quantity and compare drift and fluctuations against meaningful precision requirements. Record system normalization and time unit, such as energy per mole per nanosecond, rather than an unlabeled slope. Decreasing the timestep can distinguish integration error from other sources, but only when other settings remain comparable.
- **NVT/NPT:** energy exchange is expected. Inspect stationary distributions and algorithm-specific behavior; a flat total-energy trace is not the goal. Do not assume that a thermostat compensating for integration heating makes the underlying numerics acceptable.
- **Kinetic tests:** correct degrees of freedom and constraints matter. Distinguish sampling of kinetic-energy distributions from mean-temperature control. Report correlated-data handling and statistical uncertainty.
- **Ensemble tests:** nearby state points must have usable overlap and appropriate equilibrium data. A failed test may be caused by analysis assumptions or poor statistics as well as simulation defects; investigate before assigning a physical cause.
- **Long-range interactions:** examine cutoffs, smoothness, neighbor rebuilds, electrostatic accuracy, and periodic geometry when they plausibly explain drift or instability. Changing a setting may change the Hamiltonian as well as numerical error.

These tests are described in [Testing for physical validity in molecular simulations](https://doi.org/10.1371/journal.pone.0202764) and the [physical_validation documentation](https://physical-validation.readthedocs.io/en/stable/). Their success does not validate a force field against experiment.

## Conditional systems

- **Membranes and interfaces:** check pressure tensor/coupling geometry, surface-tension assumptions, area/volume changes and boundary treatment against the intended physical system. Semi-isotropic coupling is not a universal rule for every interface.
- **Crystals, solids and polymers:** check lattice/cell degrees of freedom and intentional periodic connectivity. A solute-isolation criterion is inappropriate for a periodic material; inspect the physically intended deformation and stress conditions.
- **Polarizable, QM/MM, ab initio or ML-potential MD:** inspect electronic/polarization convergence, auxiliary degrees of freedom, force consistency and model-specific integrators. Classical thermostat traces alone cannot establish reliable forces.
- **Nonequilibrium and driven systems:** identify work/heat input and expected nonstationarity. Apply conservation/ensemble tests only when their assumptions hold; do not condemn the intended response to a changing field as an equilibration failure.
- **Reduced units:** retain the native convention and physical mapping. Never relabel reduced energy or pressure as physical units without a defined conversion.
