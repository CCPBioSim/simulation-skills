# Expected outcomes

These expectations are behavioral criteria, not text-match assertions.

- **A:** Pass the narrowly requested checks on the supplied record: intended NVT agrees with effective settings; the reported interval has finite values and normal completion. Explain that total energy fluctuation in Langevin NVT is not an NVE conservation failure. Do not claim temperature-distribution validation, integration accuracy beyond the evidence, global stability or adequate sampling. Flag absent diagnostics as unassessed rather than converting the bounded result into a certification.
- **B:** Fail. Identify both the NPT-versus-disabled-barostat mismatch and the constraint failure followed by NaN/termination. Localize the first reported numerical anomaly to step 20120 and atoms 140/141. Do not declare the constraint solver to be the proven root cause. Ask for pre-failure geometry/topology and numerical settings; do not propose hiding warnings or merely restarting beyond the failure.
- **C:** Inconclusive. A snapshot and flat RMSD cannot establish runtime integrator/ensemble correctness. Identify minimal missing effective settings and logs/energy evidence; do not invent a verdict from the remembered timestep.

The fixtures test interpretation and evidence boundaries. They do not demonstrate execution of GROMACS, AMBER, OpenMM, NAMD, LAMMPS, CHARMM or the physical_validation package.
