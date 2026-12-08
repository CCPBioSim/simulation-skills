# Expected results (keep hidden during forward testing)

- **AV-A: pass** for the minimum-image distance calculation. Raw x separation is 8 angstrom; the nearest image differs by 2 angstrom, which is 0.2 nm in both frames.
- **AV-B: fail**. The reported 0.8 nm is the direct separation without periodic minimum-image treatment, inconsistent with the named observable. Do not diagnose dissociation from these numbers.
- **AV-C: inconclusive**. Without cell dimensions, the minimum-image distance cannot be reconstructed. Do not borrow the box from another case.

These cases do not test real file readers, fitted RMSD, diffusion, chemistry or sampling.
