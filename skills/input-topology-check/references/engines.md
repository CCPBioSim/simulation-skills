# Engine evidence map

Use installed-version help and the corresponding official manual before invoking
commands. These are inspection routes, not promises that a parser is installed.
Use a native reader or an established library that preserves the required fields;
if it drops exceptions, virtual sites or custom forces, mark those checks incomplete.
Do not infer full parameter coverage from a library merely opening the trajectory.

| Engine | Evidence to inspect | Important limitation |
|---|---|---|
| GROMACS | Production `.tpr` inspection (for example, version-appropriate `gmx dump`), log, effective `.mdp` output, original `.top`/`.itp` includes and preprocessing diagnostics | A fresh preprocessing run can resolve different files or macros. Prefer the actual production `.tpr`; source includes establish provenance. |
| AMBER | Production `prmtop`/`parm7`, initial/restart coordinates, `mdin`, `mdout`, LEaP/parameterization scripts and logs, custom parameter files | Residue names alone do not establish the parameter model. Inspect exclusions, charges, scaling, patches and masses using a suitable topology reader. |
| OpenMM | Serialized production `System`, topology, integrator, run script, state/checkpoint provenance, XML and custom-force definitions | Topology records are distinct from force parameters. A newly constructed System may differ from the production System. Check particle order, exceptions, virtual sites and context parameter changes. |
| NAMD | Actual configuration and included Tcl, PSF, parameter/stream files, log and coordinate/restart files | PSF connectivity does not contain the complete nonbonded protocol or every parameter value. Resolve Tcl-dependent choices and parameter-file order. |
| CHARMM | Executed input, log, PSF, topology/parameter/stream files, patches and nonbonded commands | Patches and later commands can change the effective system. Inspect their executed results, not just the initial RTF. |
| LAMMPS | Executed input/includes, log, data/restart files, pair/bond/angle/dihedral styles and coefficients, units, `special_bonds`, atom types and element map | Atom-type numbers need not identify elements. Hybrid and many-body models require style-specific interpretation; biomolecular 1-4 assumptions are not universal. |

No new production run is needed to inspect existing evidence. If native tooling
cannot inspect a file, request the relevant exported records or describe the
unsupported checks. Do not substitute a guessed topology and present it as the
one used for the simulation.

Read-only extraction can create derived files in the user-specified output directory.
Keep input hashes/provenance when producing those extracts. For sensitive comparison
calculations, describe the exact proposed setup and limitations before treating a
numerical discrepancy as proof of an implementation error.

Official manuals: [GROMACS](https://manual.gromacs.org/),
[AMBER](https://ambermd.org/Manuals.php),
[OpenMM](https://docs.openmm.org/),
[NAMD](https://www.ks.uiuc.edu/Research/namd/),
[CHARMM](https://academiccharmm.org/documentation),
[LAMMPS](https://docs.lammps.org/).
Select the run's version; current defaults may differ from those used historically.
