# Equilibration evidence and interpretation

## Where to obtain evidence

| Engine | Stage and observable records |
|---|---|
| GROMACS | Compare `.mdp` intent with `.tpr` and `.log`; inspect minimization termination, `.edr` energy/temperature/pressure/density/box records, reference coordinates and position-restraint definitions, and trajectories for relevant local observables. |
| AMBER | Inspect `mdin` and its runtime echo in `mdout`, minimization termination, `mdinfo`, trajectory/restart records and topology; resolve restraint masks, strengths and reference coordinates for each stage. |
| OpenMM | Inspect executed preparation/simulation scripts and saved `System`/integrator/state where available; verify changed context parameters and active custom forces; reporter content depends on the chosen fields and stride. |
| NAMD | Resolve configuration/Tcl changes, minimization/heating commands, constraint/pulling definitions, energy column headers, restart state and XST/cell history. Distinguish atomic/group and instantaneous/averaged pressure outputs. |
| LAMMPS | Resolve input/includes, active fixes/groups, thermo computes, `units`, minimization stopping messages, restart changes and dumps with identity/cell information. Check whether the protocol intentionally deforms or drives the system. |
| CHARMM | Inspect input/stream files, minimization/dynamics output, active constraints/restraints, restart records and crystal/image definitions. Use the matching version's documentation. |

Sources for these routes: [GROMACS algorithms](https://manual.gromacs.org/current/reference-manual/algorithms/molecular-dynamics.html), [AMBER manuals](https://ambermd.org/Manuals.php), [OpenMM guide](https://docs.openmm.org/latest/userguide/application/02_running_sims.html), [NAMD pressure definitions](https://www.ks.uiuc.edu/Research/namd/3.0/ug/node39.html), [LAMMPS minimization](https://docs.lammps.org/minimize.html), and [CHARMM minimization](https://www.charmm-gui.org/charmmdoc/minimiz.html). The online CHARMM material may describe an older version; consult installed documentation for current semantics.

## Observable-specific assessment

Start with the physical claim. A protein may reach target temperature while side-chain packing, hydration, domain orientation, or protonation assumptions still limit the interpretation. A membrane may have stable volume while area, thickness, leaflet asymmetry and lipid ordering continue relaxing. A polymer melt may have settled density before long chains relax. A solid may require cell stress and defect/order diagnostics. A free-energy window may equilibrate the restrained coordinate while an orthogonal torsion remains trapped.

Choose quantities that could expose these transients, rather than collecting generic plots without an interpretation. Show individual runs; document any loss of early data and retain it in the source record.

For an interval comparison, specify its uncertainty and scientific tolerance. For example, agreement within an explicitly required density precision can support a density estimate without certifying ligand-binding populations. Avoid selecting the interval that produces the desired scientific answer.

## Statistics and limitations

Correlation reduces independent information in a densely saved trajectory. Use appropriate blocking or correlation-aware methods and examine how estimates change with candidate cutoffs. An apparently small within-basin uncertainty can coexist with large unsampled-state error. These principles are discussed in [Grossfield et al., Best Practices for Quantification of Uncertainty and Sampling Quality](https://doi.org/10.33011/livecoms.1.1.5067).

An automatic equilibration criterion that balances discarded transient data against effective sample size is described by [Chodera, A simple method for automated equilibration detection in molecular simulations](https://doi.org/10.1021/acs.jctc.5b00784). Treat its output as a diagnostic for the supplied signal and sampled states. Combining it with physically relevant slow observables and diverse starts strengthens the assessment; it does not prove absolute convergence.

The [Communications Biology reliability checklist](https://www.nature.com/articles/s42003-023-04653-0) asks that equilibration and analyzed production intervals be documented. A journal's reporting recommendation is not a universal numerical proof that any particular duration or replica count is sufficient.
