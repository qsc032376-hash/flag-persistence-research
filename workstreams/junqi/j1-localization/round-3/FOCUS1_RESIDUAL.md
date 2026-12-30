# M06 · A low within-side variance region of Focus 1

Work on row 1 of the [focused ledger](../../e6-chain/ledger.csv)
with all its [original constraints](../refinement/FOCUS_JOINT.md).
In particular $L=.24007\le h\le .24013$ and
$.007576368\le\sigma\le .007636368$. The independent neighborhood
$N$ of the maximum-degree pivot has mass $p=y$ by the maximum-degree
orientation. Write $C=N^c$, $z=p(1-p)$, $D$ for missing crossing
mass and $I=h+D-z$ for internal edge mass in $C$. Define
$$
 R_N=V-\frac{[(1-2p)h-I]^2}{z},\qquad V=h-4h^2-\sigma .
$$
**Subregion theorem.** For every marked chronological completion,
$$
 .5445\le p\le.5461,\quad .0074\le D\le.0082,\quad
 R_N\le2\cdot10^{-7}\quad\Longrightarrow\quad V_W\le.043705 .
$$
This uses the [10% all-order theorem](../refinement/asymmetric_caps.md)
and [global split curvature](../../effective-local-radius/SPLIT_CURVATURE.md).
The conclusion is for the designated objective, with an open row
complement.

## From original degrees to omissions

The full-degree sums on $N,C$ are $h-I,h+I$. Hence by
[orthogonal splitting](GRAM_RESIDUAL.md), $R_N$ is exactly the
sum of their two within-class variance integrals. In particular
a vertex's internal degree may offset its crossing deficit. The
following argument controls that cancellation.

Let $\tau=.0998$ and call a vertex bad if its missing cross degree
exceeds $\tau$ times the opposite mass. Write $p_0=.5445$,
$p_1=.5461$, $D_1=.0082$. On $N$ the bad vertices have full degree
below their side mean by at least
$(1-p_1)(\tau-D_1/[p_1(1-p_1)])>.0187$.

For a vertex in $C$, let $g$ be its degree into $N$ and $j$ its
internal degree. The two sets of neighbors span a missing rectangle
by triangle-freeness, so $gj\le D$. For weighted graphs their support
masses dominate the corresponding degrees. On the bad part
$g\le(1-\tau)p$. Since $j\le1-p$, for $g\le D/(1-p)$ we have
$f\le 1-p+D/(1-p)$. Above this breakpoint use convexity of
$g+D/g$ up to $(1-\tau)p$. Thus the gap below the full-degree
mean on $C$ is at least
$$
 \frac{L}{1-p_0}
 -\max\left(1-p_0+\frac{D_1}{1-p_1},
       (1-\tau)p_1+\frac{D_1}{(1-\tau)p_0}\right)>.0187 .
$$
Both classes charge the same $R_N$ on disjoint labels. The removed
bad mass is at most $2\cdot10^{-7}/.0187^2<e_0=.0006$.

With $c_0=1-e_0$, the retained relative omission is at most
$\tau/(1-e_0/(1-p_1))<.10$ on both sides. The retained graph
is bipartite since any two same-side vertices have common opposite
neighbors, ruling out internal originals. Write
$x=(1-p_1-e_0)/c_0>.4535$. This is a lower bound on the normalized
smaller mass, since that side is still in $C$ and deleting from
$C$ only minimizes the ratio for a given deleted mass.
At least $.0074-p_1 e_0>0$ holes survive in whole-space units.

Restriction preserves every successful retained comparison, and at
most two comparisons score on four labels. As in
[the arbitrary-deletion estimate](../contacts/FOCUS.md), the
retained cap and split penalty therefore give
$$
 V_W\le c_0^4\big[B_+-.2116(x-.432585)^2\big]+
 (1-c_0^4)/12-(.0074-p_1e_0)^2/2<.043705
$$
for $B_+=.04372729422144104837$. The square penalty uses whole-space
holes, so no extra factor of $c_0$ occurs. The other terms increase
when the actual retained mass is lowered to $c_0$.
One may sample the marked law with these colors as in
[FOCUS_INTRINSIC](../refinement/FOCUS_INTRINSIC.md). Conditional
on a vertex type its retained cross counts concentrate uniformly
over the sample by the union bound. The strict cap slack absorbs
sampling errors. The induced order uses its original chronology,
including any witnesses involving exceptional labels before restriction.

## A witness outside both earlier gates

Take $p=.5452$, $t=.00001$, $y'=p+t$, $j_0=.000001$, $h=.2401$.
Use a true bipartition with column mass $y'$. A special row group
of mass $j_0$ sees precisely a fixed column set of mass $p$. All
other rows see all columns with probability
$w=(h-j_0p)/(y'(1-y'-j_0))$. No further originals occur. The
special rows alone attain maximum degree. Set $\mu=w(1-y'-j_0)$.
Column degrees are $\mu+j_0$ on the pivot neighborhood and $\mu$
elsewhere. Thus $I=t\mu$, $D=z-h+I$. Weighted sampling gives
finite realizations with these limiting coordinates, since the
maximum group has a strict degree separation.

The [exact check](multi_projection.py) gives strict membership,
$R_N<8\cdot10^{-8}$ and $D+I-\sigma-D^2/z>9\cdot10^{-6}$, outside
G1. The highest degrees of mass $a=\alpha_*$ occur on rows, so
the maximum crossing mass is $aw y'+j_0(p-w y')$. This quantity
both bounds the degree sum of any target and is attained on an
independent set. Hence the previous target residual
$V-(s_0-s)_+^2/(4a(1-a))$ exceeds $.0001$, outside the small
target-residual strip. The theorem concerns the whole displayed
region. The witness only shows strict nonemptiness and separation
from the two earlier gates.
