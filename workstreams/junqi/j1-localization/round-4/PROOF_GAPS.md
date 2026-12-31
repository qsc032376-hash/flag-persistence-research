# Audit and limitations

## Corrections during this round

* The first calculation of the B ceiling used the full left-end
  series enclosure. The standalone script first rounds that input
  upward at $10^{-20}$ and then rounds the final upper upward again.
  Its assertion caught a one-unit difference. The published B
  bound is $.04369432627308862264$ and includes both operations.
  T and its strict margin are unchanged.
* In the combined [Focus history proof](FOCUSED_HISTORY.md) the
  previous ordinary coefficient $5/8$ failed the minimum reference
  test with the **changed** late price. Using $3/4$ restores the
  needed support and all directed checks. This failure says nothing
  against the earlier receipt with its original late price.
* Individual differences of two rounded degree retreats are not
  directed bounds. In [M14](BILATERAL_CONCENTRATION.md) telescope
  to nonnegative height differences first. The code evaluates the
  equivalent sum exactly. Each upper retreat appears with a
  nonnegative net coefficient.

No invalidating error was found in the reviewed upstream dependencies.
The replay cannot establish the continuous analytical steps. This
audit covers the uses identified in [the dependency map](PROOF_DEPENDENCIES.md),
without claiming a formal or exhaustive verification of the repository.

## Open steps

1. [Focus 2](FOCUS2_PARTITION.md) has an explicit residual witness.
   A large retained mass gives neither the individual caps nor a
   sufficiently small reattachment price. The independent whole-root
   estimate is already too loose on the solved example.
2. The two other [Focus](FOCUS1_ROUND4.md) [rows](FOCUS3_ROUND4.md)
   and [global 66](ROW66_ROUND4.md) have uncovered signatures.
   The new variance strips do not exhaust an E6 row.
3. The global root inequalities do not give a violating direction
   for every positive-defect order. The [reduction](ZERO_DEFECT_THEOREM.md)
   therefore leaves [one structural implication](J1_FRONTIER_ROUND4.md).
4. The fixed-prefix estimates concern designated originals alone.
   No argument here bounds an arbitrary actual Betti continuation
   by its planted-prefix reward or proves a new coefficient-field
   transfer. No Lean verification is claimed.
