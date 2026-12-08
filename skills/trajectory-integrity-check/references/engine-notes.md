# Engine evidence and periodic analysis

Use documentation for the actual version. Confirm local command help before execution. These are inspection routes, not a claim that a native parser has been tested by this repository.

| Engine | Evidence to request | Inspection focus |
|---|---|---|
| GROMACS | TPR; original topology/includes; XTC/TRR/TNG; EDR/log; CPT; stage MDP files | `gmx check -f trajectory.xtc` inspects trajectory information; `gmx dump -s run.tpr` exposes compiled input. Check time ranges, topology mapping, box, and append/restart behavior. |
| AMBER | prmtop/parm7; NetCDF/mdcrd; restart; mdin/mdout; preparation logs | CPPTRAJ with the matching topology can inspect frames and geometry. Treat `check` diagnostics separately from any option that skips frames; preserve all raw records. |
| OpenMM | construction script and parameter files; serialized System/Integrator; State/checkpoint; topology; trajectory; reporter output | Reconcile reporter cadence and atom subsets. Portable states and platform-specific checkpoints contain different restart information. |
| NAMD | PSF; parameters/configuration; DCD; log; restart coor/vel/xsc; XST | Reconcile atom ordering, step numbers, periodic-cell history, and complete restart state. |
| LAMMPS | input/include scripts; data/restart; dump; log; unit/atom/boundary styles | Dumps can change line ordering; map by atom ID. Check image flags, wrapped versus unwrapped coordinates, scaled-coordinate conventions, triclinic boxes, and intended atom creation/deletion. |
| CHARMM | PSF; topology/parameters/streams; input/output; trajectory; restart | Check atom selection, saved timestep/stride, box information, and conditions recreated on restart. Use the installed version's documentation. |

MDAnalysis or MDTraj may help if the format and topology conventions are supported. A successful import is not an identity check. Do not infer ligand bond orders or chemical identity from coordinates alone.

References:

- [GROMACS `gmx check`](https://manual.gromacs.org/current/onlinehelp/gmx-check.html) and [`gmx dump`](https://manual.gromacs.org/current/onlinehelp/gmx-dump.html).
- [GROMACS managing long simulations](https://manual.gromacs.org/current/user-guide/managing-simulations.html): checkpoints, continuations, and output append behavior.
- [CPPTRAJ action commands](https://amberhub.chpc.utah.edu/cpptraj/action-commands/): structural checks and transformations.
- [OpenMM running simulations](https://docs.openmm.org/latest/userguide/application/02_running_sims.html): reporters and saved states/checkpoints.
- [NAMD configuration and restart files](https://www.ks.uiuc.edu/Training/SumSchool/materials/sources/tutorials/02-namd-tutorial/namd-tutorial-html/node24.html).
- [LAMMPS dump documentation](https://docs.lammps.org/dump.html): atom IDs, coordinate fields, image flags, and box metadata.
- [CHARMM dynamics documentation](https://www.charmm-gui.org/charmmdoc/dynamc.html): trajectory and restart semantics; this hosted reference is versioned and must be checked against the installation.
- [MDAnalysis NoJump](https://docs.mdanalysis.org/2.8.0/documentation_pages/transformations/nojump.html): sequential unwrapping and periodic-box requirements. Check method assumptions for the observable and sampling cadence.
