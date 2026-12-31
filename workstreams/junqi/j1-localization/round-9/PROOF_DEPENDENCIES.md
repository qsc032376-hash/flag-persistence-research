# Scope, dependencies and regression audit

Base commit 84cb41bb34fc2f7fd5f24f5b73edae50a1e27618 of
[PR 28](https://github.com/qsc032376-hash/flag-persistence-research/pull/28).
Retain the [Round VIII audit](../round-8/PROOF_DEPENDENCIES.md).
Quantities on a test cut, a designated history, its fixed-prefix
optimum and unrestricted global attainment have distinct roles.

## Mathematical inputs

* [Marked compactification](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
  and [Round VI A–F](../round-6/PROOF_DEPENDENCIES.md) use the
  representation theorem for dissociated exchangeable arrays,
  sampling and identification up to graphon equivalence, and
  deterministic representation at binary optima. These standard
  mathematical dependencies are imported. We use whole-space
  unordered pair masses, so a full graph has mass $1/2$. The
  sampling argument retains death tags. Cut convergence of births
  alone would not give chronological continuity.
* H44 uses the fixed-rank slot identity of
  [R6 §3](../round-6/DEATH_RANK_DUAL.md) and H45. The Hall comparison
  uses the original proper cut. The inversion loss charged to
  exterior contacts uses a second order after compressing the core.
  The sharp quadratic calculation also needs the
  [restricted profile](../../BIPARTITE_OPTIMUM.md) and
  [Taylor certificate](../../effective-local-radius/SPLIT_CURVATURE.md).
  The R8 linear obstruction is needed only to interpret the
  cancellation. The new upper and construction are independent
  of its proof.
* H45 uses [R6 §1](../round-6/DEATH_RANK_DUAL.md), including
  attainment on common extensions, and [the pooled loss identity](../contacts/CONTACT.md).
  Compression is nondecreasing and the cost of idle core rank
  is recorded by exterior receipts. The forbidden rectangle and
  opposite-side floor use the same true contacts. Late small
  ranks are paid by pool splitting, and the inversion and
  splitting fractions together stay below one. The
  [weighted extension](LIFT9.md) uses only score conclusions.
  It does not supply a binary Hall witness on a fractional kernel.
* H46 uses [the global death slope](../round-5/ZERO_DEFECT.md),
  [the geometric live cap](../round-7/ODD7.md) and
  [one terminal coloring](../round-8/ODD8.md). Its conditional
  dual keeps the two marginal bounds on the matching after
  routing and witness discounts. The all-order estimates instead
  use disjointness at live endpoints and weighted Mantel. Price P
  uses the geometric cap alone, also for atomic death laws.
* H46–H47 use [the nested kernel](../round-3/CONSISTENT_CLOCKS.md),
  [signed rates](../round-4/SEVEN_REGION_CLOCKS.md),
  [the large-cap check](../round-8/CORRELATED8.md) and
  [incident-cell interpolation](../round-7/FOCUS7_CLOCK.md).
  Installed pairs, active sets and missing kernels belong to one
  order. The new strip integrates all rows against one common
  column budget. The padded clock includes zero cost at the
  origin. Its use of the upper endpoint of the fill interval
  would be invalid without this change of variables.
  [The stopping argument](../round-7/STOP7.md),
  [column radius correction](../round-8/ROWTAIL8.md) and
  [two-credit cap](../round-4/FOUR_LABEL.md) apply in the
  1.5 percent result only on the proper deletion subdomain.
  The global band proofs invoke [one reweighting](../round-5/UNIFORM_DELETION.md)
  at a time. The lower $B_-$ is used with a positive coefficient.
* H48 uses [optimal rank regularity](../round-7/RANK7.md),
  [window inequalities](../round-5/ZERO_DEFECT.md),
  [the exchange maps](../round-8/DOUBLE8.md) and
  [root reweighting](../round-6/VARIATION.md). Higher polynomial
  coefficients are dropped only for **nonnegative** increments
  of vertex weights on the new history. Signed two-sided tests
  are used at the old history for stationarity. Disjoint
  windows compose, while multiple choices in a single window
  are alternatives. The power estimates differentiate primitives
  and do not require densities for death times.

## Boundaries and controls

Keep all [prior counterexamples](../round-8/PROOF_DEPENDENCIES.md#regression-and-verification-boundaries)
and the earlier examples linked there. In particular:

* At the R8 connected example, even optimizing the rank cannot
  justify dropping the full comparison loss. The three-component
  bookkeeping of H45 retains crossed prefix credits. The
  [finite check](compression9.py) sorts simultaneous deaths with
  ties, compares the Fubini totals on a six-vertex graph with
  both spoke types and internal exterior edge, and tests the
  spoke bound on every order. Its core is too small to test
  nonzero excess core prices. It supplies no limit proof.
* The odd witness bound on a terminal coloring requires global
  hypotheses. The R7 late pentagon blocks a universal use.
  H46 tests a pentagon and a duplicated endpoint where a single
  hole receives two routed incidences. Failure of a static upper
  to beat the benchmark is an obstruction to that estimate only.
* H47 tests all four Focus signatures at two tail masses. The
  shared-column example demonstrates double counting by
  independent cohort charges. No prior global or all-order
  exclusion is reversed by these structural examples.
* H48 retains the R8 sparse isolate example, and checks neutral
  trial exchanges with root drift. A negative change of guaranteed
  comparisons alone does not preclude an actual gain on resorting.
* The [double star](../../BETTI_BRIDGE.md) blocks applying a
  fixed-designation reward upper to arbitrary actual Betti
  continuations. The full-free-graph interface is unchanged.

## Corrections and review scope

An intermediate H45 estimate with $.072$ in place of $.0933$
and a $.005e$ budget would have given only $.0029875e^2$ after
using $.256I$. Rounding it to $.003e^2$ was unsafe. The proof
here uses the stronger cubic delay estimate, and checks both
new linear budgets exactly. For the exceptional-column
corollary in H46–47, the lower on $b$ is $.49981$ from this
specific cut interval. Substituting the broader $.4996$ in
that last calculation does not certify its endpoint.

The scripts check rational inequalities, finite controls and
integer propagations. The default run checks the previous
round's nested receipts. All 27 exclusion grids have a reverse-direction check.
Four also have an arbitrary-precision forward calculation.
The implementations use the same analytical rates. The continuous
majorizations still require a mathematical review. No Lean verification,
independent central approval or global closure is claimed.

### How the second propagation checks the grid

[The backward reader](backward9.cpp) has its own trim, strip, rate
and recurrence formulas, without compiling or modifying the R7
source. For each node it maximizes the upper increment on each
outgoing edge over all incident cells. The successor value is
already available in a reverse lexicographic sweep. At the terminal
node set the value to zero. Induction therefore gives at the origin
the maximum of sums along increasing lattice paths, the same
quantity the production forward pass must obtain at its terminal.
Agreement checks the discrete potential. Continuous validity uses
the **forward** interpolation argument in the cited proofs.

Variants 1 and 2 use H46 stock and reserve. Variants 3 and 4 use
H47's padded clock, with the extra reserve on the first four
bands in variant 4. A floating square root only seeds an integer
search, followed by both enclosing integer inequalities. The
ordinary and wide signed bounds in the clock proofs apply also
in reverse. For example the direct H46 extra numerator
$6 S D^2 w^4 n^2$ for $w\le F_0$ is formed in 128 bits. All
other extra products use the same bounds already given. The build
also traps signed overflow. [The driver](independent9.py) reads
only the grid inputs and expected terminal potentials from the
three logs. For the optional Python propagation it adapts the
R8 arbitrary-integer audit. The four recorded Python checks are
exactly the first four H47 grids. They have not been extrapolated
to the other 23.
