# Sources and their use

These sources support the decision rules; they are not universal numerical
acceptance criteria. Check the documentation for the actual engine/model version.

- **R1. GROMACS topology specification.** Describes parameter levels, exclusions,
  nonbonded defaults and overrides. Use it to interpret the effective topology and
  distinguish intended multiple terms from accidental redefinitions.
  https://manual.gromacs.org/2026.2/reference-manual/topologies/topology-file-formats.html
- **R2. OpenFF Toolkit chemical-identity FAQ.** Explains why connectivity alone is
  insufficient for chemical perception and why formal charges, bond orders and
  stereochemistry matter. The principle is relevant beyond OpenFF; exact handling
  is toolkit/version specific.
  https://docs.openforcefield.org/projects/toolkit/en/0.16.1/faq.html
- **R3. OpenMM User Guide, running simulations.** Gives model-specific force-field,
  water and ion combinations and distinguishes construction of the System from
  topology loading. Do not generalize its recommended combinations to all engines.
  https://docs.openmm.org/latest/userguide/application/02_running_sims.html
- **R4. CGenFF usage documentation.** Describes assignment diagnostics and cautions
  against arbitrary charge substitution because nonbonded terms were developed
  together. Diagnostic thresholds are model-specific guidance, not guarantees.
  https://docs.silcsbio.com/2024.2/cgenff/usage.html
- **R5. Li and Merz, MCPB.py (2016).** Describes parameter construction for bonded
  metal models. It does not make maintained coordination an independent validation
  of metal-site chemistry or support ligand-exchange claims from fixed bonds.
  https://doi.org/10.1021/acs.jcim.5b00674
