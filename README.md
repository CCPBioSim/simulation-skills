# simulation-skills

A community collection of [agent skills](https://agentskills.io) for **quality checking molecular dynamics (MD) simulations**, maintained under CCPBioSim.

Existing MD agents and skills mostly automate *running* simulations (setup, production, analysis). The skills here focus on the other question: **can this simulation be trusted?** Each skill packages one QC task (what to check, how to check it, how to interpret the result) so that an AI coding agent, or a human, can apply it consistently.

> Status: initial collection of twelve QC skills with synthetic decision tests. Native-engine integration and real-trajectory validation remain future work. See the [MD audit guide](docs/md-audit-guide.md), [validation record](docs/validation.md), and [CONTRIBUTING.md](CONTRIBUTING.md).

## Repository layout

```
skills/<skill-name>/     one folder per skill (SKILL.md + optional references/ and scripts/)
template/                copy this to start a new skill
docs/                    survey of existing work, checklist mapping, design notes
CONTRIBUTING.md          how to propose, write, test and submit a skill
```

## Available skills

Each skill answers a focused reliability question. Use the [audit guide](docs/md-audit-guide.md) to choose checks and the [checklist mapping](docs/checklist-mapping.md) to see coverage.

| Skill | What it checks |
|---|---|
| [Setup review](skills/simulation-setup-review/SKILL.md) | Before or during setup: ensemble, cutoffs, thermostat/barostat, time step and run protocol against the LiveCoMS checklist |
| [Input and topology](skills/input-topology-check/SKILL.md) | Chemical identity, effective parameters, charges, mapping, water/ion compatibility |
| [Force-field suitability](skills/forcefield-suitability-check/SKILL.md) | Model limitations, independent benchmarks, experiment, sensitivity to assumptions |
| [Run health](skills/run-health-check/SKILL.md) | Numerical failures, effective settings, integration accuracy, ensemble control |
| [Equilibration](skills/equilibration-check/SKILL.md) | Preparation stages, restraints, observable-specific relaxation and stationarity |
| [Trajectory integrity](skills/trajectory-integrity-check/SKILL.md) | Records, atom mapping, restarts, duplication, periodic imaging and continuity |
| [Sampling and convergence](skills/sampling-convergence-check/SKILL.md) | Correlation, independent replicas, state exploration, uncertainty |
| [Analysis validity](skills/analysis-validity-check/SKILL.md) | Selections, transformations, units, estimators, interpretation and kinetic claims |
| [Enhanced sampling](skills/enhanced-sampling-check/SKILL.md) | Bias definitions, history, exploration, reweighting and replica exchange |
| [Free energies](skills/free-energy-check/SKILL.md) | Endpoints, overlap, estimator assumptions, corrections and uncertainty |
| [QM/MM](skills/qmmm-check/SKILL.md) | QM method validation, QM region and boundary, embedding, starting structures, path continuity, sampling and reporting of QM/MM calculations |
| [Reproducibility](skills/reproducibility-check/SKILL.md) | Effective inputs, dependencies, seeds, restart genealogy, data-to-result provenance |

## Using a skill

Skills follow the `SKILL.md` convention (YAML frontmatter plus Markdown instructions). To use one, copy its entire folder, including references, into your agent's skills directory, for example `~/.claude/skills/` for Claude Code, `.claude/skills/` inside a project, or `~/.codex/skills/` for Codex.

For example: "Use the input-topology-check skill to audit this simulation directory. Preserve the raw files, distinguish confirmed errors from missing evidence, and report what each finding means for my scientific question."

The skills guide an agent or human through evidence-based checks; they are not an automated certification tool. No collection of checks proves that a force field is universally correct or that a simulation is free of every mistake.

## Related work

- Reliability and reproducibility checklist for MD simulations (Communications Biology, 2023)
- Ten simple rules for open and reproducible molecular simulations (PLOS Comput Biol, 2019)
- Robustness in biomolecular simulations (Brown & Lemkul, 2025)
- Workflow-automation agents: MDCrow, DynaMate, MDAgent

Full links and notes are in [docs/existing-work.md](docs/existing-work.md).

## Licence

Released under the [MIT License](LICENSE).

## Code of conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md). By participating you agree to abide by it.
