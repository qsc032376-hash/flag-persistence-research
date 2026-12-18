# Two simultaneous degree caps cover the three delayed-fill examples

**Theorem.** Take a triangle-free designated prefix, any completion,
unordered original mass $.24007\le h\le.24013$ and normalized
post-insertion score $q$. Suppose there is a cut into rows of mass $a$
and columns of mass $b=1-a$. Every row misses at most a fraction $K$ of
all columns, and every column at most a fraction $L$ of all rows. Any
one of these closed ranges suffices.

| Family | $K$ | $L$ | Row mass $a$ | Intermediate certificate node |
|---|---:|---:|---:|---:|
| 1 | .24 | .13 | $[.465,.540]$ | .500 |
| 2 | .40 | .10 | $[.489,.540]$ | .510 |
| 3 | .16 | .16 | $[.4541,.500]$ | .477 |

Then in the limit
$$
                 q\le .043686 < B_*-.00004129.                    \tag{1}
$$
For finite graphs add $h/(2n^2)$ to the first upper bound. For the
benchmark use $B_0=.04372729422144104836<B_*$ from the
[E6 certificate](../../e6-final/BENCHMARK.md). A more general version
allowing nonbipartite graphs follows in §5.

Both caps are below $1/2$, so every pair of vertices in a part shares
an original neighbor. Triangle-freeness forces the prefix to be
bipartite on this cut. No other property of the arrangement of holes
is used. Family 3 includes either orientation in the focused moment
range if both caps are met. Indeed order the sides with the smaller
first and use $h-\sigma\ge h^2/(ab)$ by Cauchy–Schwarz on both parts.
The function $h^2/(h-\sigma)$ increases in both arguments here, and
$.24007^2/(.24007-.007576368)>.4541(1-.4541)$.

This calculation extends the
[asymmetric comparison](https://github.com/qsc032376-hash/flag-persistence-research/tree/493f3c09b895a5b62d545f48b1582b6080b1e2f4/workstreams/junqi/e6-final/asymmetric)
beyond its $.04$ column cap. We retain the current missing pairs
separately on active and inactive labels. The verifier now uses two
variable caps, both side orientations and the original total-hole
constraint. It has no variance branch or optimization input.

## 1. The three explicit histories

Consider the [previous delayed-fill constructions](../../e6-final/checkpoint/states.py).
Fix $h=.2401$ and $\sigma=.007606368$. On rows of mass $a$, the affected
subset has mass $u$, each missing exactly mass $R$ of columns. All
other rows are full. Columns of mass $w$ miss $M_1$ rows each, the rest
miss $m$ each, in whole-space units. The parameters are
$$
 \delta=ab-h,\quad w=\frac{\delta-bm}{M_1-m},\quad
 R=1-\frac{\sigma+wM_1^2+(b-w)m^2}{\delta},\qquad u=\delta/R.
$$
Use the following rational data. The ceilings in the last column
apply to **every** completion, including those with no fills during
the initial $.0019$ of internal time.

| Canonical index | $(a,m,M_1)$ | $R/b$ | $M_1/a$ | Family | Limiting upper |
|---|---|---:|---:|---:|---:|
| $(14,17,0,0,0,0,0)$ | $(.468,.015,.060)$ | $38669/168644$ | $5/39$ | 1 | .043657959769 |
| $(15,16,0,0,0,0,0)$ | $(.490,.017,.045)$ | $58123/147000$ | $9/98$ | 2 | .043672042915 |
| $(15,16,0,0,1,0,0)$ | $(.520,.0195,.050)$ | $850691/2280000$ | $5/52$ | 2 | .043443604723 |

Every entry lies strictly inside the cap and aspect ranges. To realize
the omissions on $u$ times each of the two column classes, use a cyclic
interval of relative width $M_1/u$ or $m/u$ in the difference of the
normalized coordinates. These widths are between zero and one.
One can use a common finite cyclic subdivision by rationality.
The resulting row deficiency is $(wM_1+(b-w)m)/u=R$.
Since $a-u>.07$ one may first grow a clique on $.07$ mass of full
rows. The maximum degree for the canonical chart is $p=\max(b,a-m)$.
The internal mass in the complement of the canonical neighborhood
is $i=0$ when $p=b$ and $i=m(b-R)$ otherwise. In the latter case the
isolated-from-pivot rows all have degree $b-R$. The verifier checks
the two moments and all three bin inequalities on
$\min(p,1-p),\max(p,1-p),p(1-p)+i-h$. The score proof continues using
the fixed bipartition throughout. Varying the sizes and moments
slightly preserves these strict eligibility inequalities. Thus
each row has a nonempty subregion covered, without any inference
that the entire row is covered.

## 2. Fixed state, score and live bounds

Keep the original graph and every inserted pair with its endpoints.
At a state the active rows and active columns are the sets of endpoints
of inserted internal pairs on the respective sides. Inserting a row
pair takes a union on the row side and leaves the column graph and all
its active labels unchanged. The column rule is symmetric. A fill
changes neither internal graph. All state estimates below concern this
same state. They do not assert that their upper bounds can be attained
simultaneously.

Write $z=ab$ and use units of the respective side masses for degrees
and vertices, their squares for internal edges and $z$ for crossing
edges. Thus the original cross fraction is $1-d=h/z$. On every
stated range
$$
                 D=.0313\le d\le M=.04
$$
by bounding $z$ between $.4541(1-.4541)$ and $1/4$. Write $m'$ for
the current unfilled fraction and $\ell$ for live cross fraction
in these units. Write $u_A,u_B$ for current internal edge masses.
Hereafter $X,Y$ denote arbitrary lower bounds on
$\sqrt{2u_A},\sqrt{2u_B}$. Put
$$
 W(w_A,w_B)=w_A\int\ell\,du_A+w_B\int\ell\,du_B
                -\int(1-d-\ell)\,d(-m').
$$
Finite integrals use the reward after the actual insertion. The
triangle-free prefix earns $h^2/2+h/(2n^2)$. Giving each fill
provisional credit $h$ and deducting its lost fraction gives exactly
$$
 q=zh-h^2/2+z^2 W(a/b,b/a)+h/(2n^2).                            \tag{2}
$$

### Active and strong labels

Write $\alpha,\beta$ for active fractions, $s,t$ for the fractions
with internal degree above $L,K$ respectively (strong). A live
row–column edge requires all current internal neighbors of either
endpoint to be current cross omissions of the other. Thus no strong
vertex is live. An active row has at most $K$ live degree by choosing
one internal neighbor, and the analogous column bound is $L$.
For $r\in\{\alpha,s\}$ and $p\in\{\beta,t\}$ remove respectively
all active or just strong labels on each side. The remaining rectangle
contains at least $(D-Kr-Lp)_+$ original omissions. Hence
$$
 \ell\le\min\{1-D,\ (1-r)(1-p)+K(r-s)+L(p-t)
                       +\theta(Kr+Lp-D)\}                       \tag{3}
$$
for each $\theta=0,1/8,\ldots,1$.

The internal edge count gives
$$
 X\le\alpha,\quad X^2\le s^2+(\alpha-s)(L+\min(s,L)).
$$
Count the strong square, the weak degree sum and the weak-to-strong
incidences once more. The column inequalities transpose $X,L$ to
$Y,K$. For fixed opposite variables (3)'s second argument is affine
in the two variables here. To upper bound it, include both endpoints
of $s=\alpha$ on $[X,1]$. When $X\le L$ include both endpoints of
$s=0$ as well. Otherwise set $c=X^2-L^2>0$. For
$\alpha\le L+c/(2L)$ the lower curve
$s\ge L+\sqrt{X^2-2L\alpha+L^2}$ follows by rearrangement. It is
concave, so its two endpoints up to $\alpha=1$ suffice.
For larger $\alpha$, $s<L$ requires
$s\ge c/(\alpha-L)-L$. The two tangents at $s=L,0$ give
$$
 s\ge\max(0,L-(\alpha-L)L^2/c,\ 3L-4(\alpha-L)L^2/c),
$$
also true when $s\ge L$. Include endpoints and the corners at
$\alpha=L+2c/(3L),L+c/L$ that lie in the interval. Taking the
maximum over the two lists bounds each of the 36 expressions.
Take their minimum. Endpoints with slack are only algebraic bounds.

### Trims from current holes

For $0<k<1$ use
$$
 C_k(X)=\begin{cases}
 0,&X=0,\\
 \max\{1/X,(1+\sqrt{1-X^2})/X-1\},&0<X^2\le2k-k^2,\\
 (X-k-\sqrt{X^2-2k+k^2})/k,&X^2>2k-k^2 .
 \end{cases}
$$
Select the $1-X$ fraction of lowest internal degree on the row side,
allowing fractional ties. At a column missing fraction $w\le L$,
let $r$ be the fraction of rows of internal degree above $w$. The
live mass outside the selection is at most $(X-r)_+$, and
$X^2\le r^2+(1-r)(w+\min(w,r))$ by the preceding count.
We claim $(X-r)_+\le C_L(X)w$. At zero radius it is immediate.
Let $w_0=1-\sqrt{1-X^2}$. For $w\le w_0$, $r\le w$ would give
$X^2\le w+r(1-w)\le 2w-w^2\le X^2$, requiring equality.
Thus $r\ge w+\sqrt{X^2-2w+w^2}$ in this range.
The resulting excess bound is convex in $w$, vanishes at zero,
and its ratio to $w$ is largest at $\min(w_0,L)$.
For $w_0\le w\le X^2$, the low-degree sum and unit upper on remaining
degrees give $r\ge(X^2-w)/(1-w)$. The ratio is at most
$(1-X)(X+w)/(w(1-w))$. This has maximum at an endpoint of
$[w_0,X^2]$ by the derivative sign $w^2+2Xw-X$.
This case only arises for $X<1$. For $w\ge X^2$ the ratio is at
most $1/X$. Substitution proves the claim.

With $A'=C_L(X),B'=C_K(Y)$ and $P=(1-X)(1-Y)$, the two estimates
separately and jointly imply
$$
 \ell\le\min\{P+(A'+B')m',\,1-X+A'm',\,1-Y+B'm'\}.               \tag{4}
$$

### Charge the same current hole only once

Partition $m'=m_0+m_1$ according to inactive and active columns.
On inactive columns the row trim gives at most
$(1-X)(1-\beta)+A'm_0$. For each row let $v,w$ count live and
unfilled mass among active columns. Every ordered choice of a live
and a present active column lacks an internal pair, including the
unavailable diagonal. Each such ordered pair receives at most $L$
mass from its live endpoint. Thus
$\int v(\beta-w)\le L(\beta^2-Y^2)$.
For $0<C\le1$ and $\beta>0$,
$$
 v-Cw\le\frac{(1+C)^2}{4C}\frac{v(\beta-w)}{\beta}.
$$
Indeed it suffices to test the affine inequality at $v=0,\beta-w$,
and at the latter endpoint the slack after multiplication by
$4C\beta$ is $[(1+C)(\beta-w)-2C\beta]^2$. Consequently the active
columns contribute at most $L(1+C)^2(\beta-Y)/(2C)+Cm_1$.
This also holds for $\beta=0$. If $L(1+C)^2\le2C(1-X)$, then
$$
 \ell\le P+A'm_0+Cm_1\le
 P+\min\{\max(A',C)m',\ Cm'+(A'-C)_+L(1-Y)\}.                  \tag{5}
$$
Here $m_0\le L(1-\beta)\le L(1-Y)$. Also use the transposed
estimate. The verifier takes $C=1/q'$ for the last admissible
denominator in its fixed list. An upper on $m'$ can be used in
every one of these expressions. When an internal pair activates
a new column, all its current holes move together. No simultaneous
change to row labels or to the unfilled cross area occurs.

## 3. Replaying a fixed potential on all actual transitions

For each tabulated aspect endpoint or intermediate node take
$w_A=a/b,w_B=b/a$. Use a trilinear potential on
$(u_A,u_B,M-m')\in[0,1/2]^2\times[0,M]$ with steps
$1/(2T),1/(2T),1/H$, where $T=800$, $H=2000$ and $F=MH=80$.
At node $(i,j,f)$ use
$$
 X=\sqrt{(i-1)_+/T},\qquad Y=\sqrt{(j-1)_+/T},
 \qquad m'\le M-(f-1)_+/H .
$$
Use the lower-rounded radii in §4. Denote the minimum live upper
from (3)–(5) by $U$. Require the directed increments from each
predecessor to be at least
$$
    w_A U/(2T),\quad w_B U/(2T),\quad -(1-M-U)_+/H
$$
in their respective directions. Set the potential to zero at
the origin and use the largest rounded predecessor requirement
at each successive node. This defines one fixed potential,
independent of any input order. The checker reconstructs it and
verifies the inequalities and nonnegativity on the initial fill axis.

Along one actual insertion only its own coordinate moves. On each
cell crossed its potential slope is a convex combination of the
parallel grid slopes, including one-sided slopes on a boundary.
For each such grid edge the data at its upper endpoint underestimate
the post-insertion radii and overestimate remaining holes, because
of the one-step retreats in all coordinates. Therefore its $U$ bounds
the live fraction in the actual post-insertion graph. The signed
fill debit is valid since $1-d-\ell\ge(1-M-U)_+$. Integrating along
the segment covers precisely that event. Summing telescopes on one
chain of labelled graphs. No exchangeability of labels is required.
The initial value at $M-d$ is nonnegative and the final corner
bounds the terminal value even if finite internal radii stop short,
by the nonnegative internal increments. This proves
$W(w_A,w_B)\le\Phi_{T,T,F}$. The one-step retreats are already paid
inside $\Phi$, so the additional window error is zero.

## 4. Rounding and interpolation

[potential.cpp](potential.cpp) uses integer units $S=10^6$. Radius
square roots and subtractive radical terms use floors, positive
radical terms use a floor plus one. Support endpoints are enclosed
outward, using the lower mass in complements, the upper mass in
added hole allowances and the upper active minus lower strong in
weak terms. All nonnegative divisions contributing upper bounds
use ceilings. In (5) the admissibility test uses the exact $C$.
Rounding both coefficients upwards is valid on $A'm_0+Cm_1$
before using the two separate bounds on $m_0$. Weights use
ceilings and the potential is in units $1/(2THS)$. All products
fit signed 64 bits. In the endpoint formulas the largest cubic
product is bounded by $4S^3$, and all potential increments have
magnitude below $4\cdot10^9$ since both weights are below $1.3$.
Each path uses at most $2T+F$ steps. The missing-predecessor
sentinel is only compared, never added.

The aspect calculation keeps the graph and every actual event fixed.
For any such history $W(t,1/t)$ is convex in $t>0$, since both
internal integrals are nonnegative and its fill term is constant.
Each endpoint estimate holds for those endpoint **weights** on
the very same normalized history because all other input assumptions
are shared across the interval. Thus use the chord in $t=a/(1-a)$.
On each closed interval of length $10^{-5}$ take the larger chord
value at its endpoints. Use the larger endpoint of $z=a(1-a)$ in
(2) and $h=.24013$ by monotonicity. No subinterval straddles $1/2$.
[verify.py](verify.py) uses exact fractions throughout and tests
all 17,190 subintervals. The largest upper rounded up to units
$10^{-12}$ is $.043685938143$. No further rounding term is needed.
The three example ceilings instead evaluate the chord at their
exact aspect and use their exact $h$ in (2).

## 5. Limits and small exceptional populations

For limiting cuts satisfying the exact conditions, the same
inequalities apply directly to the marked model of
[the graph limit reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
In a common atomless extension the original adjacency probabilities
have the prescribed cross-degree caps and zero triangle integral.
Hence no internal original has positive weight, by the common
neighborhood argument. At a fixed time the conditional probability
of a live edge times the two present-pair probabilities of a
witness vanishes almost everywhere. Indeed the forbidden triangle
event has zero measure and pair marks are conditionally independent.
The resulting degree constraints and counts in §2 hold by integration,
using supports of positive internal degree for active labels.
The three cumulative clocks are absolutely continuous because the
birth marginal is uniform. Their slopes are nonnegative. On grid
faces use tangential derivatives for components constant on a face
and the cell derivatives elsewhere, which suffices almost everywhere
for these monotone paths. The trilinear chain rule gives the same
integral bound. Thus the closed limiting assumptions suffice even for
finite sequences approaching a face from outside. Equivalently mark
the cut on the finite vertices and take a converging subsequence
along the score limsup, retaining cut labels and insertion and death
marks. There is no requirement that positive fractional cross density
be interpreted as a complete binary block.

More generally suppose deleting a vertex fraction at most $1/4000$
leaves a graph meeting one of the ranges after rescaling. All
triangle-free edges incident to deleted vertices are allowed.
If the retained fraction is $c$, the deleted comparisons cost at most
$(1-c^4)/12$. Indeed on four labels there are at most two credits
from disjoint edge-event pairs. Otherwise each perfect matching
contains a selected original, and the three selected originals
intersect pairwise. They form a star by triangle-freeness. The first
leaf pair to be inserted kills both incident spokes, ruling out
three successes. On three labels the third insertion closes the
triangle and only the second can credit a different edge. On two
labels there is only one self credit. Consequently the exact
count upper is $[T(n)-T(cn)]/n^4$ with
$T(v)=2\binom v4+\binom v3+\binom v2$, at most $(1-c^4)/12$
since $v^4-12T(v)$ has nonnegative forward difference on nonnegative
integers. Projecting to retained labels only removes witnesses.
Therefore the limiting score is at most
$$
 c^4(.043686)+(1-c^4)/12 \le .043725632469 < B_0-.0000016 .
$$
In a finite graph add $c^2 h_{\rm core}/(2n^2)\le1/(8n^2)$.
The cut and cap requirements apply to the retained graph. They
are sufficient conditions, not a conclusion for every focused input.

## Reproduction

Copy just this directory to a fresh location. With Python 3.10+
and a C++17 compiler named c++, run

~~~sh
python3 -BS verify.py > actual.log
diff -u replay.log actual.log
~~~

There is no external input to the computation. [The output](replay.log)
includes all nine endpoint potentials, the six interval maxima,
the exceptional-population ceiling and the three example checks.
These are rational and integer checks of the indicated implications.
The reductions are analytical and have no proof-assistant status.
