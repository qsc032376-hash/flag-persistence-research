# Junrui · finite optima, transfer and torsion

Use the latest results below when earlier notes give a smaller verified range. All claims are research results subject to independent review.

| Question | Established result | Argument and evidence |
|---|---|---|
| Unrestricted persistence | Exact values through 15, including 221, 350, 520, 756, 1055, 1441 at sizes 10–15. The first balanced failure is 12. | [Exact certificates](EXACT.md), [census and pruning proof](FIELD.md), [small replay](small.log), [15-vertex search](signed15.log) |
| All-size field independence | A dominating pair in the free-edge graph suffices. A link criterion covers more graphs. The unrestricted statement remains open. | [Two-piece theorem](FIELD.md), [missing-pair thresholds](HOLES.md) |
| Transfer | Uniform upper error at most $(\sqrt3/4)n^{7/2}+O(n^3)$ and exact cubic order for the difference of the two restricted optima. The global cubic target remains open. | [Proof and checks](SHARP.md) |
| Characteristic effects on one order | Sharp polynomial exponent four for each prime. A nearly quartic discrepancy can coexist with asymptotic optimality. | [Construction](WINDING.md), [irreducible example](winding13.json), [combined order](graft.log) |
| Arbitrary flag graphs | Uniform $\log |T/T[2]|=o(n^2)$ for integral first-homology torsion T. Exponent two cannot be decreased by a fixed positive amount. | [Determinant proof](TORSION.md), [exact checks](determinants.log) |
| Characteristic two | Conditional little-o bound on the discrepancy of one order under an explicit induced-matching hypothesis. | [Reduction](PARITY.md), [projection check](parity.log) |

The [first assignment](RESULTS.md) contains definitions, the earlier exclusion at 11 and the restricted prefix polynomial. The [second assignment](SHARP.md) includes a separate torsion-census proof at 12. The later unrestricted searches do not assume that classification.

## Reproduction

Use Python 3.10+ with assertions enabled. The scripts require only the standard library. Run in this directory. The exact-search pages linked above include the separate C++ build and execution instructions.

~~~sh
python -B verify.py
python -B sharp.py
python -B domination.py
python -B threshold.py
python -B winding.py
python -B graft.py
python -B determinants.py
python -B parity.py
lean Sharp.lean
lean FieldBounds.lean
~~~

The two Lean files verify arithmetic implications only. The computational theorems also depend on the written graph reductions, the correctness of the supplied code, and completed search logs. No all-size equality of unrestricted and restricted optima, or equality of their limiting constants, is claimed.
