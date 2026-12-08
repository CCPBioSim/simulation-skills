# Specialized model branches

Read only the branch relevant to the scientific question. These are additional
evidence requirements, not claims that these model classes are unsuitable.

## Coarse-grained models

Inspect mapping, bead types, version, resolution, solvent/electrostatics treatment,
elastic networks or other structural biases, and the properties used in fitting.
Assess whether the target requires atomistic detail or transitions suppressed by
the model. Separate structural/thermodynamic validation from kinetic validation.
Do not assume one universal conversion from coarse-grained to physical time.
For Martini protein models, the developers explicitly discuss structure biases
and system-dependent effective time scaling:
https://cgmartini.nl/docs/tutorials/Martini3/ProteinsI/Tut4.html

## Metal sites and reactive models

Inspect oxidation/spin assumptions, donor chemistry, coordination topology and
parameter provenance. A fixed bonded coordination model may address fluctuations
within a specified site while being unable to represent changes in connectivity.
For reactive models, check relevant chemical elements, oxidation/charge states,
reaction pathways, charge-equilibration treatment and training/validation coverage;
the label "reactive" alone does not establish the accuracy of a barrier or rate.
MCPB.py's original bonded-metal parameterization paper:
https://doi.org/10.1021/acs.jcim.5b00674

## QM/MM and ab initio dynamics

Record electronic-structure method, basis/pseudopotentials, total charge and spin,
QM region, boundary/link treatment, embedding, polarization treatment and any
double-counted or missing interactions. Review existing sensitivity to QM region
and theory level, electronic convergence, representative configurations and
sampling. For reaction free energies, inspect thermodynamic states and reaction-
coordinate adequacy; a single optimized pathway is not an ensemble free energy.
Avoid assuming that adding QM automatically resolves model uncertainty.
BioExcel's specialist workshop identifies these model/protocol choices and sampling
as validation issues:
https://www.youtube.com/watch?v=iF05I-r6YW8

## Machine-learned interatomic potentials

Record the exact checkpoint, training-reference method and supported elements,
charges, phases, environments and conditions. Examine held-out, deployment-relevant
energy/force/property tests; near-duplicate train/test configurations can give
misleading accuracy. Inspect out-of-domain configurations and the calibration of
any uncertainty diagnostic. Low ensemble disagreement alone is not proof of accuracy.
Consider reference-method bias separately from the fit to that method.
Morrow, Gardner and Deringer, *How to validate machine-learned interatomic
potentials* (2023), supports numerical and physically guided validation:
https://doi.org/10.1063/5.0139611

## Materials, interfaces and nonbiological systems

Identify the intended phase, composition, density, pressure/temperature, surfaces,
defects, electrostatic boundaries and required mechanical/transport properties.
Review appropriate property benchmarks and model transfer to interfaces or defects;
a bulk fit does not by itself validate a different environment. Many-body and hybrid
models need their own functional-form and cross-interaction checks. Distinguish
implementation verification (for example, force/energy consistency) from empirical
validation. The KLIFF framework discusses this distinction for interatomic models:
https://doi.org/10.1016/j.cpc.2021.108218
