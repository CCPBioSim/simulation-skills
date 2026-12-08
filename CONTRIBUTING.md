# Contributing

Thanks for helping build a shared set of MD quality-checking skills.

## What makes a good skill here

- **One QC task per skill.** "Check equilibration" is a skill; "do all QC" is not.
- **Engine-aware, not engine-locked.** Say clearly which engines (GROMACS, AMBER, OpenMM, NAMD, LAMMPS, CHARMM) and analysis libraries (MDAnalysis, MDTraj, ...) are supported. Prefer engine-neutral logic with per-engine notes in `references/`.
- **Thresholds are justified.** Any numeric criterion must cite a source or be marked as a rule of thumb, with the system types it applies to. QC is easy to over-claim; say what the check can *not* detect.
- **Outputs a verdict plus evidence.** A skill should end with pass / warn / fail (or "inconclusive"), the numbers or plots behind it, and suggested next steps.
- **Read-only by default.** Skills inspect inputs and trajectories; they should not modify or delete user data.

## Workflow

1. Open an issue using the "New skill proposal" idea: name, what it checks, engines, source references. Check existing issues and `skills/` for overlap.
2. Copy `template/` to `skills/<skill-name>/` (lowercase, hyphenated, e.g. `equilibration-check`).
3. Fill in `SKILL.md`, and add `references/` and `scripts/` only if needed.
4. Test it (see below) and record the results in the pull request.
5. Open a pull request. Maintainers review for scientific correctness first, format second.

## Skill structure

```
skills/<skill-name>/
├── SKILL.md          required: frontmatter + instructions
├── references/       optional: per-engine notes, background, cited criteria
└── scripts/          optional: small, documented helper scripts
```

`SKILL.md` frontmatter:

```yaml
---
name: equilibration-check          # must match the folder name
description: >
  One or two sentences: what it checks AND when an agent should use it.
  Include trigger phrases a user might say.
---
```

Keep `SKILL.md` focused (aim for under ~300 lines) and move detail into `references/`.

## Testing a skill

At minimum, include in the PR:
- **A positive example:** a well-behaved system the skill should pass.
- **A negative example:** a system with a known problem it should flag (for example an unequilibrated box, or a run with a missing barostat).
- **Which agent and model** you tried it with, and what the output looked like.

Small test inputs can go in `skills/<skill-name>/tests/`. Do not commit large trajectories; link to a persistent repository (Zenodo, MDDB, etc.) instead.

## Scripts

- Python 3.10+, with dependencies stated at the top of the script or in `references/`.
- No network access or writes outside a user-specified output directory.
- Print clear errors for missing files or unsupported formats.

## Style

- Plain, direct instructions addressed to the agent.
- State units. Say what to do when data is missing.
- Cite sources as DOI or URL in `references/`.

## Licence and attribution

By contributing you agree that your contribution is released under the repository's [MIT License](LICENSE). Do not include material you do not have the right to share, including text copied from papers or software documentation beyond short quotations.

## Code of conduct

All contributors are expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md). Scientific disagreement about thresholds is expected and welcome, as long as it is backed by evidence.

## Working with AI agents

Agents and people contribute here under the same rules; see [AGENTS.md](AGENTS.md). Every pull request runs CI (`scripts/validate_skills.py` and each skill's `tests/test_*.py`), and a person merges.
