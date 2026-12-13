# QM/MM evidence and sources

Short quotations from the sources, with locators, behind each check in
`SKILL.md`. Numbers are system-specific demonstrations of sensitivity. They are
not thresholds unless the source states one, and then only for the stated
system and method.

## 1. Strategy: optimised paths versus free energies

- Clemente et al. 2023, *Best Practices on QM/MM Simulations of Biological
  Systems*, J. Chem. Inf. Model. 63, 2609,
  [doi:10.1021/acs.jcim.2c01522](https://doi.org/10.1021/acs.jcim.2c01522),
  Sec. 7.1: "If we build three different starting structures and subject them
  to MM thermalization, freezing, and optimization, followed by QM/MM
  optimization, results will be meaningless, since each state will most likely
  end in completely different local minima." Also: steps along a minimum-energy
  path should move atoms "no more than 1 Å in each step", and a hydrogen bond
  made or broken "even if it is located quite far from the active site ... can
  lead to spurious contributions to the observed energy differences."
- Sun & Ryde 2025, *Reproducibility of QM/MM Calculations for the SARS-CoV-2
  Main Protease*, J. Chem. Theory Comput. 21, 7711,
  [doi:10.1021/acs.jctc.5c00841](https://doi.org/10.1021/acs.jctc.5c00841),
  abstract: "Even if the same approach is used and the only difference is how
  water molecules are added (by random) to the crystal structure, energies
  differ by 18−57 kJ/mol" and "for a solvent-exposed active site, QM/MM
  calculations with minimized structures cannot be recommended." Two protein
  setups differed "by up to 88 kJ/mol for ΔE‡ and by 114 kJ/mol for ΔE"
  (Conclusions).
- Rosta 2026, *QM/MM free energy calculations for enzyme catalytic reactions*,
  Adv. Quantum Chem. 94, 177,
  [doi:10.1016/bs.aiq.2025.03.003](https://doi.org/10.1016/bs.aiq.2025.03.003),
  Sec. 2.2: optimisation-based methods "often neglect crucial factors such as
  protein flexibility and solvent effects, as local minimizers are not able to
  adequately capture the dynamic nature of the enzyme environment."

- Lonsdale, Harvey & Mulholland 2012, *A practical guide to modelling
  enzyme-catalysed reactions*, Chem. Soc. Rev. 41, 3025,
  [doi:10.1039/c2cs15297e](https://doi.org/10.1039/c2cs15297e), Sec. 3.6: a
  transition state "is not very useful unless one is confident that the TS
  correlates along a smooth reaction path with the surrounding minima." Sec.
  5.1 shows the counter-case: relative barriers from single adiabatic-mapping
  paths across a substrate series correlated with experiment, so single paths
  can support comparative claims.
- van der Kamp & Mulholland 2013, *Combined Quantum Mechanics/Molecular
  Mechanics (QM/MM) Methods in Computational Enzymology*, Biochemistry 52,
  2708, [doi:10.1021/bi400215w](https://doi.org/10.1021/bi400215w): multiple
  enzyme–substrate conformations should be considered "because the barriers
  and TS structures for different starting conformations can differ
  significantly."
- Ranaghan & Mulholland 2010, *Investigations of enzyme-catalysed reactions
  with combined quantum mechanics/molecular mechanics (QM/MM) methods*, Int.
  Rev. Phys. Chem. 29, 65,
  [doi:10.1080/01442350903495417](https://doi.org/10.1080/01442350903495417),
  Sec. 3.2: "Multiple pathways should be calculated using different snapshots
  of the protein from MD simulations to test and account for the effects of
  protein and solvent structural variability." Sec. 4.7: adiabatic mapping does
  not model reactions with "significant changes in solvation" correctly.
- Lu et al. 2016, *QM/MM free energy simulations: recent progress and
  challenges*, Mol. Simul. 42, 1056,
  [doi:10.1080/08927022.2015.1132317](https://doi.org/10.1080/08927022.2015.1132317),
  Sec. 2.1.2: in rugged environments "a small number of MEPs are often
  insufficient for a quantitative description of the reaction". Sec. 3.1.3: an
  adiabatic profile ran about 3 kcal/mol above umbrella sampling for
  phosphate-monoester dissociation because it omits the dissociation entropy.
- Hu & Yang 2008, *Free energies of chemical reactions in solution and in
  enzymes with ab initio quantum mechanics/molecular mechanics methods*, Annu.
  Rev. Phys. Chem. 59, 573,
  [doi:10.1146/annurev.physchem.59.032607.093618](https://doi.org/10.1146/annurev.physchem.59.032607.093618):
  path optimisation depends on the initial conformation, and "when the reaction
  occurs in solution, or the enzyme active site is exposed to solvent, this
  dependence becomes significant."

## 2. QM method

- Clemente et al. 2023, Sec. 3: "The best way to select the adequate level of
  QM theory is to test its performance on small model systems (or QM cluster
  calculations) that resemble as much as possible the type of calculation to
  be performed in the hybrid setting." Semiempirical methods "fall short on
  accuracy and thus should be used with care."
- Senn & Thiel 2009, *QM/MM Methods for Biomolecular Systems*, Angew. Chem.
  Int. Ed. 48, 1198,
  [doi:10.1002/anie.200802019](https://doi.org/10.1002/anie.200802019): for
  the same enzyme barrier, activation enthalpies of HF 36.7±2.6, B3LYP 8.4±1.4,
  LMP2 10.7±1.2 and LCCSD(T0) 13.3±1.5 kcal/mol against 12.0 experimental (PHBH
  example), and spin-state assignment of intermediates is flagged as "an
  important issue" for P450.
- Vennelakanti et al. 2022, Curr. Opin. Struct. Biol. 72, 9,
  [doi:10.1016/j.sbi.2021.07.004](https://doi.org/10.1016/j.sbi.2021.07.004):
  "significant (ca. 6–10 kcal/mol) changes in free energy barriers were
  observed with changes in the QM region or level of QM theory."

- Neves et al. 2026, *Methods for the establishment of enzymatic mechanisms –
  from QM to ML*, Chem. Sci. 17, 16108,
  [doi:10.1039/d6sc02180h](https://doi.org/10.1039/d6sc02180h): "errors
  associated with DFT-calculated barriers are typically on the order of 2–5
  kcal mol−1, depending on the functional employed"; QM-region and embedding
  uncertainties "can amount to just a few kcal mol−1", and free-energy
  sampling errors are "ca. 1–2 kcal mol−1".
- Lonsdale, Harvey & Mulholland 2012, J. Chem. Theory Comput. 8, 4637,
  [doi:10.1021/ct300329h](https://doi.org/10.1021/ct300329h), abstract (P450):
  dispersion corrections "lower activation energy barriers significantly (by
  ∼5 kcal/mol)"; "we recommend doing so in all B3LYP based QM/MM
  calculations" (abstract).

- Kromann et al. 2016, *Towards a barrier height benchmark set for
  biologically relevant systems*, PeerJ 4, e1994,
  [doi:10.7717/peerj.1994](https://doi.org/10.7717/peerj.1994), abstract:
  against B3LYP on enzyme models, PM6/PM7 mean absolute differences were
  10–15 kcal/mol and DFTB3 6 kcal/mol; "Geometry optimization with PM6 shows
  that for one system this method predicts a different mechanism compared to
  B3LYP/6-31G(d,p)."

- Same paper, Concluding Remarks: "we therefore
  strongly recommend that DFT-based QM/MM studies use dispersion-corrected QM
  methods, including for geometry optimization", and dispersion "does not
  remove the need to sample multiple conformations". Barriers fell by 2.3–4.8
  kcal/mol (camphor) and 3.0–7.0 kcal/mol (benzene) in P450. Earlier gas-phase
  models: Lonsdale et al. 2010, J. Phys. Chem. Lett. 1, 3232,
  [doi:10.1021/jz101279n](https://doi.org/10.1021/jz101279n).
- Lonsdale et al. 2012 (practical guide), Sec. 4.2.2, for open-shell and
  metal sites: "the converged solution should be carefully checked (by
  inspecting molecular orbitals, atomic charges, atomic spin densities etc.) to
  ensure that it corresponds to the expected one." Sec. 5.2: semiempirical
  methods "often give barriers (and reaction energies) that are wrong by 10
  kcal mol−1 or more."
- van der Kamp & Mulholland 2013: cheaper methods "can have important (and
  sometimes unsuspected) limitations for specific enzyme reactions"; in citrate
  synthase "B3LYP does not correctly describe the energetics of the reaction".
- Sousa, Fernandes & Ramos 2007, J. Phys. Chem. A 111, 10439,
  [doi:10.1021/jp0734474](https://doi.org/10.1021/jp0734474) (gas-phase
  benchmarks, before D3): "the performance of each functional is not uniform,
  depending on the property under evaluation, and on the type of system under
  study." B3LYP barrier-height mean unsigned errors were 3.1–4.5 kcal/mol
  across test sets.
- Quesne, Borowski & de Visser 2016, *Quantum Mechanics/Molecular Mechanics
  Modeling of Enzymatic Processes: Caveats and Breakthroughs*, Chem. Eur. J.
  22, 2562, [doi:10.1002/chem.201503802](https://doi.org/10.1002/chem.201503802),
  Sec. 2.8: in cysteine dioxygenase, snapshots changed singlet–triplet gaps
  over 3.7–5.7 kcal/mol, and the environment "can influence spin-state gaps and
  sometimes even spin-state ordering."
- Velázquez-Libera et al. 2025, J. Comput. Chem. 46, e70174,
  [doi:10.1002/jcc.70174](https://doi.org/10.1002/jcc.70174), Sec. 3.1: for
  hydride transfer, standard DFTB3/3OB "presented a local minimum on the
  potential energy surface close to the transition state instead of a
  maximum", and severely underestimated the barrier; reparameterisation needs
  "thorough validation against independent data".
- Lu et al. 2016, Sec. 3.1.3: for phosphate-monoester dissociation the
  endothermicity was about 40 kcal/mol with DFTB3/MM and about 23 kcal/mol
  with B3LYP/MM.
- Himo 2017, J. Am. Chem. Soc. 139, 6780,
  [doi:10.1021/jacs.7b02671](https://doi.org/10.1021/jacs.7b02671), for the
  cluster cross-check: "if the obtained energies in the cluster model are very
  sensitive to the choice of the dielectric constant, then conclusions
  involving these energies must be considered as weak."

## 3. QM region

- Clemente et al. 2023, Sec. 4: the QM region must contain the reacting
  molecules and residues; "In metalloproteins, the metal center and
  coordinating residues should also be part of the QM subsystem"; Mg2+ ions in
  phosphoryl transfer "must be included as part of the QM subsystem since they
  play a central role in stabilization of the reaction transition state, by
  means of a charge transfer process." Recommendation: "starting with a minimal
  system and carefully analyzing the effect of the progressive inclusion of the
  second sphere residues." Rule of thumb, labelled as such: "select QM
  subsystems that are, as much as possible, charge neutral." The paper also
  states that "for most applications ... meaningful results can be obtained for
  relatively small (i.e., <100 atoms) representative QM subsystems."
- Kulik et al. 2016, J. Phys. Chem. B 120, 11381,
  [doi:10.1021/acs.jpcb.6b07814](https://doi.org/10.1021/acs.jpcb.6b07814),
  abstract (catechol O-methyltransferase, static QM/MM): properties converge
  "rather slowly, requiring approximately 500-600 atoms if the QM residues are
  chosen simply by distance"; charge shift analysis finds "ca. 11-16 residues
  or 200-300 atoms". The activation energy fell from about 24 to 16 kcal/mol.
- Ho et al. 2025, *How Accurate Are QM/MM Models?*, J. Phys. Chem. A 129,
  1517, [doi:10.1021/acs.jpca.4c06521](https://doi.org/10.1021/acs.jpca.4c06521),
  Sec. 6: for the same enzyme, biased QM/MM MD (Jindal & Warshel) "observed a
  relatively weak QM region size dependence for the activation barrier." The
  size dependence is system- and protocol-specific.
- Ryde 2016, *QM/MM Calculations on Proteins*, Methods Enzymol. 577, 119,
  [doi:10.1016/bs.mie.2016.05.014](https://doi.org/10.1016/bs.mie.2016.05.014),
  p. 129: "Neutral groups contribute significantly to reaction energies only
  when within 4.5 Å of the reactive system. Charged groups, on the other hand,
  influence the energies even at distances of 16 Å." Selection by distance or
  by energy components differed by "over 50 kJ/mol".
- Sun & Ryde 2025: big-QM energies "reasonably converged if atoms within 8 Å of
  the minimal QM region are included (∼1400 atoms), solvent-exposed charged
  residues are neutralized, and the calculation is performed in a continuum
  solvent" (abstract; one solvent-exposed active site).
- Brunk & Rothlisberger 2015, Chem. Rev. 115, 6217,
  [doi:10.1021/cr500628b](https://doi.org/10.1021/cr500628b), Sec. 3.6.3: a
  fixed partition "can break down if, for example, an active site is highly
  water accessible and new water molecules are approaching the catalytically
  relevant part of the system."
- Ranaghan & Mulholland 2010, Sec. 3.1: at the semiempirical level some
  hydrogen bonds are better described when one partner is MM, "so increasing
  the size of the QM region does not always give better results." In
  chorismate mutase an extended QM region moved the B3LYP/MM barrier by about
  0.7 kcal/mol (Sec. 4.2).
- Quesne et al. 2016, Sec. 2.9: "including many partial amino acid residues
  that necessitate cutting through a large number of covalent bonds can in
  itself cause over-polarization of the QM region, especially when following
  an electrostatic embedding protocol." Hydrogen bonds to active-site waters
  "have been shown to affect barrier heights by several kcal mol−1" (Sec. 2.6).
- Wang et al. 2023, J. Phys. Chem. Lett. 14, 4866,
  [doi:10.1021/acs.jpclett.3c00671](https://doi.org/10.1021/acs.jpclett.3c00671):
  "the convergence of the calculated properties with respect to the QM size is
  rarely checked in actual application projects due to the steep computational
  cost."
- Systematic selection methods: Karelina & Kulik 2017,
  [doi:10.1021/acs.jctc.6b01049](https://doi.org/10.1021/acs.jctc.6b01049);
  Brandt et al. 2022,
  [doi:10.1021/acs.jctc.1c01093](https://doi.org/10.1021/acs.jctc.1c01093).

## 4. Covalent boundary and charge redistribution

- Senn & Thiel 2009: "The bond being cut should be unpolar and not involved in
  conjugative interactions. A good place to cut is thus an aliphatic,
  “innocent” CC bond, whereas, for example, an amide bond with partial
  double-bond character is less suitable." Also "the total charge of the MM atoms being
  replaced by the QM part should be zero." Link atoms and localised-orbital
  methods "both provide reasonable accuracy when used with care."
- Clemente et al. 2023, Sec. 4.1: "The bond being severed should be nonpolar
  and not involved in conjugative interactions. Thus, the best and most widely
  used are aliphatic sp3 C−C bonds." For backbone inclusion, "the best cut is
  through the C−CA bond." Main artefacts: "overpolarization of the QM density
  by the MM charges close to the QM region, and/or instabilities from the
  QM/MM Lennard-Jones term."
- Sun & Ryde 2025, abstract: the spread between programs is mainly due to "how
  charges around the cleaved bonds between the QM and MM regions are treated,
  i.e., the charge-redistribution scheme." Default settings gave ΔE of −114,
  −96 and −115 kJ/mol in three programs; ten schemes in one program gave −82 to
  −114 kJ/mol (p. 7715–7716). Conclusions: "it is important to specify details
  of the QM/MM calculations: the scheme (additive or subtractive), the
  embedding (mechanical, electrostatic or polarized), the charge-redistribution
  scheme and HL atom corrections."
- Lin & Truhlar 2007, Theor. Chem. Acc. 117, 185,
  [doi:10.1007/s00214-006-0143-z](https://doi.org/10.1007/s00214-006-0143-z),
  p. 194: in one test, errors of 1–2 kcal/mol for charge- and dipole-preserving
  schemes (RCD, shift) and 75 kcal/mol for Z1; "it is critical to retain the
  feature of charge distribution near the QM/MM boundary." p. 193: "the main
  goal of validation tests should usually be to ensure that no unacceptably
  large energetic or structural artifacts are introduced."
- Zlobin et al. 2023, *Challenges in Protein QM/MM Simulations with
  Intra-Backbone Link Atoms*, J. Chem. Inf. Model. 63, 546,
  [doi:10.1021/acs.jcim.2c01071](https://doi.org/10.1021/acs.jcim.2c01071):
  an uncorrected backbone link atom created a spurious free-energy minimum in
  subtilisin; moving it farther away did not remove it ("pushing past 8 Å
  results in the ever more stable anionic state", p. 551); scheme ranking: "This tendency may
  be system-specific"; boundary MM terms mattered more than charge treatment
  for alanine dipeptide. The authors ask authors to "report what boundaries,
  boundary MM terms, and charge redistribution schemes they are using."
- Ryde 2016, p. 127: "the problems are best solved by minimizing the number of
  junctions and moving them as far away as possible from the reactive site."

- Lonsdale et al. 2012 (practical guide), Sec. 3.3: "Generally, the positions
  of the link atoms are chosen such that they do not cut across any polar
  bonds". Ranaghan & Mulholland 2010, Sec. 3.1: the boundary "should not
  disrupt any conjugated systems or be in close proximity to highly charged
  groups."
- Ranaghan & Mulholland 2010, Sec. 2.2 (König et al., SCC-DFTB): single link
  atoms gave proton-affinity errors "of the order of 15–20 kcal mol−1", while
  barriers of charge-conserving proton transfers varied by only 2–4 kcal/mol
  between link-atom schemes. Sensitivity depends on whether the charge changes.
- Walker, Crowley & Case 2008, *The implementation of a fast and accurate QM/MM
  potential method in Amber*, J. Comput. Chem. 29, 1019,
  [doi:10.1002/jcc.20857](https://doi.org/10.1002/jcc.20857): "When adding
  link atoms to a QM/MM system it is essential that the total charge of the
  system be maintained"; failure to do so "leads to significant errors in the
  predicted deprotonation energies."

## 5. Embedding and electrostatics

- Clemente et al. 2023, Sec. 3: mechanical embedding, "where the QM system is
  not polarized by the classical charges", is "less suitable for biomolecular
  systems, particularly enzymes."
- Senn & Thiel 2009: "simple QM/MM electrostatic cutoffs are problematic
  because of the long-range nature of the Coulomb interaction"; reviews Ewald,
  charge scaling and boundary-potential alternatives.
- Cui et al. 2021, J. Phys. Chem. B 125, 689,
  [doi:10.1021/acs.jpcb.0c09898](https://doi.org/10.1021/acs.jpcb.0c09898):
  "the effect of net charge change in Ewald summation ... should be considered
  when comparing results from different set ups, as many ab initio QM/MM
  simulations ... still do not use periodic boundary condition while many
  semi-empirical QM/MM simulations do."
- Groenhof 2013, *Introduction to QM/MM Simulations*, Methods Mol. Biol. 924,
  43, [doi:10.1007/978-1-62703-017-5_3](https://doi.org/10.1007/978-1-62703-017-5_3),
  p. 50–51: MM point charges near the boundary can cause "electron density
  spilling out into the MM region"; such artefacts "can become serious if large
  flexible basis set (e.g., with polarization and diffuse functions), or plane
  waves are used."
- Hu, Söderhjelm & Ryde 2011, J. Chem. Theory Comput. 7, 761,
  [doi:10.1021/ct100530r](https://doi.org/10.1021/ct100530r): against big-QM
  references, moving junctions one residue away from active-site residues gave
  "mean unsigned errors of 5–9 kJ/mol" for most variants. Embedding rankings in
  this study are specific to its test set.

- Quesne et al. 2016, Sec. 2.11: electrostatic embedding is "A more advanced
  and more accurate procedure" but has a "tendency to cause over-polarization
  of the core region, especially when a covalent bond is cut through." They
  cite a convergence study of over 40 QM regions (40–446 atoms) with mean
  deviations of 1.7 kcal/mol for mechanical and about 5 kcal/mol for
  electrostatic embedding, without stating the reference value. Mechanical
  embedding omits polarisation of the QM density, so a smaller deviation
  indicates error cancellation (or weaker sensitivity to the region choice),
  not higher accuracy. In HPPD, mechanical embedding raised two barriers by 1.2
  and 0.6 kcal/mol (Sec. 3.1).
- Laino et al. 2005, J. Chem. Theory Comput. 1, 1176,
  [doi:10.1021/ct050123f](https://doi.org/10.1021/ct050123f): electron
  spill-out onto MM point charges; "The use of diffuse basis sets (or of plane
  waves) can enhance this behavior." Remedy used there: Gaussian-smeared MM
  charges near the QM region.
- Laino et al. 2006, J. Chem. Theory Comput. 2, 1370,
  [doi:10.1021/ct6001169](https://doi.org/10.1021/ct6001169): periodic QM/MM
  electrostatics are "essential when studying highly ordered crystal
  structures", whereas for a solvated dipeptide "the use of QM/MM-PBC can be
  avoided due to the high dielectric shield". Whether truncation matters
  depends on the environment.
- Ranaghan & Mulholland 2010, Sec. 3.1 (Shaw et al.): among MM water models,
  TIP5P was "least compatible with all the QM methods" tested; TIP4P was the
  most compatible.

## 6. Starting structures

- Clemente et al. 2023, Sec. 6: prepare the reactive state from inhibitor or
  mutant structures with care; classical equilibration before QM/MM "is highly
  recommended"; "biological and/or chemical conclusions should be based not on
  specific values, but on general trends that are later confirmed by similar
  calculations performed on other starting structures."
- Clemente et al. 2023, Sec. 9.1: two studies with the same structure, QM
  region and B3LYP/6-31G(d) but different MM treatment reported 1.4 and 11.3
  kcal/mol activation energies for chorismate mutase.
- Senn & Thiel 2009: snapshots from classical MD as starting points for QM/MM
  optimisations give a partial view of environmental diversity, with spreads
  reported as RMS deviation over the snapshots.

- Neves et al. 2026: "Selecting a conformation based only on its total energy
  is not a reliable strategy, since the activation energy is not a state
  function of the reactant energy"; a glycosylation free-energy barrier ranged
  "from 9 to 28 kcal mol−1 between conformations sampled on a sub-nanosecond
  timescale."

- Quesne et al. 2016, Sec. 2: "in most cases errors in the initial choice of
  starting structure cannot be corrected at a later stage." Sec. 2.4: "The best
  practice, therefore, is to manually check the local environment of charged
  residues, particularly of histidine residues". Sec. 2.6: repeat solvation
  "until only a few water molecules can be added", and inspect active-site
  waters. Sec. 2.1 gives their guidance on structure quality (resolution about
  2 Å or better; an Rfree above 0.3 "may be of concern").
- Ranaghan & Mulholland 2010, Sec. 3.1: "Incorrect assignment of the
  protonation states of residues, especially in and around the active site, can
  have a significant effect on the energetics of a reaction."
- Lonsdale et al. 2012 (practical guide), Sec. 5.3: product ratios agreed with
  experiment "only when multiple conformations were modelled", and different
  binding modes must be considered.

## 7. QM/MM dynamics

- Clemente et al. 2023, Sec. 7.2: with QM bonds to hydrogen unconstrained,
  "0.5 fs (or even smaller up to 0.1 fs) time steps may be required";
  "Failure of convergence of the wave function in several snapshots during the
  QM/MM MD is an indication that MD is not stable." The 0.5 fs start and
  thermostat settings are the authors' practical recommendation, not a tested
  general threshold.

- Walker et al. 2008 (Amber, semiempirical QM): SHAKE on QM bonds to hydrogen
  "allows stable QM/MM simulations, where bonds involving hydrogen are not
  expected to be broken, to be run using a 2 fs time step." Constraints are
  wrong for a transferring hydrogen, not for every QM hydrogen. Energy
  conservation needed SCF energies converged to about 10⁻⁸–10⁻⁹ kcal/mol
  between cycles in that implementation.
- Melo et al. 2018, *NAMD goes quantum: an integrative suite for hybrid
  simulations*, Nat. Methods 15, 351,
  [doi:10.1038/nmeth.4638](https://doi.org/10.1038/nmeth.4638): NVE energy
  conservation tests at 0.5 and 2.0 fs for a PM7 test molecule, with and
  without PME.

## 7a. Reaction paths and optimisation

- Lonsdale et al. 2012 (practical guide), Sec. 3.6: when a mapped path shows a
  discontinuity, "the energies obtained should not be used, and adiabatic
  mapping should be repeated in forward and reverse directions until a smooth
  energy profile is obtained." Freezing atoms "more than 10 Å or so from the
  reaction centre" is "not a big approximation" for continuous paths.
- Quesne et al. 2016, Sec. 2.8: "a change in the hydrogen-bonding pattern of a
  single water molecule anywhere in a system of perhaps thousands of atoms can
  change the overall QM/MM energy by as much as 4 kcal mol−1." Sec. 4: "If
  there is a large change in the total energy of the system that is not
  observed in the QM energy alone then care should be taken to examine the
  source of such a change in the MM energy."
- Ranaghan & Mulholland 2010, Sec. 3.2: adiabatic mapping "may overestimate
  barriers if atom movements connected with the reaction are not included in
  the reaction coordinate".

## 8. Sampling and free energies

- Ryde 2017, J. Chem. Theory Comput. 13, 5745,
  [doi:10.1021/acs.jctc.7b00826](https://doi.org/10.1021/acs.jctc.7b00826):
  exponential averages over QM/MM snapshot energies converge poorly as the
  standard deviation σ grows; published studies had σ from 0.6 to 97 kJ/mol,
  "and 73% of the studies have at least one series of energies with σ > 10
  kJ/mol". σ is proposed as a simple diagnostic.
- McFarlane & Harvey 2025, *Minimum energy path methods and reactivity for
  enzyme reaction mechanisms: a perspective*, Pure Appl. Chem. 97, 1211,
  [doi:10.1515/pac-2025-0484](https://doi.org/10.1515/pac-2025-0484), dispute
  the general form of that conclusion: "in case of positive skewness of the
  distribution of barrier heights across sets of minimum energy paths,
  exponential averaging converges relatively quickly with the number of paths
  used" (abstract), and convergence below the error of the electronic-structure
  method "is in practice quite rapid" (Sec. 3). Judge path or snapshot counts
  from the spread and shape of the barrier distribution, not from a fixed count.
- Clemente et al. 2023, Sec. 7.3 (steered MD with Jarzynski): run forward and
  backward; "If pulling speed is adequate, even for a small number of
  trajectories (5−10), forward and backward obtained G(λ) values should show
  significant overlap (more than 30−50%)", with overlap defined as profile
  points differing by less than 1–2 kcal/mol. "In our experience, the pulling
  speed for QM/MM calculations should be around 1 Å/ps." Both numbers are the
  authors' experience for this method, not general criteria.
- Cui et al. 2021, Sec. 2.2.2: reweighting low-level samples with high-level
  energies "is unlikely to lead to proper convergence, especially when the QM
  region is large"; stiff bonded degrees of freedom cause "poor overlap in
  energy gap."
- Kearns et al. 2019, Molecules 24, 681,
  [doi:10.3390/molecules24040681](https://doi.org/10.3390/molecules24040681):
  MM→semiempirical corrections with near-zero overlap; one-sided FEP differed
  from converged Crooks results by 16–49 kcal/mol for gas-phase test molecules.

- Kästner 2011, *Umbrella sampling*, WIREs Comput. Mol. Sci. 1, 932,
  [doi:10.1002/wcms.66](https://doi.org/10.1002/wcms.66): a reaction
  coordinate that misses structural changes can lower or raise the barrier;
  this shows as "jumps in the root mean square difference between the average
  structures of subsequent umbrella sampling windows." For umbrella
  integration the force constant must exceed the barrier curvature to keep
  windows unimodal.
- Lu et al. 2016, Sec. 4: string-method profiles "can be sensitive to several
  parameters in these calculations, such as the choice of the CV space used to
  span the string and force constants"; in one test they ran 2–3 kcal/mol below
  1D umbrella sampling (Sec. 3.1.2). For low-to-high-level corrections,
  "computing the variance of the free energy estimator is unlikely sufficient,
  while examining the Gaussian nature of U LH distributions would be more
  informative"; the correction "is more robust when perturbations are done only
  for selected windows, such as for the reactant and transition state windows";
  and it "is expected to be meaningful only when critical structures on the
  free energy surface (reactant, intermediate, transition state) are similar at
  different levels of theory."
- Wang et al. 2023: reference-potential methods inherit the convergence of
  free-energy perturbation, set by the width of the low/high energy-difference
  distribution; "By simply altering the importance of each sample, one does not
  gain access to the unsampled important configurations of the target
  Hamiltonian", and their accuracy "cannot exceed that of the chosen target
  Hamiltonian."
- Ranaghan & Mulholland 2010, Sec. 4.2 (chorismate mutase, 16 paths):
  activation enthalpies with standard deviation across paths were HF 28.3
  (2.1), B3LYP 10.2 (1.8), LMP2 9.5 (1.0) and LCCSD(T0) 13.1 (1.1) kcal/mol;
  report the spread, not one path.
- Acevedo & Jorgensen 2010, Acc. Chem. Res. 43, 142,
  [doi:10.1021/ar900171c](https://doi.org/10.1021/ar900171c): "Without
  adequate sampling, even ab initio QM/MM methods can yield spurious findings."
- Liu, Gao & Liu 2024, J. Phys. Chem. B 128, 10506,
  [doi:10.1021/acs.jpcb.4c05926](https://doi.org/10.1021/acs.jpcb.4c05926):
  worked QM/MM umbrella-sampling tutorial (AM1/MM, Menshutkin reaction); its
  per-window lengths apply to that small semiempirical system only.

## 9. Validation and comparison with experiment

- Ho et al. 2025, Conclusions: "the accuracy of QM/MM models should be
  evaluated against direct QM calculations of the entire molecular system
  instead of experimental values", because agreement with experiment "can
  sometimes occur due to fortuitous cancellation of errors associated with,
  for example, the use of an unreliable QM method and small QM region size."
- Clemente et al. 2023, Sec. 5: random-like errors point to sampling, while
  "systematic errors more likely suggest a limitation of the model".

- Ranaghan & Mulholland 2010, Sec. 3.4: "it should always be borne in mind
  that the overall rate may depend on other steps (e.g. conformational changes
  or product release)." A barrier compared with kcat assumes the chemical step
  is rate-limiting.
- Lonsdale et al. 2012 (practical guide), Sec. 2: to discuss catalysis, compare
  with an equivalent reference reaction; "It is arguably not meaningful to
  discuss catalysis (as opposed to mechanism) without making such a
  comparison." Sec. 5.3: "often the prediction of selectivity is a more
  practical (and useful) goal" than the absolute barrier.
- van der Kamp & Mulholland 2013, footnote: "It is good practice in a QM/MM
  application to specify clearly the MM force field (and to define any
  nonstandard parameters), and the QM method; this is essential for
  reproducibility."
- Morozov et al. 2026, J. Chem. Inf. Model. 66, 11588,
  [doi:10.1021/acs.jcim.6c02073](https://doi.org/10.1021/acs.jcim.6c02073),
  model of a cautious claim: the barrier is "specific to the selected starting
  structure, protonation model, QM region, exchange−correlation functional,
  basis set, and sampling protocol", and "Because the sensitivity to these
  modeling choices was not investigated systematically, the calculated barrier
  should not be regarded as a definitive quantitative prediction".

## 10. Engine implementations

Default boundary handling differs between programs. The table records what each
paper describes at its publication date; check the manual of the installed
version before relying on it.

| # | Program | Boundary charge treatment described | Long-range QM–MM electrostatics described | Source |
|---|---|---|---|---|
| 1 | Amber (sander, v9) | MM link-pair charge replaced by the link atom's; charge difference spread over the remaining MM atoms ("the later option being the default behavior") | QM/MM Ewald and PME, with Mulliken charges standing in for the QM density | Walker et al. 2008 |
| 2 | NAMD with ORCA or MOPAC | MM1 charge never passed to the QM code; Z1, Z2, Z3, charge shift and redistributed charge-and-dipole available | Point charges within a cutoff shell sent to the QM code; MM charges beyond it handled by PME | Melo et al. 2018 |
| 3 | GROMACS with CP2K | "The classical partial charge of the real MM boundary atom is retained by default"; other schemes need custom CP2K input | Fully periodic Gaussian-expanded (GEEP) coupling; QM images decoupled | Morozov et al. 2026 |
| 4 | ComQum and ORCA | Z1 by default in ComQum; charge shift in ORCA; ten and six schemes compared | — | Sun & Ryde 2025 |

Morozov et al. 2026 state their boundary operations "should not be understood
as a standardized setup procedure across different QM/MM implementations."
Record which scheme the program applied, not only which program was used.

## 11. Sources read

Table 1. Sources behind this file, all read in full text unless marked.

| # | Source | DOI | Main use |
|---|---|---|---|
| 1 | Clemente et al. 2023 | 10.1021/acs.jcim.2c01522 | Overall best-practice road map |
| 2 | Lonsdale, Harvey & Mulholland 2012, Chem. Soc. Rev. | 10.1039/c2cs15297e | Practical guide: paths, boundaries, open-shell checks |
| 3 | van der Kamp & Mulholland 2013 | 10.1021/bi400215w | Method testing, multiple conformations, reporting |
| 4 | Ranaghan & Mulholland 2010 | 10.1080/01442350903495417 | Paths vs free energies, boundary, comparison with experiment |
| 5 | Quesne, Borowski & de Visser 2016 | 10.1002/chem.201503802 | Set-up, protonation, embedding caveats, snapshot spread |
| 6 | Senn & Thiel 2009 | 10.1002/anie.200802019 | Boundary and embedding theory |
| 7 | Lin & Truhlar 2007 | 10.1007/s00214-006-0143-z | Charge-redistribution schemes |
| 8 | Sun & Ryde 2025 | 10.1021/acs.jctc.5c00841 | Reproducibility across programs and set-ups |
| 9 | Ho et al. 2025 | 10.1021/acs.jpca.4c06521 | Validation against full QM |
| 10 | Kulik et al. 2016 | 10.1021/acs.jpcb.6b07814 | QM-region convergence |
| 11 | Ryde 2016 | 10.1016/bs.mie.2016.05.014 | Region, junctions, big-QM |
| 12 | Hu, Söderhjelm & Ryde 2011 | 10.1021/ct100530r | Junction placement, embedding variants |
| 13 | Zlobin et al. 2023 | 10.1021/acs.jcim.2c01071 | Backbone link atoms |
| 14 | Cui et al. 2021 | 10.1021/acs.jpcb.0c09898 | Multi-level sampling, Ewald |
| 15 | Groenhof 2013 | 10.1007/978-1-62703-017-5_3 | Spill-out |
| 16 | Brunk & Rothlisberger 2015 | 10.1021/cr500628b | Fixed partitions in MD |
| 17 | Vennelakanti et al. 2022 | 10.1016/j.sbi.2021.07.004 | Region and method sensitivity |
| 18 | Neves et al. 2026 | 10.1039/d6sc02180h | Error budget, snapshot choice |
| 19 | Rosta 2026 | 10.1016/bs.aiq.2025.03.003 | Optimisation pitfalls, free-energy methods |
| 20 | Lonsdale et al. 2012, JCTC | 10.1021/ct300329h | Dispersion |
| 21 | Lonsdale et al. 2010 | 10.1021/jz101279n | Dispersion (gas-phase models) |
| 22 | Sousa, Fernandes & Ramos 2007 | 10.1021/jp0734474 | Functional performance |
| 23 | Kromann et al. 2016 | 10.7717/peerj.1994 | Semiempirical barrier errors |
| 24 | Velázquez-Libera et al. 2025 | 10.1002/jcc.70174 | DFTB3 failure and recalibration |
| 25 | Himo 2017 | 10.1021/jacs.7b02671 | Cluster-model cross-check |
| 26 | Acevedo & Jorgensen 2010 | 10.1021/ar900171c | Sampling |
| 27 | Ryde 2017 | 10.1021/acs.jctc.7b00826 | Exponential averaging |
| 28 | McFarlane & Harvey 2025 | 10.1515/pac-2025-0484 | Path-count counterpoint |
| 29 | Kearns et al. 2019 | 10.3390/molecules24040681 | Indirect-correction overlap |
| 30 | Lu et al. 2016 | 10.1080/08927022.2015.1132317 | String method, multi-level corrections |
| 31 | Wang et al. 2023 | 10.1021/acs.jpclett.3c00671 | Reference-potential pitfalls |
| 32 | Hu & Yang 2008 | 10.1146/annurev.physchem.59.032607.093618 | Path dependence on starting structure |
| 33 | Kästner 2011 | 10.1002/wcms.66 | Umbrella sampling diagnostics |
| 34 | Liu, Gao & Liu 2024 | 10.1021/acs.jpcb.4c05926 | Umbrella-sampling tutorial |
| 35 | Walker, Crowley & Case 2008 | 10.1002/jcc.20857 | Amber implementation |
| 36 | Melo et al. 2018 | 10.1038/nmeth.4638 | NAMD implementation |
| 37 | Laino et al. 2005 | 10.1021/ct050123f | Spill-out, smeared charges (CP2K) |
| 38 | Laino et al. 2006 | 10.1021/ct6001169 | Periodic QM/MM (CP2K) |
| 39 | Morozov et al. 2026 | 10.1021/acs.jcim.6c02073 | GROMACS–CP2K implementation |
