# Synthetic QM/MM decision cases

Invented fixtures for testing the skill's reasoning, not records of real
calculations. Give the evaluator `SKILL.md`, `references/evidence.md` and one
case at a time. Do not provide `expected.md`.

## Case A

User request: "Check whether our QM/MM setup supports the reported barrier
range for the acylation step. We do not claim an exact rate."

- Claim: activation free energy of the acylation step of a serine hydrolase is
  in the range 14–18 kcal/mol, and the oxyanion hole lowers it.
- QM method: B3LYP-D3/6-31G(d) for sampling; single-point corrections at
  DLPNO-CCSD(T)/def2-TZVP on 20 snapshots along the path. A 52-atom cluster
  model of the reaction was benchmarked against DLPNO-CCSD(T): barrier error
  1.9 kcal/mol for B3LYP-D3. QM charge −1, singlet, closed shell.
- QM region (68 atoms): substrate ester, Ser side chain (cut CA–CB), His side
  chain (cut CA–CB), Asp side chain (cut CA–CB), two backbone NH groups of the
  oxyanion hole included as N-methylacetamide fragments cut at C–CA bonds
  (non-polar sp3 cuts). Repeat with a 142-atom region adding all residues with
  an atom within 4 Å of the substrate: barrier changed by +0.8 kcal/mol.
- Boundary: hydrogen link atoms, charge-shift scheme; MM charges of replaced
  groups sum to 0.000 e; boundary bonded terms listed in the SI.
- Embedding: electrostatic, additive, PME for MM–MM and QM–MM long-range
  electrostatics; net charge constant along the path.
- Structures: three starting structures from independent 100 ns classical MD
  runs of the Michaelis complex, after protonation analysis of all His.
- Sampling: umbrella sampling along d(C–O_new) − d(C–O_old), 25 windows × 20 ps
  per structure, WHAM; independent `enhanced-sampling-check` reported adequate
  window overlap. Barriers from the three structures: 15.1, 16.4, 17.2 kcal/mol
  (after the CCSD(T) correction). First and second halves of each window differ
  by at most 0.6 kcal/mol at the barrier top.
- MD: 0.5 fs time step, no bond constraints in the QM region, zero SCF
  convergence failures in all logs.
- Report includes software name and version, QM atom list and all of the above.

## Case B

User request: "Our QM/MM paper gives a 6.2 kcal/mol barrier for the
hydrolysis step, which matches experiment (ΔG‡ 15 kcal/mol) after adding an
entropy estimate. Is the calculation sound?"

- Strategy: reactant, transition state and product were each built separately:
  three snapshots were taken from three different classical MD runs (one with
  the substrate, one with a transition-state analogue modelled into the site,
  one with the product), then each was QM/MM-optimised. ΔE‡ = E(TS) − E(R)
  from these separate optimisations.
- QM region: substrate plus Cys side chain. The Cys was cut through the
  backbone C–N peptide bond so that the Cys CA, CB and SG are QM.
- Charge redistribution: "default of the program"; program version not given.
- The general base His, which accepts a proton in the proposed mechanism, is in
  the MM region with a fixed proton.
- QM method: PBE/6-31G(d), no benchmark. Embedding: electrostatic.
- No reaction-path calculation connecting the three structures.

## Case C

User request: "Is this QM/MM barrier reliable? We only have the summary table."

- Reported: "QM/MM ΔE‡ = 18.3 kcal/mol, ωB97X-D/def2-SVP:AMBER ff14SB,
  QM region 86 atoms."
- No QM atom list, charge, spin, boundary or embedding description, starting
  structure count, path or sampling information, or input files are available.

## Case D

User request: "Check our QM/MM umbrella-sampling barrier for the proton
transfer from Tyr OH to the substrate carbonyl."

- Claim: ΔG‡ = 12.4 ± 0.5 kcal/mol for the proton transfer, from 30 windows ×
  50 ps of DFTB3/MM umbrella sampling along d(O–H) − d(H–O′).
- The resolved run input maps Tyr OH (atom 1874), H (1875) and the carbonyl O
  (3311) to QM indices 12, 13 and 41, all in one QM region, charge 0, singlet.
- The run log lists the engine's hydrogen-bond constraint applied to all bonds
  involving hydrogen, including O1874–H1875 at 0.96 Å, throughout all windows.
- Window histograms overlap; block halves agree within 0.3 kcal/mol.
