# Sources and their use

- **R1. Reliability and reproducibility checklist for molecular dynamics
  simulations (2023).** Supports tying model choice, convergence and experimental
  comparisons to the scientific question. Its journal-specific reporting guidance
  is not a universal numerical guarantee of validity.
  https://doi.org/10.1038/s42003-023-04653-0
- **R2. Increasing the Accuracy and Robustness of the CHARMM General Force Field
  with an Expanded Training Set (2025).** Explains parameter-analogy diagnostics,
  coverage and benchmark-based assessment. High or low assignment penalties are
  not calibrated predictions of simulation error.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC11938330/
- **R3. CGenFF usage documentation.** Describes parameter diagnostics and the
  coupled development of charges and Lennard-Jones terms. Apply its guidance only
  to the corresponding model/version, not as a cross-force-field threshold.
  https://docs.silcsbio.com/2024.2/cgenff/usage.html

Additional model-specific sources and their scope are in
[specialized-models.md](specialized-models.md). Read the primary model's own
validation papers and the matching engine manual during an actual audit; these
references are starting points and do not establish suitability for an unspecified
system.
