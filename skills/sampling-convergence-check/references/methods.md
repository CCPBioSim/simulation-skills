# Statistical and engine notes

## Evidence and definitions

For a stationary, equally spaced scalar signal, one common convention is
`g = 1 + 2 sum_{k>=1} rho(k)` and `N_eff = N/g`, with a justified truncation or
regularization of the estimated autocorrelation. State the convention and time
unit; some software defines the integrated correlation time differently.
An estimate is observable-specific and can be unreliable when transitions are
rare. Block lengths must be long enough to address relevant dependence while
leaving enough blocks to assess uncertainty; do not silently declare either
condition satisfied. Report inability to resolve the correlation scale.

Do not replace per-run uncertainty and run-to-run comparisons with a single
pooled frame count. A hierarchical or replicate-level analysis may be appropriate
when comparing conditions. Preserve pairing or shared randomness if it exists.
An occupancy of zero in a finite record is not proof that the equilibrium
probability is zero. Automated burn-in detection sees only the supplied signals.

**Source:** Grossfield et al., *Best Practices for Quantification of Uncertainty
and Sampling Quality in Molecular Simulations* (2019),
[DOI:10.33011/livecoms.1.1.5067](https://doi.org/10.33011/livecoms.1.1.5067).
[NIST publication record](https://www.nist.gov/publications/best-practices-quantification-uncertainty-and-sampling-quality-molecular-simulations).
This source addresses statistical sampling, not force-field systematic error.

## Engine and library handling

The logic is engine-neutral; file decoding must follow the installed reader's
version and documented units. GROMACS energy/trajectory outputs, AMBER NetCDF or
ASCII outputs, OpenMM reporter outputs, NAMD DCD/logs, LAMMPS dumps/thermo logs,
and CHARMM trajectories/output require their corresponding metadata. File
extensions alone do not establish elapsed time, ensemble or atom identity.

MDAnalysis and MDTraj can extract observables after topology, selection and
periodic-boundary validation. Their defaults need not match engine-native units.
Use a supported engine reader or documented text export if a library cannot
decode the supplied format. Do not label unsupported binary data corrupted.
Check restarted time origins and duplicate boundary frames before analysis.

## Conditional: rates and state models

For a kinetic claim, keep physical time and event definitions explicit. Inspect
event counts, observation windows, censoring, recrossings and sensitivity to
state boundaries. A run with no observed event provides limited information, not
a zero rate. Thermostats, changed masses and biased dynamics may alter kinetics.
Use `analysis-validity-check` for those validity questions. Markov/state-model
claims additionally need lag-time and state-definition sensitivity, uncertainty
from finite transitions, and predictive validation appropriate to the model.
Do not certify a state model from a plateau in one diagnostic alone.

**Additional source:** Prinz et al., *Markov models of molecular kinetics:
Generation and validation* (2011),
[DOI:10.1063/1.3565032](https://doi.org/10.1063/1.3565032).

## Interpretation limits

Sampling analysis can reveal evidence of inadequate sampling; it cannot prove
global convergence from a finite record. A pass is limited to the observable,
precision and conditions tested. If the target precision is unspecified, report
the achieved uncertainty and limitations instead of inventing a universal cutoff.
