# Analysis notes and references

## Periodic geometry

An apparent jump at a periodic boundary is not necessarily molecular damage.
Use box-aware distances for contacts and interactions. Reconstruct molecules
when the observable requires a connected structure. Continuous unwrapping for
displacements is a separate operation and must respect temporal continuity and
changing cell dimensions. Sparse saved frames can make boundary crossings
ambiguous; never repair that ambiguity by inventing a trajectory.

**Source:** Kulke and Vermaas, *Reversible Unwrapping Algorithm for
Constant-Pressure Molecular Dynamics Simulations* (2022),
[DOI:10.1021/acs.jctc.2c00327](https://doi.org/10.1021/acs.jctc.2c00327).
[MDAnalysis NoJump documentation](https://docs.mdanalysis.org/2.8.0/documentation_pages/transformations/nojump.html)
describes required box information and sequential processing. Consult the
installed library version before using a particular API.

## Engine-specific reading

| Source | Items to establish before analysis |
|---|---|
| GROMACS | Matching full/stripped topology and trajectory; native versus analysis-library units; frame time and box; `trjconv` history |
| AMBER | Matching atom order in topology and NetCDF/ASCII data; available box/time metadata; cpptraj imaging and fitting history |
| OpenMM | Actual reporter format, interval and unit conversions; atom order after modeller operations; periodic metadata |
| NAMD | PSF/DCD atom order; DCD time metadata versus timestep/log; cell information and image history |
| LAMMPS | `units` style; atom IDs and sorting; wrapped/unwrapped or scaled/unscaled coordinates; image flags; triclinic cell convention |
| CHARMM | Matching PSF/trajectory; segment/atom selection; coordinate and crystal/image processing history |

Do not assume engine-native or library-returned units from a file extension.
For unsupported formats, request a documented export or use the engine's reader;
failure of one library to open a file does not establish file corruption.

## Conditional: diffusion and kinetics

Audit whether displacements remain continuous and whether removing rotation or
translation removes the signal. For diffusion, identify the fitted time regime,
dimensionality, treatment of drift, statistical dependence among time origins,
and finite-size effects. Use an appropriate correction only with its assumptions
stated; bulk isotropic formulas are not universal membrane corrections.

Thermostat/friction, mass repartitioning, coarse graining, constraints and
timestep choices can affect dynamics even when structural averages agree.
Validate their effect on the claimed kinetic property instead of imposing a
blanket prohibition. Inspect event definitions, censored intervals and temporal
resolution. Enhanced-sampling rates require a method-specific kinetic estimator
and its assumptions; arbitrary biased timestamps are insufficient.

**Sources:** Yeh and Hummer, *System-Size Dependence of Diffusion Coefficients
and Viscosities from Molecular Dynamics Simulations with Periodic Boundary
Conditions* (2004), [DOI:10.1021/jp0477147](https://doi.org/10.1021/jp0477147).
Balusek et al., *Accelerating Membrane Simulations with Hydrogen Mass
Repartitioning* (2019),
[DOI:10.1021/acs.jctc.9b00160](https://doi.org/10.1021/acs.jctc.9b00160),
[open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7271963/).

## Conditional: structural and statistical interpretation

Symmetry-equivalent ligand atoms, circular dihedrals, dynamic selections and
changing membership need explicit treatment. A radial probability density and
a Cartesian density differ by their measure; a plotted free-energy profile is
not automatically a binding free energy or activation free energy. Avoid
assigning causal mechanisms from a correlation or one representative snapshot.
Verify that snapshots represent the quantified population.

For multiple conditions, audit consistent selections, normalization, sampling
windows and treatment of replicate identities. Use `sampling-convergence-check`
to assess uncertainty and exploration after estimator validity is established.
