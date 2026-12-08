---
name: simulation-setup-review
description: >
  Reviews the setup of a molecular dynamics simulation (planned or already
  configured) against the "before and while setting up" checklist of Braun et
  al. (LiveCoMS 2019): is MD the right tool, ensemble and force field choice,
  cutoffs and long-range electrostatics, thermostat and barostat, time step and
  energy conservation, and run protocol. Use when a user asks "review my MD
  setup", "is my .mdp / mdin sensible?", "what should I check before I start
  production?", or hands over GROMACS, AMBER, OpenMM, NAMD or LAMMPS input
  files for a sanity check.
---

# Simulation setup review

Adapted from the checklist in Braun, Gilmer, Mayes, Mobley, Monroe, Prasad and
Zuckerman, "Best Practices for Foundations in Molecular Simulations", *Living
J. Comput. Mol. Sci.* 1(1), 5957 (2019), doi:10.33011/livecoms.1.1.5957
(CC BY 4.0). Items are paraphrased and reorganised, annotated with how each can
be checked, and extended with engine parameter names; these changes are ours,
not the authors'.

## Purpose
Walk through every item of the setup checklist for a given simulation, decide
which items can be checked from the user's files, which need the user's
scientific judgement, and which need a test run, and report an item-by-item
status. This is a review of *choices and settings*, not of results; for
results use the other skills in this collection (for example
`equilibration-check`).

## Scope
- **Engines:** GROMACS and AMBER have an automatic settings extractor
  (`scripts/extract_settings.py`). For OpenMM, NAMD and LAMMPS read the input
  script directly using the parameter map in `references/engine-settings.md`.
- **Inputs:** whatever exists: parameter files (`.mdp`, `mdin`, scripts),
  topology/structure, and the user's description of the scientific question.
  A review before any files exist is valid; most items are then "ask".
- **Not covered:** analysis of results, enhanced-sampling setup, free-energy
  protocol design, and polarisable or reactive force fields beyond noting
  that the user must justify them. The source checklist is written for
  newcomers and is deliberately basic; passing it does not mean a setup is
  good.

## Procedure
1. Ask what scientific question the simulation is meant to answer, what
   engine and force field are used, and whether files already exist. Do not
   infer the target temperature, pressure or ensemble; read them from the
   files or ask.
2. If GROMACS or AMBER parameter files are available, run
   `python3 scripts/extract_settings.py <file>` to get normalised settings and
   objective flags; otherwise read the files using
   `references/engine-settings.md`.
3. Go through the checklist in `references/checklist.md` section by section.
   Each item is tagged:
   - **[files]** can be judged from input files;
   - **[ask]** needs the user's scientific judgement or knowledge;
   - **[test]** needs a short run or an external comparison.
4. Give each item a status: **ok**, **concern** (with reason), **missing**
   (information not provided), or **n/a**. Never mark an item ok on the basis
   of silence; use **missing**.
5. For **[test]** items, propose the specific test and offer to help set it
   up, but do not launch simulations without the user's go-ahead.
6. Summarise.

## Status rules
- Mark **concern** when a setting contradicts the checklist item (for example
  a thermostat that does not give the correct temperature distribution, or an
  electrostatics treatment that is truncated at a cutoff smaller than the
  system in a periodic simulation).
- Numeric guidance is only what the checklist itself states: nonpolar cutoffs
  of roughly 1 to 1.5 nm are usually fine if the system is at least twice
  that size (long-range dispersion corrections may still be needed); a first
  guess for the time step is about one tenth of the period of the
  highest-frequency motion; confirm by checking energy conservation in NVE.
  Anything else (for example "2 fs is fine with constrained hydrogens") is
  common practice, not from the checklist; say so if you cite it.
- Do not apply thresholds beyond these without a cited source.

## Output
1. **Overall:** ready / ready with concerns / not ready / incomplete
   (incomplete if any critical item is missing).
2. **Item table:** section, item, status, evidence (file, parameter, value).
3. **Concerns first**, each with why it matters and what to change.
4. **Tests to run:** the NVE energy-conservation test, the force-field
   reproduction test, and the equilibration test where applicable.
5. **Questions for the user** for every **[ask]** item still open.

## Caveats
- Parameter defaults differ between engines and versions. If a parameter is
  absent from the file, report "not set in file (engine default applies)" and
  say that the default must be checked against the documentation for the
  installed version; do not assert a default from memory.
- Passing every item does not make a simulation correct. The checklist is a
  foundation, and many failure modes (force-field suitability, sampling,
  convergence) need domain-specific review.
- Checklist text was recovered from a PDF whose text layer was garbled; check
  wording against the paper if quoting it.

## References
- `references/checklist.md`: the checklist items with check type.
- `references/engine-settings.md`: parameter names per engine.
- Braun et al. 2019, doi:10.33011/livecoms.1.1.5957.
