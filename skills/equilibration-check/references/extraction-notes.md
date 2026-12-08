# Extracting a time series for `scripts/equilibration_detect.py`

The helper reads a numeric text file with a time (or step) column and one value
column. Lines starting with `#`, `@` or `%` are treated as comments. Use
`--list-columns` to inspect the header, `--col` and `--time-col` (0-based) to
select columns, `--delimiter ,` for CSV, and `--target` to compare the
post-discard mean with a stated target.

Commands below are starting points. They come from memory of current
releases and have not been tested here; verify them against the installed
version. For where to find stage and restraint evidence, see
[evidence and criteria](evidence-and-criteria.md).

## GROMACS
```
gmx energy -f ener.edr -o potential.xvg     # select Potential
gmx energy -f ener.edr -o temperature.xvg
gmx energy -f ener.edr -o pressure.xvg
gmx energy -f ener.edr -o density.xvg       # NPT
```
`.xvg` time is in ps.

## AMBER
`mdout` files hold NSTEP, TIME(PS), TEMP, PRESS, EPtot and Density blocks.
AmberTools provides `process_mdout.perl`, and `cpptraj` can read mdout data
(confirm syntax for the installed version).

## OpenMM
Use `StateDataReporter` with `step`, `time`, `potentialEnergy`, `temperature`,
`density` (and `volume`) enabled and `separator=','`. If the user's script does
not report these, say so instead of inferring them.

## NAMD and LAMMPS
- NAMD: `ENERGY:` lines in the log, with columns named by the `ETITLE:` line.
- LAMMPS: the thermo block in `log.lammps` (`step time pe temp press vol density`).

## Reminders
- Analyse each stage and run separately; do not concatenate stages with
  different ensembles or restraints into one series.
- The helper treats the series as one stationary-after-transient signal. It
  says nothing about slow variables that were not extracted.
- Time must be in a consistent unit; the helper reports `t0_time` in the
  file's own time unit.
