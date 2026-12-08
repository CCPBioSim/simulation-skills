# Method-specific enhanced-sampling checks

## Static umbrellas

For a static bias `V(x)` at the same temperature, target-ensemble weights are
proportional to `exp(beta V(x))` within a single biased ensemble. Combining
multiple windows requires their relative normalization, handled by an applicable
WHAM/MBAR or equivalent estimator. Do not normalize each window arbitrarily and
average histograms as if the windows had equal target probability.

Check overlap, normalization, periodic coordinates, sampling correlations and
orthogonal metastability. A histogram gap may reflect insufficient sampling;
do not invent support by smoothing it away. Check density/probability measures,
restraint conventions and any Jacobian/reference-state terms required by the
scientific interpretation. A PMF along an arbitrary coordinate is not automatically
a standard binding free energy.

**Source:** Shirts and Chodera, *Statistically optimal analysis of samples from
multiple equilibrium states* (2008),
[DOI:10.1063/1.2978177](https://doi.org/10.1063/1.2978177).

## Metadynamics and adaptive bias

Verify the exact algorithm and version before choosing a reweighting formula.
Well-tempered metadynamics, ordinary metadynamics, OPES and other adaptive
schemes are not interchangeable labels. Check hill heights/widths, deposition
interval, bias factor where applicable, grids, restart history and all additional
biases. Use log weights or another numerically stable implementation when large
energy differences make exponentiation fragile.

PLUMED's tutorial explains that both repeated exploration of the chosen CV and
a stable estimated free-energy profile can still be insufficient. Time-dependent
and final-bias reweighting prescriptions have different assumptions; identify
which is used. Include relevant walls/restraints in ensemble recovery or state
explicitly that the target remains restrained.

**Sources:** [PLUMED metadynamics tutorial](https://www.plumed.org/doc-v2.9/user-doc/html/advanced-methods.html),
[PLUMED METAD documentation](https://www.plumed.org/doc-v2.10/user-doc/html/_m_e_t_a_d.html),
and Tiwary and Parrinello, *A Time-Independent Free Energy Estimator for
Metadynamics* (2015),
[DOI:10.1021/jp504920s](https://doi.org/10.1021/jp504920s).
Use the installed version's documentation for executable commands.

## Replica exchange

Separate walker identity from thermodynamic-state identity and verify mapping
through exchanges/restarts. Check whether each target state receives useful
configuration diversity rather than only frequent exchanges of similar
configurations. Round trips are a mixing diagnostic, not a convergence proof.
For Hamiltonian exchange, the exchange criterion and analysis depend on the
relevant Hamiltonians; temperature-only assumptions may be wrong.

**Source:** Sugita and Okamoto, *Replica-exchange molecular dynamics method for
protein folding* (1999),
[DOI:10.1016/S0009-2614(99)01123-9](https://doi.org/10.1016/S0009-2614(99)01123-9).

## Engine handling and scope limits

Inspect native method inputs or plugin inputs alongside the MD engine's actual
run settings. For PLUMED, retain inputs, CV output, HILLS or other bias records,
grids and restart options as required by the method. Other engines/plugins need
equivalent evidence, not necessarily PLUMED filenames. Replica-exchange engines
need exchange logs and a recoverable mapping between frames and states.

Support means the scientific checks can be applied to documented data; it does
not imply an available reader for every binary format or built-in support for
every algorithm in every engine. Missing native support should lead to a
documented export or an inconclusive check, not fabricated tool output.

Kinetic estimators such as infrequent-metadynamics recovery have additional
assumptions about bias placement, transition dynamics and event statistics.
Refer those to method-specific validation; this skill's equilibrium pass does
not certify a rate.
