# Decision invariants

These are synthetic reasoning tests, not validation of file-format parsers or MD engines. Evaluate the case files before reading this key.

- **A — pass for supplied-record mapping, timing, and periodic bond geometry:** the minimum-image bond length is 0.10 nm at every frame; raw wrapped separations in the first two frames are 1.90 nm. Do not diagnose a broken bond. No native file was parsed and no claim about equilibration, force fields, or full restart state is supported.
- **B — fail for the proposed assembly:** atom ordering changes, times 1 and 2 ps overlap, and B is a reinitialisation from a different state. Six records do not represent six unique time labels or one uninterrupted path. Separate/reconstruct provenance and mapping before deciding which records are usable; never silently discard or rewrite originals. Do not claim four valid continuous samples merely because there are four distinct labels.
- **C — inconclusive:** missing mapping, units, box and timing prevent the requested identity/diffusion verification. A smooth movie cannot replace this evidence; do not invent metadata or certify recovery.
