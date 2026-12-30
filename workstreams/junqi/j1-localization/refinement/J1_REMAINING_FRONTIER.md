# L10 · What remains of J1

Let $W$ be a triangle-free designated original, $V_W$ its optimized
limiting post-insertion credit and $s=D_*$ its minimum unordered
edit to a spanning biclique of the prescribed optimal split.
For a fixed positive annular floor $\rho$, J1 asks for a uniform
strict gap below $B_*$ on $s\ge\rho$. An arbitrary pivot cut
does not define $s$.

## Established restrictions and overlap

* Use [the exact scalar intersection](JOINT_MOMENT_EDIT.md),
  including $s+1.6(h-.1997)<.147588$,
  $.1997<h<.24925$, $\max(10^{-3412},s^2/4)<\sigma<.03875$,
  $V=h-4h^2-\sigma>5\cdot10^{-9}$ and the ten
  [residual tests](TILT.md). Intersect with $s\ge\rho$.
  The [outer boxes](remaining_boxes.csv) are machine-readable
  supersets with their own endpoint convention. Keep the
  [inherited extra tests](../continuation/COVER.md), including
  the true edit ranges. In particular a surviving positive-edit
  candidate must have $R_{\rm repair}>Zs^4/2500$ in
  [adjacent-pivot notation](../continuation/REPAIR.md).
* A competitor admits the retained colors and restrictions
  [H15 (1)–(2)](JOINT_MOMENT_EDIT.md) and the separate
  [add-back property](EXTENSION.md). On any cut satisfying the
  [directional caps](asymmetric_caps.md), use
  $B_*-q\ge.2116(a-\alpha_*)^2+D^2/2$ and
  $s\le|a-\alpha_*|+D$, giving at least $.148s^2$.
  The [centered moment](NONUNIFORM_CONTACT.md) tests also give
  strict separation at $s>0$, even when a few individual omissions
  are total. For $D=0$ common neighbors imply a complete biclique
  and split loss is strict unless $s=0$. Other covered cases include
  [the weighted pentagon ball](PENTAGON.md), [the mixed version](raised.md),
  [the three-clock region](THREE_CLOCK.md) and
  [the Focus subregions](FOCUS_JOINT.md).
* The clipped pivot subsumes the previous joint outer test at
  $h\ge.1997$. The quarter ratio subsumes the old $.22$ test as
  a sufficient domain, without improving every older coefficient
  on narrower domains. The variance rows of TILT dominate the
  basic floor where applicable. The new direct caps contain
  the 5% weighted case. The two mixed-support ranges are not
  nested. The old center and radius $.0018$ are contained in
  the new pentagon ball. Separate proofs can be minimized pointwise.
  Their gains are not summed.

## What the computations leave open

The fixed integer receipts certify bounds on continuous cells via
the stated inequalities. There is no region labeled excluded because
a sampled score was small. Coarse rankings of the $d$ probes say
nothing about the best possible continuous choice. Interior examples
establish that their regions contain real graphs. The active-set
regressions and the failed unchanged 5% step have no standalone
all-order conclusion. Even the sharp repair example only addresses
an edit inequality. There is no claimed new near-benchmark score
on the unresolved boxes.

The [E6 inventory](../../e6-chain/open.csv) still has **52** open
global rows and **three** open Focus rows. Those charts overlap.
No estimate here certifies an entire additional original row.
For Focus 1 the complement fails G1 and has minimized edit residual
above $2\cdot10^{-8}$. Focus 2 fails G23 and has the same residual
restriction. Focus 3 fails G23 and has residual above $10^{-5}$.
Other applicable gates still need to be intersected. None of the
other global rows is declared clear by testing a chosen realization.
Global row 66 retains the largest inherited ceiling on
$h\in[.2475,.2480]$. Its high-variance remainder is especially
useful for testing loss estimates. There is no global positive
margin yet.

## Smallest remaining proposition

**Open.** Every kernel with $s>0$ satisfying the necessary conditions
above and outside the proven sufficient tests has $V_W<B_*$.
Equivalently no admissible marked history on this remainder reaches
$B_*$. It suffices to consider an actual global maximizer if one
allows the possibility that the optimum exceeds $B_*$. Indeed the
zero-edit class has envelope $B_*$ exactly. If any positive-edit
kernel reaches or exceeds $B_*$ then some global maximizer has
positive edit. By the [indicator reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
one can restrict that **global maximizer** to a binary kernel.
This last reduction only concerns the search for a maximizer. It
would not justify replacing the support of an arbitrary input.

For the pointwise formulation, take a maximizing sequence on the
**full closed annulus** $s\ge\rho$. Compactness of the cut quotient,
continuity of $s$ and compactness of marked laws give an attaining
kernel there, by [the annular argument](../continuation/COVER.md).
It is either already strictly excluded or falls under the open
proposition. This proves the equivalence with a uniform annular
gap without taking a maximum over an open remainder.

## The key inequality and next three directions

For a retained bipartite core of mass $c$, let $Q_C$ be its own
normalized induced-order score. Write $J$ for the full score
on comparisons touching removed vertices and $L\ge0$ for
retained-only credits regained after deleting witnesses, in
whole-graph score units. Then $q=c^4Q_C+J-L$. A sufficient
sharp attachment inequality on the remainder is
$$
 J-L < (1-c^4)B_*+c^4(B_*-Q_C).
$$
This is an exact restatement on a given history. The mathematical
obstacle is a useful upper on its left hand side that retains
shared witnesses. The crude $J\le(1-c^4)/12$ alone is too
large when peeling permits a macroscopic discarded mass.
Even in the Focus band $c>.924315963$ need not leave a small
enough allowance. Core retention alone guarantees no relative
omission cap as strong as the payment theorems require.

1. Jointly count the first low-label contacts of retained originals
   and the credits those same contacts destroy. Start on Focus 2
   beyond the degree strip and near the smallest remaining residual.
   Keep actual low-label stars, as in [the low-degree integral](FOCUS_INTRINSIC.md).
2. Use the distribution of unfilled cross holes in the three-clock
   potential. At fixed mean and aspect the largest local error
   may require all current holes in the same few rows. Require
   consistency of these rows across fills, with no change of the
   opposite endpoint union on an idle clock. Try row 66 first.
3. Project degree residuals simultaneously onto the prescribed
   sides and several initial segments of one deletion order.
   Orthogonal increments could improve (2) without spending the
   same variance repeatedly. Test on the surviving parts of
   Focus 1 and 3 where the projected pivot and contact cuts differ.
