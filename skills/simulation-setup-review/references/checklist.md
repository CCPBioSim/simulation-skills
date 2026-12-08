# Setup checklist

Adapted from Braun et al., *Living J. Comput. Mol. Sci.* 1(1), 5957 (2019),
doi:10.33011/livecoms.1.1.5957, CC BY 4.0. Items are paraphrased and annotated
by this collection. Group headings were reconstructed from a garbled PDF text
layer; verify them against the paper. Section numbers refer to that paper.

Tags: **[files]** judge from input files, **[ask]** needs user judgement,
**[test]** needs a run or external comparison.

## 1. Take stock of your plans
- [ ] **Count the cost** [ask]. Timescales of what you want to observe versus
  system size, resources and expense. Would the question be better answered a
  different way (for example experiment)?
- [ ] **Pick the desired ensemble** [ask/files]: NVT, NPT, NVE, or mu-VT. For
  mixtures, the paper notes the semi-grand (osmotic) ensemble may be of
  interest.
- [ ] **Determine reference states** you are trying to emulate or discover
  [ask].
- [ ] **Temperature, pressure and other conditions** of interest [ask/files].
- [ ] **Force field** that properly describes your system [ask].
- [ ] **Literature and comparison data**: what is already known and what data
  you wish to compare to [ask].

## 2. Prepare to implement your plan and make critical decisions about the system
- [ ] **Simulation package** suitable for the ensemble with the target force
  field [ask/files].
- [ ] **Bulk or finite system**: choose cutoff types and periodicity
  accordingly (full periodicity for bulk, partial for interfaces; Section 4.2)
  [files].
- [ ] **Prepare the system** so it contains the intended chemical components
  with the intended structures, and force-field parameters are assigned as
  intended [files/test]. Good practice: confirm the force field was
  implemented correctly by reproducing energies, forces or other observables
  from prior publications [test].

## 3. Determine handling of cutoffs
- [ ] **Electrostatics** are long-ranged: either the cutoff exceeds the system
  size (finite systems), or the system is periodic with full long-range
  electrostatics treatment (Section 3.4) [files].
- [ ] **Nonpolar interactions** can often be treated with cutoffs of about
  1 to 1.5 nm provided the system is at least twice that size; long-range
  dispersion corrections may be needed (Section 4.1) [files].

## 4. Choose appropriate settings for the desired ensemble
- [ ] **Thermostat** gives the correct *distribution* of temperatures, not
  only the correct average; for small systems or weakly interacting
  components choose one that works well in the small-system limit [files].
- [ ] **Barostat** gives the correct distribution of pressures [files].
- [ ] **Known shortcomings** of the chosen integrators, thermostats and
  barostats, and whether they affect the properties you calculate [ask].

## 5. Choose an appropriate time step for stability and avoiding energy drift
- [ ] **Highest-frequency motion** in the system (typically bond vibrations
  unless bond lengths are constrained) [files].
- [ ] **First guess**: time step about one tenth of that motion's
  characteristic period [files].
- [ ] **Test** by running in the microcanonical ensemble and confirming energy
  is conserved [test].

## 6. Determine your run protocol
- [ ] **Minimisation and equilibration** plan, and a test that the protocol
  actually reaches equilibrium in the target ensemble (Section 4.3)
  [files/test]. See `equilibration-check`.
- [ ] **Production settings**: number of steps, how often and what data to
  store [files].
- [ ] **Resources**: sufficient storage, memory and compute time for the
  planned calculations [ask].

## Related guidance in the paper (not itemised in the checklist)
The paper also advises: do not use simulations only to make movies; always do
error analysis; and treat results as a computational experiment dependent on
model, composition and protocol. For uncertainty and sampling it points to
Grossfield et al., *Living J. Comput. Mol. Sci.* 1, 5067 (2019),
doi:10.33011/livecoms.1.1.5067.
