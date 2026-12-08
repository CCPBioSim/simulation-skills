# Free-energy methods and references

## Equilibrium estimation and overlap

For fixed temperature, reduced energies are dimensionless; the appropriate
reduced potential must include the terms required by the stated ensemble.
Document the sampled state for each configuration and the state evaluated by
each energy column. Evaluate overlap on the information the estimator actually
uses; raw lambda spacing is not an overlap measurement.

Compare time-dependent and independent estimates as well as estimator-reported
errors. Error estimates describe sampled configurations and can miss unvisited
binding modes or other slow degrees of freedom. For TI, quadrature bias is
separate from uncertainty in sampled derivatives. Restraints must represent the
intended cycle, with attachment/release and standard-state terms where required.
Check net-charge changes, finite-size effects, atom mapping and soft-core paths
for the specific implementation. Do not apply a universal correction by name.

**Source:** Mey et al., *Best Practices for Alchemical Free Energy Calculations*
(2020), [DOI:10.33011/livecoms.2.1.18378](https://doi.org/10.33011/livecoms.2.1.18378),
[open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8388617/).

## Charge-changing calculations

Record net charge of the cell and its changes through the transformation,
electrostatic solver/boundary convention, box size, salt and any co-alchemical
ions. Assess the relevant finite-size artifacts/correction assumptions. A
neutral-cell strategy and an analytical correction are not universally
interchangeable. A numerical correction cannot recover unsampled configurations.

**Source:** *Guidelines for Free-Energy Calculations Involving Charge Changes*,
[open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10809403/).

## Engine-specific evidence

| Engine | Typical evidence to locate, when applicable |
|---|---|
| GROMACS | Actual run input and lambda state definitions; derivative/energy-column metadata; retained frames; BAR/MBAR/TI analysis settings |
| AMBER | Topologies, alchemical masks and soft-core settings; derivative/energy outputs; endpoint definitions; integration/analysis script |
| OpenMM | Serialized system or reproducible construction code; parameter/state definitions; sampler/reporter provenance; reduced-energy matrix orientation |
| NAMD | Alchemical configuration and mapping; FEP/TI output definitions; forward/reverse conventions; restart history |
| LAMMPS | `units` style, interaction interpolation and fixes; exact observable output; ensemble and integration definition |
| CHARMM | PERT or other method inputs; topologies/parameters; lambda/energy definitions; analysis and restart state |

These are evidence routes, not promises that every engine/version implements
every method. Check documentation for the version actually used. Do not parse
column meaning from position alone when metadata are available.

## Conditional: nonequilibrium switching

Obtain work conventions, complete protocol and initial-state preparation.
Establish whether forward/reverse directions start from the required equilibrated
ensembles, whether work includes the required contributions, and whether rare
work values dominate the exponential estimate. Check independent switching
histories, overlap between forward/reverse work distributions and sensitivity to
protocol duration/sample count. Use an estimator justified for those data.

**Source:** Crooks, *Entropy production fluctuation theorem and the
nonequilibrium work relation for free energy differences* (1999),
[DOI:10.1103/PhysRevE.60.2721](https://doi.org/10.1103/PhysRevE.60.2721).
This establishes a relation under assumptions, not a guarantee of practical
finite-sample convergence.

## Scope boundaries

A binding PMF additionally needs coordinate/measure, restraints and reference
state analysis; a profile minimum alone is not a binding free energy. Endpoint
methods such as MM/PBSA and MM/GBSA involve distinct approximations and are not
certified by an alchemical pass. State what quantity they estimate and seek a
method-specific assessment instead of substituting this checklist.
