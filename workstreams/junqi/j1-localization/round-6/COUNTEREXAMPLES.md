# M38 and H30 · How far the ranking obstruction extends

## Exact interpretation of the ranked comparator

Let $r$ be any uniform vertex rank on a pullback, and use
[the notation of M37](SHARP_RANKED.md). In the suffix sorted by maximum
endpoint rank an original $xy$ with $r_x<r_y$ cannot die before
$Z(r_x)$. Almost surely conditional on this original there is a
positive mass of labels $z$ with $r_z<r_x$ and $W_{yz}>0$. Indeed
for fixed $y$ the measure $W_{yz}\,dz$ pushes to an atomless rank
measure, so almost every draw sees positive mass below its rank.
Triangle-freeness gives $W_{xz}=0$ on this fiber. Every such earlier
neighbor with $yz$ original supplies a witness at $Z(r_x)$.
Thus the essential first-witness time is exactly $Z(r_x)$.

For finite sampled realizations the same conclusion follows by
excluding the first original neighbor of each vertex, at most $n$
exceptions, then observing that a tied rank block contains at most
$n$ events. The resulting correction is $O(n^3)$ raw comparisons.
Hence the uniform-ranking score $Q_{\rm v}$ is exact for that
specific limiting schedule. Ranks coupled to the graph can include
private randomizers, with one rank per vertex throughout.

## A strict separation theorem for fixed prefixes

Suppose $h>0$ and $W$ has an enlargement $W+F\le1$ with zero triangle
integral, $F\ge0$ symmetric. Write $Z_F$ for cumulative event mass
of $F$ with the original ranks. Keep only $W$ as designated. Insert
the $F$ pairs first in the suffix, then order all other events by
maximum rank. For fractional kernels one draws the three pair colors
conditionally with probabilities $W,F,1-W-F$. Since $W+F$ is
triangle-free, all originals survive the first block. At any later
event the ranked successes from the original order still hold.
An early witness using only pairs of $W+F$ would give a triangle
there. Every other witness would require an event incident with one
of the later-ranked endpoints. Consequently
$$
 V_W-Q_{\rm v}(W,r)\ \ge\int [h-L(t)]\,dZ_F(t).               \tag{1}
$$
This is a comparison at the **same** designation. For any $z>0$
suppose some mass $p>0$ of $F$ touches $H=\{f\ge z\}$, where
$f$ is original degree. At most $p/2$ of that mass touches the
first $p/2$ of $H$ in rank order, by counting incidences and using
$F\le1$. Every remaining pair has $h-L(\max r)\ge zp/4$ by the
degree sum on those first vertices. This gives the rank-independent
strict gap $zp^2/8$. For a proper bipartition with minimum degree
$m$ and hole mass $D\le m^2$, taking all holes and integrating as
in M37 yields at least $4mD^{3/2}/3-D^2/2$.

**Necessary saturation.** Except for $h=0$, equality of the optimized
ranked and chronological values requires a binary prefix, no isolates
of positive measure, and a positive original codegree on almost every
nonedge. Indeed a nonbinary graphon can enlarge to its triangle-free
support, with positive added mass incident to positive degrees.
If there are isolates, join them to an independent original neighborhood
of positive mass. Otherwise, for a binary law with a positive mass of
zero-codegree nonedges, almost every vertex is covered by countably
many independent neighborhoods of a typical sequence of independent
labels. This follows by Fubini since $(1-f_x)^k\to0$. Disjointify
the cover, splitting a same-cell positive pair set by a dyadic cut
when necessary. Obtain disjoint independent sets with positive mass
of the indicated nonedges between them. Add only these pairs.
One new edge cannot close an old wedge because its codegree was zero,
two cannot close a triangle because both sides are independent, and
three cannot form a triangle across two sides. Some positive part
touches $\{f\ge z\}$ for a fixed $z>0$. This proves strict separation
in each case by (1). Conversely these are exactly the conditions for
no positive triangle-free enlargement at positive density. They do
not assert that every saturated graph has equal values.

In particular for **all positive-density bipartite prefixes** equality
holds precisely at spanning complete bicliques, by the restricted
optimum and its ranked schedules. For any other such fixed prefix
no attaining history admits the two horizon inequalities of Round V.
This includes prefixes arbitrarily close to the optimal one. Therefore
an unconditional fixed-prefix reconstruction cannot prove J1.
At global extremality (1) is a lower bound on the correction that
the actual order must achieve. It is not an upper bound on that order.

## Regression cases

* For the union of four balanced bicliques of equal weight, $h=1/16$.
  The old bound $L(t)\le h(1-t)$ gives $Q_{\rm v}\le19/1536$ and
  filling aligned cross holes already gives $7/512$. The gap is
  $1/768$. The strict separation proof also works with just **two**
  components, or one connected incomplete bipartite component.
* The original connected rectangular family with class sizes
  $(2,16,1,7)r$ in [the counterexample audit](../../asymptotic-rigidity/COUNTEREXAMPLES.md)
  beats the complete prefix on its forced split by at least
  $79/913952$ in the limit. Thus the universal upper
  $F(a)-D^2/2$ without the qualifications of [M40](PROMOTION.md)
  is false. This does not conflict with (1), which compares one
  lower schedule to another.
* The equal pentagon blow-up is binary with no isolates and all
  nonedges have positive codegree. It admits no such promotion,
  although its one-edge defect is positive. A complete optimal
  biclique likewise has no promotion and admits a ranked optimum.
  The saturation test cannot distinguish these two examples by itself.

[Exact checks](time6.py) also cover finite witness collisions, partial
promotion and order dependence. They are regressions for the proofs.
