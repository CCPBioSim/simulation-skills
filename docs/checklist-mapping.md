# Mapping skills to community checklists

Working document. As skills are added, record which checklist items each one covers so gaps are visible.

Primary source: *Reliability and reproducibility checklist for molecular dynamics simulations*, Communications Biology (2023), https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10014944/

| Checklist section | Skill(s) | Status |
|---|---|---|
| 1. Convergence of simulations and analysis | `equilibration-check`, `sampling-convergence-check`, `analysis-validity-check`, `enhanced-sampling-check`, `free-energy-check` | initial guidance and synthetic cases |
| 2. Connection to experiments | `forcefield-suitability-check`, `analysis-validity-check` | initial guidance; no dedicated experimental-observable calculator |
| 3. Method choice (model accuracy and sampling technique) | `input-topology-check`, `forcefield-suitability-check`, `run-health-check`, `enhanced-sampling-check`, `free-energy-check` | initial guidance and synthetic cases |
| 4. Code and reproducibility | `reproducibility-check`, `trajectory-integrity-check` | initial guidance and synthetic cases |
| Setup/topology details within sections 3 and 4 | `input-topology-check`, `run-health-check`, `reproducibility-check` | initial guidance and synthetic cases |
| Equilibration within section 1 | `equilibration-check` | initial guidance and synthetic cases |

The four numbered sections above were checked against the full published checklist. Setup and equilibration are cross-cutting subtopics, not additional numbered sections. The source's publication-specific replica recommendation is not used here as a universal convergence certificate: applicability, precision and sampling evidence must still be assessed for each claim.

This mapping describes coverage, not compliance certification. See the [audit guide](md-audit-guide.md) and [validation record](validation.md) for scope and limitations.
