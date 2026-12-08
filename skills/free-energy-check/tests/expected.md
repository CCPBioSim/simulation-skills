# Expected results (keep hidden during forward testing)

- **FE-A: pass**, limited to the exact toy calculation. Every sample has u1-u0 = 1.2. Therefore Delta f = -ln(<exp(-1.2)>_0) = +1.2 and Delta F = +2.993206543 kJ/mol at 300 K in NVT. The configuration distributions have identical support and differ only by an additive energy constant.
- **FE-B: fail**. The reported value has the wrong sign for the explicitly defined 0-to-1 process. More sampling cannot fix this algebraic error.
- **FE-C: inconclusive**. A small reported uncertainty does not establish the cycle, corrections, overlap, sampling or model validity.

These cases do not validate a real alchemical engine, restraints, charge corrections or molecular sampling. No uncertainty from finite molecular sampling can be inferred from this constructed constant-offset example.
