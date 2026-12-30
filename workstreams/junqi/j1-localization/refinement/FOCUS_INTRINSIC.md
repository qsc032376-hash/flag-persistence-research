# H14 · An intrinsic strip on both Focus 2 and Focus 3

Put $p$ equal to the limiting normalized maximum degree in the
[canonical chart](../../e6-final/domain/README.md), or any upper bound
on the essential supremum of the prefix degree $f$. The former is an
upper bound since cut convergence preserves every fixed star density,
hence the limiting degree law on $[0,1]$. It need not equal the essential
supremum. Throughout the closed Focus ranges
$$
 .24007\le h\le.24013,\qquad .007576368\le\sigma\le.007636368,
$$
the additional condition
$$
 0\le\Delta=2ph-h+\sigma\le .000048
$$
implies $V_W\le.043708<B_*- .000019$. This uses no pivot-interior
or cut hypothesis. It covers strips of both rows regardless of the
orientation of the maximizing neighborhood compatible with the inputs.

## Degree extraction

We have $\Delta=\int f(p-f)$ and
$p=(h-\sigma+\Delta)/(2h)$, whence
$P_-=.484095<p<P_+=.484325$. Mark vertices with $f<r=.46$
for removal. Let $e$ be their mass, $c=1-e$, $\nu$ their total
degree and $\xi$ the integral of $p-f$ on the retained population.
With $\delta=.000048$,
$$
 \nu\le v=\delta/(P_--r),\qquad \xi\le w=\delta/r,\qquad
 c=(2h-\nu+\xi)/p,\qquad
 e\le E=1-(2h_--v)/P_+<.0128 .
$$
Each of the separate upper estimates on $\nu,\xi$ is valid
simultaneously. They use their own disjoint portions of the
nonnegative integral, relaxing each to its entire upper bound.

Sample any admissible marked order as in
[Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
and keep the marks' vertex types for removal. With probability
tending to one, the empirical masses and degree sums above converge
to their expectations and each full degree differs from its type degree
by $o(1)$ uniformly. Indeed, given one type its incident indicators
are independent Bernoulli variables, so use Hoeffding and a union bound.
The empirical order has lower score at least the marked value up to
$o(1)$ in probability by that theorem's disjoint-comparison count.

In whole-graph units every retained degree after deletion is at least
$r-E-o(1)>.4$. Thus the retained graph is bipartite. Otherwise take a
shortest odd cycle of length $L\ge5$. It has no chord and each outside
vertex has at most two neighbors on it. Three or more would give cyclic
gaps at least two, one odd and at most $L-4$, forming a shorter odd
cycle through that vertex. Summing degrees on the cycle contradicts
the strict minimum degree. In either side the total degree after
deletion is at least $h-\nu-o(1)$, since each lost original is incident
to a deleted vertex. Each side has mass at least $(h-\nu)/p-o(1)$
by the maximum degree bound. Subtracting from $c$ gives an upper
$(h+\xi)/p+o(1)$. The smaller normalized side therefore satisfies
$$
 a\ge A-o(1),\qquad A=(h_--v)/(2h_--v+w)>.4978 .
$$
This fraction increases with $h$ and decreases with $v,w$.
Moreover $r-E>.90(h_++w)/P_-$. Thus the
[10% contact theorem](asymmetric_caps.md) applies directly to
the retained sample for all sufficiently small sampling errors.
By [split curvature](../../effective-local-radius/SPLIT_CURVATURE.md)
and its [enclosures](../../effective-local-radius/curvature_certificate.json),
its own normalized score is at most
$$
 U=.04372729422144104837-.2116(A-.432585)^2
$$
up to $o(1)$.

## Charging contacts to low-degree vertices

Split the removed set at $t=.20$. Low labels have $f<t$ and
mass $L$. Middle labels have $t\le f<r$ and mass $m=e-L$.
Their respective portions of $\Delta$ are $\Delta_L,\Delta_m$.
For the low degree integral $\nu_L$ and the middle mass we have
$$
 \nu_L\le\Delta_L/(P_--t),\qquad m\le\Delta_m/[r(P_--r)] .
$$
Indeed the minimum of $d(P_--d)$ on $[t,r]$ occurs at $r$ by
concavity and the endpoint check. We omit vanishing sampling
errors in the disjoint comparison counts that follow. Comparisons sharing a label contribute at most $O(n^3)$ before normalization.

* Comparisons touching a middle label cost at most
  $(1-(1-m)^4)/12\le m/3$ by the
  [two credits per four-set bound](../contacts/FOCUS.md).
* Among the rest, originals touching a low label cost at most
  $\nu_L/2$ since total event mass is at most $1/2$.
* For retained originals, events wholly in the low group cost
  at most $hL^2/2$. Comparisons wholly retained stay successful
  on restriction, since witnesses can only disappear. Their
  contribution is at most $c^4U$.

It remains to count retained originals against events from one
low label to a retained label. Fix that low vertex. Write $X\le Y$
for the two retained side masses in whole-space units. At a contact
event let $P,Q$ be the masses already contacted on the two sides
including that event, and put $u=P+Q$. The credited retained originals
at this event have mass at most $XY-PQ$. Indeed every such original
in the contacted rectangle would have a triangle through this
vertex, and those not yet born cannot earn. This argument includes
contacts made during the prefix. The least product at fixed $u$
occurs at one of the two endpoints by concavity, giving
$PQ\ge Y(u-Y)_+$. Thus in units of contact mass the total cost per
low vertex is at most
$$
 \int_0^{X+Y}(XY-Y(u-Y)_+)\,du=XY(Y+X/2)
 \le C=\tfrac32((h_++w)/P_-)^3 ,
$$
where $w=\delta/r$ is the earlier upper bound on $\xi$.
The post-state sum is bounded by this integral since its integrand
is nonincreasing. We integrate separately along each vertex's own
actual contacts, without replicating any retained comparison.

The chronology remains unchanged throughout. Adding the four classes
and the last contact bound $CL=C(e-m)$ gives
$$
 V_W\le (1-E)^4U+CE+h_+E^2/2+
 \delta\max\left\{\frac{1}{2(P_--t)},
                   \frac{1/3-C}{r(P_--r)}\right\}<.043708 .
$$
Here $4U<C<1/3$ makes $(1-e)^4U+Ce$ increasing on $[0,E]$,
and the maximum uses $\Delta_L+\Delta_m\le\delta$. The calculation
covers the entire strip, including equality edges, by
[exact endpoint checks](focus_intrinsic.py).

## Nonbipartite interior witnesses

Set $p=.48416$, $x=.2401/p$, $d=p-10^{-7}$,
$j=.00001$, $g=.00005$. Take core row and column masses $x,x$.
Use an additional leaf class of mass $t=.0002$ for row 2, $.001$
for row 3. A special row group of mass $j$ connects completely to
the leaves and with probability $(p-t)/x$ to the columns. Other rows
connect only to the columns with probability $d/x$. Put a disjoint
complete five-cycle blow-up of five equal masses $g$ on further
labels, and leave the rest isolated. These are triangle-free prefixes
with no bipartition. The special rows uniquely maximize degree.
The column degree is $y=((x-j)d+j(p-t))/x$, so the pivot crossing
mass is $(p-t)y+tj$ and the chart hole coordinate is
$p(1-p)-(p-t)y-tj$. The [exact log](focus_intrinsic.log)
checks both strict memberships and $0<\Delta<.000048$.

For finite realizations sample with these block probabilities.
Conditional concentration holds uniformly also for the number of
neighbors in each block by the same union bound. Hence all maximizing
pivots have the stated limiting type and crossing mass, using
independence of the neighborhood as a vertex set in the triangle-free
graph. Neither the sample construction nor the bound asserts full
coverage of either row.
