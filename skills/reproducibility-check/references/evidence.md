# Evidence by engine and reproduction scope

These file families help locate dependencies; extensions and defaults vary by engine version. None alone establishes full provenance.

| Engine | Model/protocol evidence | Run/analysis evidence |
|---|---|---|
| GROMACS | Original and expanded topology/includes, MDP, TPR, preparation commands | Log, EDR, trajectory, CPT, index selections, analysis commands |
| AMBER | Preparation/LEaP inputs and logs, prmtop, coordinates, mdin, custom frcmod/charge files | mdout, restart, trajectory, CPPTRAJ/analysis scripts |
| OpenMM | Construction script, exact XML/custom force files, serialized System/Integrator, topology, environment | Reporter data, state/checkpoint, trajectory, analysis scripts |
| NAMD | Configuration/includes, PSF, parameter streams, starting coordinates | Logs, DCD, cell history, coor/vel/xsc restart files |
| LAMMPS | Input/includes, data/potential files, units/atom style, plugins and build | Logs, dumps with identity/box fields, restarts and postprocessing |
| CHARMM | Input/stream scripts, PSF, topology/parameters, initial coordinates | Output, trajectory, restart, analysis and selection scripts |

Preserve intermediate parameterization and analysis artifacts when they are needed to reconstruct the result. An automatically reconstructed input is a hypothesis about the original run until reconciled with execution records.

Sources:

- [Reliability and reproducibility checklist for molecular dynamics simulations](https://doi.org/10.1038/s42003-023-04653-0), Communications Biology (2023): model/protocol reporting and input availability.
- [Ten simple rules on how to create open access and reproducible molecular simulations of biological systems](https://pmc.ncbi.nlm.nih.gov/articles/PMC6336246/): preservation, accessibility, and reporting considerations.
- [GROMACS managing simulations](https://manual.gromacs.org/current/user-guide/managing-simulations.html): restart state and reproducibility limitations.
- [OpenMM running simulations](https://docs.openmm.org/latest/userguide/application/02_running_sims.html): serialization, states, and checkpoints.

Consult current primary manuals for the installed engine; do not infer defaults solely from a tutorial for another release.
