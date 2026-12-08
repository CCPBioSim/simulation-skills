---
name: skill-name-here
description: >
  What this skill checks, and when to use it. Mention the trigger phrases a user
  might say, e.g. "is my system equilibrated?", "check my GROMACS run".
---

# <Skill title>

## Purpose
One paragraph: which failure mode or reliability question this skill addresses.

## Scope
- **Engines supported:** (GROMACS / AMBER / OpenMM / NAMD / LAMMPS / CHARMM)
- **Inputs expected:** (e.g. topology + trajectory + log/energy file)
- **Not covered:** what this check cannot detect.

## Procedure
1. Identify the engine and locate the required files. Ask the user if anything is missing.
2. Step-by-step checks, with the quantity computed and the tool used.
3. Compare against criteria (below).

## Criteria
| Check | Pass | Warn | Fail | Source / justification |
|---|---|---|---|---|
| | | | | |

## Output
Report:
- Verdict: pass / warn / fail / inconclusive
- Evidence: the numbers (and plots, if generated)
- Suggested next steps if not a pass

## Caveats
Known false positives and false negatives; system types where criteria do not apply.

## References
See `references/` for per-engine notes and the cited literature.
