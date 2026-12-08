# simulation-skills

A community collection of [agent skills](https://agentskills.io) for **quality checking molecular dynamics (MD) simulations**, maintained under CCPBioSim.

Existing MD agents and skills mostly automate *running* simulations (setup, production, analysis). The skills here focus on the other question: **can this simulation be trusted?** Each skill packages one QC task (what to check, how to check it, how to interpret the result) so that an AI coding agent, or a human, can apply it consistently.

> Status: early scaffold. No skills have been contributed yet. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Repository layout

```
skills/<skill-name>/     one folder per skill (SKILL.md + optional references/ and scripts/)
template/                copy this to start a new skill
docs/                    survey of existing work, checklist mapping, design notes
CONTRIBUTING.md          how to propose, write, test and submit a skill
```

## Planned skill areas

Each area maps to sections of community checklists (see [docs/checklist-mapping.md](docs/checklist-mapping.md)).

| Area | Examples of what a skill checks |
|---|---|
| Input and topology sanity | Protonation, missing atoms, force-field and water-model consistency, net charge, ligand parameter provenance |
| Equilibration | Plateau of energy, temperature, pressure, density and box; RMSD drift |
| Run health | Input-file audit (thermostat/barostat, timestep, constraints, cutoffs, PME), NaNs, constraint warnings, NVE energy conservation |
| Convergence and sampling | Replica count, block averaging, autocorrelation, need for enhanced sampling |
| Trajectory artefacts | PBC problems, molecules jumping across the box, self-interaction with periodic images |
| Experimental cross-checks | B-factors, NMR observables, SAXS |
| Reproducibility and reporting | Software versions, seeds, file deposition, auto-filled checklist |
| Enhanced sampling / free energy | PLUMED, FEP overlap and convergence |

## Using a skill

Skills follow the `SKILL.md` convention (YAML frontmatter plus Markdown instructions). To use one, copy its folder into your agent's skills directory, for example `~/.claude/skills/` for Claude Code, or `.claude/skills/` inside a project.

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
