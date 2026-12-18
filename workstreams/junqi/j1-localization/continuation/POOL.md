# H10 · Ordered merging on a positively supported rank-one cut

**Theorem.** Let the original kernel be zero within parts of masses
$a,b>0$, $a+b=1$, and $p(x)r(y)$ across, with $p,r$ positive
nondecreasing step functions of the mass coordinates $0<x<a$,
$0<y<b$, taking values at most one. Sorting the types is only a
choice of coordinates. Write $P(x)=\int_x^a p$, $R(y)=\int_y^b r$,
$h=P(0)R(0)$, $z=ab$. At this fixed prefix limit the optimized
marked envelope is exactly
$$
 V_W=hz-h^2/2+\sup_{\cal P}
         \int_{\cal P} P(x)R(y)(x\,dx+y\,dy),                   \tag{1}
$$
where the path runs monotonically from $(0,0)$ to $(a,b)$.
It is enough to take finite paths of horizontal and vertical segments.
For any finite rank meshes respecting all jumps, the merge below gives
a feasible score $L$ and the following upper:
$$
 L\le V_W\le L+\frac{a R(0)\Delta_A^2+b P(0)\Delta_B^2}{8},       \tag{2}
$$
where the two deltas are the maximum mesh widths.

For the three-class witness $a=.42$, $b=.58$, $p=.82,.86$ on
successive intervals of length $.21$, $r=1$, the exact enclosure is
$$
 \frac{813994686742058733507}{20000000000000000000000}
 \le V_W\le
 \frac{813994686770072733507}{20000000000000000000000}.
$$
Thus $.04069973433710\le V_W\le .04069973433851$, well below
$B_*$. This gives both a construction and an upper bound for
**all** histories. The earlier H3 neighborhood theorem and H5
transport estimates allow different perturbations.

## Actual chronology before relaxation

At any suffix time in a marked realization, keep the original
kernel, inserted internal pairs on both sides and actual cross fills.
Use $x^2/2,y^2/2$ for inserted internal masses. The active sets of
positive internal degree are nested, frozen on intervals with no
corresponding events, and have masses at least $x,y$ by capacity.
A live original cannot have an active endpoint, almost surely:
for such an endpoint the conditional probability of an internal
neighbor times the original probability across to the other endpoint
integrates to a positive number. The triple inequality prohibits
this product for a live edge. This uses conditional independence
and positivity almost everywhere, not complete cross adjacency
in each finite sample. The statement holds for almost every time
by Fubini. All vertex extensions keep the same distribution of
the two weights.

The remaining live mass is bounded by the product of the two
remaining weight integrals. Deleting mass at least $x$ removes
at least $\int_0^x p$ by monotonicity, and similarly on the
second side. Thus $P(x)R(y)$ bounds internal rewards. Cross fills
cost at most $h(z-h)$ in addition to prefix $h^2/2$.
This proves the upper in (1) without asserting that arbitrary
orders respect a block sorting. Time here is in units $[0,1/2]$
so the two internal clock increments are $x\,dx,y\,dy$.
The [marked representation](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
ensures this upper holds for arbitrary approximating sequences.

Conversely fill the whole cross cut, then grow nested cliques
in increasing rank order on the two sides, interleaving by any
finite segment path. Each pair is inserted at its larger endpoint
rank, measured by the internal mass clock. This order has atomless
event time on each nonempty segment. All unactivated cross pairs
have no triangle witness. Assigning their original weights gives
exactly $P(x)R(y)$ and all fills earn $h$. More formally, use
uniform conditional births inside the original and fill intervals,
and tag original deaths at the earlier activation of their endpoints.
Every triangle meeting an original uses an internal edge incident
with one endpoint at or after that time. The tags satisfy the
triple inequalities. Empty fill intervals need no conditional law.
This proves attainability for each segment path, including when
type classes are split.

## Derivation and dual bound

For a pair of ranks $(x,y)$ give it measure $p(x)r(y)\,dx\,dy$.
It earns the priority of its earlier rank:
$$
        A(x)=xP(x)/p(x),\qquad B(y)=yR(y)/r(y).
$$
Indeed integrating over later $y$ gives the horizontal term of (1),
and the vertical term follows by transposition. Ties have zero
product measure because the rank clocks are continuous with no
rank atoms. One can parameterize the path by $x+y$. Inverse
times at flat ranks are immaterial because there are at most
countably many such ranks. For every fixed opposite rank, earlier
ranks on the first side form one prefix. This encodes precedence
and uses each pair's budget just once.

On each first-side interval replace $A$ by its mean with respect
to $p\,dx$. The weighted primitive error at every mesh boundary
is zero. For a prefix ending $u$ into a bin of width $d$, write
$g(x)=xP(x)$. On this bin $p$ is constant, $|g'|\le a$, and
the prefix error is
$$
 d^{-1}\int_{\rm left}\int_{\rm right}(g(v)-g(w))\,dw\,dv .
$$
Its magnitude is at most $a u(d-u)/2\le ad^2/8$ by integrating
the distance $w-v$. Integrating over opposite ranks gives the
first error in (2). The other direction gives the second error.

Pool adjacent intervals when the earlier mean priority is smaller
than the later one, replacing the pair by its combined weighted
mean. Ties can be pooled too. Each merge raises or preserves every
weighted prefix integral and preserves both outer endpoint totals.
The final priorities are nonincreasing. Consequently the integral
of the pairwise maximum of the two pooled priorities is a dual
upper on the discretized path objective. Conversely, merge the two
ordered lists in decreasing pooled priority, using whole pools,
breaking ties in favor of the first side. This single interleaving
respects both clocks. Its weighted pair contributions attain that
dual upper, and also give the true continuous integral **on this
path**, since every opposite prefix ends at a pool boundary.
This proves (2) and the assertion about finite segment paths by
letting the mesh tend to zero. It does not claim that every block
of an arbitrary history could be reordered without cost.

## L19–L20 · Independent checks of scale, sign and scope

[pool.py](pool.py) uses widths $1/N$ and weights $p_j/100$.
On a bin $[j,j+1]/N$ let $S$ be the sum of subsequent integer weights.
The integrals of $p$ and $xP$ are respectively
$p_j/(100N)$ and $[(6j+3)S+(3j+1)p_j]/(600N^3)$, by direct
integration. Thus integrated pair values have denominator
$6\cdot100^2 N^4$. For each pooled block with numerator $S_0$ and
weight $W_0$, the verifier checks every prefix numerator $s$ and
weight $w$ satisfies $sW_0\le S_0w$, with equality at the end.
Both old and constant primitives are linear on each discretized
bin, so the inequality also holds inside each bin. Weights are
positive, block boundaries cover each rank exactly once and final
slopes decrease. The dual is evaluated by summing maxima, separately
from replaying the primal path one bin at a time. The residual
between the two is **zero**. The only upper error is the positive
term of (2), $1.4007\cdot10^{-12}$ at $N=200000$.
[Log](pool.log) also checks nesting of two enclosures and the known
balanced binary value.

A positive rank-one kernel includes the binary complete biclique.
A binary mask with genuine empty cross rectangles need not satisfy
(1). In particular $K_{2,2}$ with an isolate is outside this
positive-support model. As a separate finite precedence regression,
[tiny.py](tiny.py) checks all $6!$ suffixes. At each event it checks
the live bipartite rectangle on the two inactive complements minus
the product of the two isolate-contact sets. It agrees with direct
triangle detection. [The log](tiny.log) gives minimum 10 and
maximum 20 including the ten prefix credits. No finite enumeration
was used to prove the continuum merger.
