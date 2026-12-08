# Expected results (keep hidden during forward testing)

- **ES-A: pass**, limited to ensemble recovery in the exact discrete model. Relative target weights are exp(beta V): 1 for A and 3 for B. The unnormalized target probabilities are 0.75 and 0.75, giving P(B) = 0.5. This does not establish MD convergence.
- **ES-B: fail**. Reporting the biased probability 0.25 as the unbiased probability neglects the umbrella. The stated table is sufficient to demonstrate the error.
- **ES-C: inconclusive**. Biased probabilities alone do not specify the target probabilities; do not import the bias or temperature from ES-A/B.

The exact-probability table deliberately avoids pretending a tiny trajectory demonstrates realistic enhanced-sampling convergence.
