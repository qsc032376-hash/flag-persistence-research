# Round X findings for review

**J1 and the four large-tail Focus 2 signatures remain open.**
All scores here are asymptotic designated scores. Let $C$ be
their unrestricted supremum and $V_W$ the envelope over
chronological suffixes for a fixed prefix. Compare the scores
below with $.04372729422144104836<B_*\le C$.
[Ledger](TASK_LEDGER.csv) · [Proof dependencies](PROOF_DEPENDENCIES.md)
· [Open problem](J1_FRONTIER_ROUND10.md).

## H49 · A global exclusion with one deletion

Suppose $h\ge.24007$ and full degrees are at most .532.
[Seven aspect bands](BILATERAL10.md) give $C-V_W>5\cdot10^{-9}$
after one bilateral deletion if the retained normalized split
falls in the prescribed band with relative omission caps .20.
In particular, for either orientation with initial masses in
$[.4995,.5005]$, delete the columns missing over .184 of
the rows, then the rows missing over .20 of the remaining
columns. A combined mass at most .0375 suffices. If the
retained smaller fraction is at least .495, arbitrary deletion
of up to .050 preserving both .20 caps suffices. R9 with no
row-tail restriction at .045 regular columns remains useful.
These are **CLOSED-GLOBAL** statements.

## H50 · Linear exterior incidence with incomplete core

[The comparison](COMPLETION10.md) allows positive core
omissions independent of $e$. For core masses $u\in[.432,.433]$,
$b\in[.567,.568]$, $e=1-u-b\in(0,10^{-9}]$, relative core
omission caps $10^{-5}$ and exterior degrees into these parts
at most .20 and .05, the following are **CLOSED-ALL**.
Here $D$ is the core omission mass and $P$ counts all
originals touching the exterior once.

| Condition | Guaranteed $B_*-V_W$ at least |
|---|---|
| $P\le.025e$ | $D^2/2+.407De+.003e^2$ |
| No exterior internal originals and $P\le.05e$ | $D^2/2+.382De+.041e^2$ |

The pre-supremum comparison also charges the population for
spokes into $B$, positive internal delays and part of the
common fill integral. The proper-split corollary retains
$F(a)-Q_r^+$, including the loss missed by the connected
counterexample to the shorter Hall target.

## H51 and H52 · Matching or improvement

[Post-payment routing](MATCH10.md) gives an exact weighted
dual for monotone residual capacities, a measurable conversion
of diagonal requests and a formula for trimming aggregate
overloads. The [protected-history bound](MATCH10_BOXES.md)
implies all-order exclusions J and K below. At one test rank
a product flow of mass .00022336875 brings the floor-only
.04381857265625 down to .04359520390625. This comparison
at a test rank is separate from the uniform results.

[H52 (5)](EXCHANGE10.md) gives a lower bound on the directed
matching supremum at attainment. Falling below this threshold
gives a specific guarded lowering and compensating raise,
with a vertex reweighting when needed. In a common crossed
window, for every eligible internal supply subset $X$, a global
optimum requires
$$
 |N(X)|\ge |X|+(|X_{AA}|-|X_{BB}|)^2/3.
$$
[The example](EXCHANGE10_TERMINAL.md) has constant root
marginals. No permitted terminal price change alone improves
the fixed-rank guarantee. The old side tilt alone also fails,
yet the simultaneous switch and tilt strictly improve it.
A shortfall against a **score target** need not be a violation
of the new exchange threshold.

## H53 · Realized structural survivors and all-order exclusions

The [domain index](focus10_domains.csv) gives overlapping
sufficient conditions. All five rows below allow internal
originals, either orientation and smaller cut mass at least
.4996. J and K use mean relative cross omission in
$[.0394,.0415]$. A, B and C use total density in
$[.24007,.24013]$, with **all** the exceptional-mass and
ordinary-cap conditions of [the layer proof](FOCUS10_CLOCK.md).

| Region | Relative maximum omissions | Additional layers | All-order upper |
|---|---:|---|---:|
| H51 J | .750, .045 | none | .043714 |
| H51 K | .725, .047 | none | .043721 |
| H53 A | .525, .10 | two-sided | .043591272772100 |
| H53 B | .625, .30 | two-sided | .043689613490472 |
| H53 C | .750, .286 | two-sided plus nested row tail | .043634553458249 |

The [sixteen examples](FOCUS10.md) comprise twelve proper and
four genuinely odd limits. Each of L0L, L1L, H0L and H1L occurs.
All pass the specified prior structural screens. Twelve of the
sixteen cannot reach the two retained .20 caps even after .050
deletion on any cut. The C family also lies outside A and B
on every cut. All sixteen are now **CLOSED-ALL**. Each closed
cut-distance ball of radius $2\cdot10^{-8}$ around them has
upper below .043716, a **CLOSED-LOCAL** result.
The remaining intersection including chronology and global
stationarity has unknown feasibility.

No complete Focus row or previously open E6 coarse cell is
claimed closed. See [the ten-round guide](TEN_ROUNDS.md)
for inherited obstructions and [the frontier](J1_FRONTIER_ROUND10.md)
for the minimal missing global implication.
