# Validation record for the initial MD QC collection

Date: 2026-12-08. Agent: Codex. Independent child agents evaluated skills they did not author. The exact runtime model/snapshot identifier was not exposed to the evaluators; no specific model version is asserted. This record documents synthetic decision testing, not scientific validation of an MD dataset.

## Format and consistency checks

- Each of the ten entry points passes the bundled skill-creator `quick_validate.py` validator, including YAML frontmatter and skill naming.
- Each entry point is below the repository's suggested 300-line limit.
- Local Markdown links and JSON fixtures were checked; expected outcomes are separate from case inputs.
- `git diff --check` was used to check whitespace errors.
- The skills contain no executable simulation code, native-format parsers, or large trajectories.

## Independent forward-testing method

For each skill, an evaluator received the entry point, relevant references, and its three synthetic cases. The evaluator was instructed not to read `expected.md` or the answer key. It performed the requested scoped audit, including arithmetic where applicable, and recorded a verdict, evidence, limitations, and next steps. The authoring coordinator then compared the recorded output with the withheld decision invariants. Evaluation was based on scientific reasoning and scope, not identical wording.

Positive cases intentionally limit the claim to what the small fixture can establish. Some cases stipulate provenance or previously computed statistics; a successful answer must acknowledge that these were not independently reconstructed. Negative cases contain demonstrable errors. Missing-evidence cases should remain inconclusive rather than become false passes or unsupported accusations of failure.

## Recorded outcomes

| Skill | Positive case | Negative case | Missing-evidence case |
|---|---|---|---|
| Input and topology | Pass for exact toy-model record match and zero net charge | Fail: +1.2 e charge discrepancy and missing (4,6) exclusion | Inconclusive without effective production model |
| Force-field suitability | Pass for stated conformer observable: bound 0.3272 kcal/mol below the fixture's 0.50 kcal/mol criterion | Fail for a hydrolysis/rate claim using an explicitly nonreactive model | Inconclusive from pose retention and parameter scores |
| Run health | Pass for supplied NVT record; energy exchange is not an NVE failure | Fail: intended NPT has pressure control disabled; constraint failure precedes NaN | Inconclusive from snapshot/RMSD alone |
| Equilibration | Pass for density and radius of gyration at the fixture's stated precision | Fail: ongoing density relaxation, unintended restraints, residual force 28 times its prescribed target | Inconclusive for ligand population from global RMSD |
| Trajectory integrity | Pass: all three minimum-image bond distances are 0.10 nm | Fail: changed atom order, overlapping time labels, reinitialised state | Inconclusive without identity, units, time and box metadata |
| Reproducibility | Pass for the explicitly stipulated text-level inventory only | Fail: 300 K versus 330 K, retained restraints and continuations mislabeled as replicas | Inconclusive for exact reproduction from final PDB |
| Sampling and convergence | Pass for synthetic mean 0.499123; run-level 95% interval [0.488956, 0.509291] meets the stated precision | Fail: half-interval drift +0.396 to +0.407 despite a similar pooled mean | Inconclusive from mean and error alone |
| Analysis validity | Pass: minimum-image distance 0.20 nm at both frames | Fail: reported 0.80 nm omits the minimum-image treatment | Inconclusive without cell dimensions |
| Enhanced sampling | Pass: exact static-bias recovery gives probability 0.50 | Fail: raw biased probability 0.25 reported as unbiased | Inconclusive without bias information |
| Free energies | Pass: constant offset gives +0.715393533 kcal/mol | Fail: reported sign reverses the defined transformation | Inconclusive from a final value and small error alone |

All 30 cases produced the expected scoped verdict and decisive reasoning. Independent review identified one notation issue in the NVT free-energy fixture: its thermodynamic difference was labeled G. The fixture and answer key now use Helmholtz F, and the skill explicitly matches the thermodynamic potential to the ensemble. This does not change the numerical calculation or expected verdict; the native-unit check remains +2.993206543 kJ/mol within its prespecified tolerance.

## What remains untested

No production MD simulations were run. No GROMACS, AMBER, OpenMM, NAMD, LAMMPS or CHARMM native reader was integration-tested. No real trajectory, complete statistical pipeline, experimental forward model, force field, free-energy protocol or specialized reactive/ML model was validated by these fixtures. Tool and engine guidance must be checked against the installed release during actual use.

The equilibration positive case supplies within-block standard errors without a full cross-block covariance model; it supports the explicitly scoped precision assessment, not an independently reconstructed formal equivalence test or pooled confidence interval.

Future contributions should add independently reviewable real-data examples, especially for engine-specific metadata and specialized models, and record the exact model identifier when available. Passing these decision tests does not certify that a future agent will detect every scientific or implementation error.

## Additions after the initial record

Added by a later contribution (agent: Claude, model `claude-sonnet-5-5`). These changes are not covered by the decision-test record above.

- `equilibration-check` gained a helper, `scripts/equilibration_detect.py` (maximum-effective-samples equilibration detection, Chodera 2016), and `tests/test_synthetic.py`. The tests generate synthetic series: an exponential transient, an already-stationary series, a persistent linear drift, an OpenMM-style CSV and a NaN input. All pass. The drift case showed that detection trims a persistent drift, so the discard fraction and a whole-series drift statistic are reported and the skill text says to treat them as evidence of continuing relaxation. The three decision cases in `tests/cases.md` were not re-run against the edited `SKILL.md`; only wording about the helper was added.
- `simulation-setup-review` is a new skill adapted from the checklist in Braun et al., *Living J. Comput. Mol. Sci.* 1, 5957 (2019). It includes `scripts/extract_settings.py` (GROMACS `.mdp` and AMBER `mdin` settings and flags) with `tests/test_extract.py` on hand-written inputs, which pass. It has **not** been forward-tested with positive, negative and missing-evidence decision cases, and has not been run on real input files or by another agent. The checklist wording was recovered from a PDF with a garbled text layer; verify it against the paper. The OpenMM, NAMD and LAMMPS parameter names in its reference file are from memory.
- `qmmm-check` is a new skill, merged from drafts by Claude (`claude-opus-5-5`) and Codex (GPT-6.2 Astra) and revised by hand. Its sources are listed with quotations in `skills/qmmm-check/references/evidence.md`. All 39 sources were read in full text; quotations and DOIs were checked by script against text extracted from the PDFs, and section locators by hand. The PDFs are not in the repository. The four decision cases in `tests/cases.md` have **not** been forward-tested by an independent evaluator, and no QM/MM engine was run.

## Repeating the decision tests

Select one skill and provide its `SKILL.md`, referenced guidance, and the case inputs under `tests/` to an evaluator. For `input-topology-check`, also include `tests/raw/intended-model.json`. Do not provide `expected.md` until the evaluator has recorded its answer. Compare verdict, numerical evidence, applicability, caveats, and proposed next action; ensure source inputs were preserved. Retain disagreements as review evidence rather than editing the case to force a desired pass.
