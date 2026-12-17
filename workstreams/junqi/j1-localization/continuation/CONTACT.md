# L14, L15, H8 · A contact and inversion criterion for annular loss

## Scope of the comparisons

PR 10 at [8062aba](https://github.com/qsc032376-hash/flag-persistence-research/tree/8062abac0d911696285a2959bd60bb2aff13e2d5/workstreams/youyang/adaptive-defect-structure)
distinguishes ADAPT0 (a proper bipartition) from ADAPT (any cut
without charging the internal originals). AFC in AFC_DISPROOF.md is
defined only for the former. A nonbipartite counterexample to AFC
literally is undefined. ADAPTIVE_PARTITIONS.md §A3 reports ADAPT
failures on five-cycles with extra vertices. The following independently
reproduces one. On a five-cycle plus one isolated label the best
score is 36, while the largest uncorrected cut bound is 34 with
one internal original. [Exact suffix and log](adapt.log).
[adapt.py](adapt.py) recurses over the present edge set, adding the
number of surviving originals after each possible next edge and
taking the largest continuation. Once none survives the rest score
zero. Every proper cut or its complement has smaller side 1, 2 or 3,
so the cut list covers all nontrivial cuts. The empty cut adds zero.

Even for bipartite inputs the unrestricted same-cut comparison fails
in PR 10 at a skew aspect (reported 574 versus 573 at 13 vertices).
The capped and shielding-free hypotheses in that branch are material.
JOINT_CHARGING.md's general payment inequality remains open.
At [PR 17 round 3](https://github.com/qsc032376-hash/flag-persistence-research/tree/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-3),
support/MIXED_SUPPORT.md requires a bipartite positive support,
aspect $[.42,.47]$, both relative support omission caps $.02$
and additional weighted hole fraction $\le.02$. Under its theorem
the debit already contains the entire square of the combined
deficit. Neither another support square nor another inversion debit
can be added. The distinct profile/SUPPORT_CAP.md tests use their
own ranges. These references locate the interfaces. The following
criterion does not assume any unresolved payment or support result.

## A single charge on the actual contact history

Fix any cut of smaller size $a$, larger $b$, $z=ab$, internal
original mass $i$, cross-original mass $h-i=z-D$. Work on finite
orders, with integrals in whole-graph units, and pass to limits.
As in [ranks](../ranks/README.md), reorder the triangle-free original
block so crossing originals come first. Treat internal originals
as the initial internal events and account separately for their
own credits. Keep all labels, internal lists and fills.
Let $x^2/2,y^2/2$ be the installed internal masses, $\alpha,\beta$
the masses of vertices touched by them. Always $\alpha\ge x$,
$\beta\ge y$. Use the post-state on the entire interpolated slot,
$dT=x\,dx+y\,dy$. Append unused capacities with zero live reward
for the comparison only.

Write $L$ for live cross-original mass, $S$ for the portion with
at least one active endpoint, and $J$ for the mass of all pairs
in the inactive cross rectangle that are not live originals.
Define the two nonnegative quantities
$$
 U=(a-x)(b-y)-(a-\alpha)(b-\beta),\qquad
 P=\int_{\rm fills}(z-D-L)\,dF_{\rm fill}.
$$
On real internal slots $L=(a-x)(b-y)-U-J+S$. Let $I$ be the actual
reference deficit $F(a)-z^2/2-\int (a-x)(b-y)dT$ on the completed
radial path. It is nonnegative by pooling. Then
$$
 q_n-h/(2n^2)\le F(a)-D^2/2+i(1/2-h)+i^2/2
       +\int_{\rm real\ int}(S-J-U)\,dT-P-I .                    \tag{1}
$$
Indeed the first crossing block and fills contribute $z^2/2-D^2/2-P$
up to the crossing self correction. The internal originals themselves
earn $i^2/2$ in their block up to the remaining self correction and
at most $i(1/2-h)$ thereafter. Promoting their event slots to the
internal clock pays only cross originals there. The reference on
appended increments is nonnegative. Thus each successful comparison
is assigned once. A cross original with two active endpoints is
in $S$ once. This avoids identifying two classes of deaths that
might have the same witness.

For an upper certificate, assign each such surviving pair to one
active endpoint, breaking ties toward $A$. Send its unit to the
current holes at the other endpoint opposite its internal neighbors,
uniformly over those neighbors. If $r_v>0$ is the internal degree
of the assigned endpoint $v$, a hole $(u,w)$ receives at most
$$
 \sum_{v\in N_{\rm int}(u)}\frac{1}{nr_v}
   +\sum_{v\in N_{\rm int}(w)}\frac{1}{nr_v}
$$
in edge-count units (one direction of the transport for each sum).
All routed holes are truly missing by survival. Integrating a hole's
load stops at its actual fill. This is an alternative bound on $S$,
not an extra gain alongside it. The moment version of this transport
in H5 uses different thresholds and a bipartite input.

## A usable sufficient test

For any proven upper $E$ on $\int(S-J-U)dT-P-I$, if
$i\le D$ and $E+i/2\le D^2/4$, then
$$
 q_n-h/(2n^2)\le B_*-.048s^2 .                                  \tag{2}
$$
Indeed $i(1/2-h)+i^2/2\le i/2$, $s\le |a-\alpha_*|+2D$
by adjusting this cut, and
$.2116u^2+D^2/4\ge .048(u+2D)^2$ by weighted Cauchy.
Thus (2) gives $.048\rho^2$ on any fixed annulus. Unlike imposing
AFC on every cut, this criterion tolerates unpaid positive residual
up to a specified amount. It suffices, for instance, for bipartite
cuts if $\int S\,dT\le D^2/4$. This includes shielding-free histories.

Another explicit test is $.42\le a\le.45$, $i\le.0001$ and a time
at which $x\ge.10,y\le.15$. For each rank in $[0,.10]$, all opposite
ranks in $[.15,3b/4]$ come later up to null endpoints. Their pooled
priority exceeds the earlier one by $3(b^2-a^2)/16\ge.01875$.
The [pooled inversion bound](../ranks/README.md) implies
$I\ge.10(.4125-.15).01875=.0004921875$.
If $\int S\,dT\le.0003$, (1) gives loss at least $.0001421875$
even discarding both fill and slack terms. This is a sufficient
chronological condition, with no claim that every completion enters
this rectangle. The missing step is to control the net active
credit over **all** histories left by the other tests, or prove
that a different comparison already excludes them. H6 separately
handles some nonbipartite originals via projection, without transferring
its price to (1).

## Applicability to actual persistence

For H4, the input $h$ is a continuous edge density. For H6 the
one-edge triple density is also continuous in cut distance. To see
this for $Q=\int f^2$, the degree difference has $L^1$ norm at most
twice the cut norm by testing its two signs against the whole space,
so the difference in $Q$ is at most four times that norm of kernels.
The fractional edit is $5/2$-Lipschitz by testing one square and
one rectangle on a common atomless pullback. For an integral target,
moving mass oppositely on two split finite labels gives a concave
quadratic cost, so successive endpoint rounding realizes the
integer minimum. Changing the target then costs at most $1/(2n)$
for nearest or $1/n$ for floor. These are the hypotheses of
[the full-free-graph transfer (3)](../../BETTI_BRIDGE.md).

If the **full** free graphs of an arbitrary filtration converge to
$W$, normalized Betti persistence plus the squared displaced-free
mass has limsup at most $V_W$, uniformly over fields. For example
if $h(W)\ge.24925$, H4 bounds this by $B_*-.000012$.
This uses the maximum over all marked realizations and the limiting
boundary proof. A test on just one contact path in (1) does not
bound $V_W$: one must cover every competing order (it suffices to
cover every sequence approaching that envelope). A fixed designated
prefix does not substitute for the full free graph. No finite Betti
bound on an arbitrary continuation is implied by these finite
lifetime estimates.
