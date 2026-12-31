# M28 supplement · Global E6 cell 5 is closed for all suffixes

**Theorem (CLOSED-ROW, CLOSED-ALL).** In the [original global
ledger](../../e6-chain/ledger.csv), take ID 5, indices
$(5,10,6,0,1,0,0)$, retaining the [full canonical
conditions](../../e6-final/domain/README.md). In particular
$$
 x\in[5/16,3/8],\quad y=1-x,\quad h\in[3/16,7/32],\quad
 \sigma\in[10^{-3704},1/128],\quad D\in[1/32,1/16],\quad
 P_{\rm chart}=\kappa_{\rm chart}=0 .
$$
For **every** admissible chronological suffix the limiting designated
score satisfies
$$
 V_W\le .043726918193 < .043727 < B_- .
$$
Here the envelope is over histories with the indicated prefix data
carried on a common pullback. The separation from $B_*$ exceeds
$.000000376028$. No attainment or stationarity at $C$ is assumed.
This upgrades one of the [thirteen maximizer exclusions](INDEPENDENT_PRICING.md).
It counts once in each applicable ledger.

### An order bound that prices the modified density

The [low-density theorem](../round-4/DEGREE_HISTORY.md) covers
$h\le.2$ with ceiling .043726. For the rest, the fixed maximum-degree
pivot has independent neighborhood of mass $p\ge2h\ge.4$, hence
$p=y$. Write $c=1-p$, $X=pc-D$ for crossing mass and $I=h-X$ for
internal mass. Use $0\le I\le cD$, so $h\le pc-pD$. These are
conditions on the original pivot, irrespective of subsequent orders.

Denote by $q_j$ the four-distinct-label credit with $j$ labels in the
neighborhood as in [independent pricing §1](INDEPENDENT_PRICING.md).
Give these vertices weight $w=1-t$ with $0<t<1$ and every other
vertex weight one. This induces density
$$
 h'=(h-tX)/(1-tp)^2 .
$$
Let $A$ be any universal designated upper for this **new** density.
Then $(1-tp)^4 A\ge\sum w^j q_j$. To see this, sample vertices
independently from the reweighted law on one fixed marked history.
All old triple inequalities still hold and strict disjoint comparisons
survive. Original edge density tends to $h'$ by disjoint-sample
independence. The score bound at the limiting density applies by
marked compactness. One can first raise all original death tags to
at least the end of the prefix without losing credits. In particular
$q_1\ge XI$, $q_0\ge I^2/2$, $q_4=0$. Expanding around $w^2 q$ gives
$$
 q\le A\,\frac{(1-tp)^4}{w^2}+
 t\left(J-\frac{hI}{w}-\frac{t I^2}{2w^2}\right).             \tag{1}
$$
Here $J$ need only dominate $q_3$. This retains the full two-internal
prefix term. No prefix incidence is also subtracted from $J$.

Use the following specialization of [the two-moment argument
§§2–3](INDEPENDENT_PRICING.md), with $s=1/128$:
$$
 \begin{split}
 R&=(c+\sqrt{c^2-4I})/2,\qquad L=h(h-pc)+ps,\\
 Z_+&=\min(L/(p-R),s-(c-R)X),\\
 J&=p^2 X/2-[p(X-I)-Z_+]_+^2/(3X).
 \end{split}                                                   \tag{2}
$$
In detail, $R$ bounds each pivot-side degree by the independent-set
bound in the outside induced graph. Writing $d,g$ for crossing and
internal degrees outside, weighted Mantel gives
$(p-R)\int d(p-d-g)\le L$. Disjoint neighborhoods on internal
edges give $\int dg\le pI$, $\int g^2\le cI$, whence
$Q\le(p+R)X+I-\int d(p-d-g)$. These give the two upper bounds
for the same nonnegative integral. Thus $L,Z_+\ge0$ are necessary.
Also $\int d^2\ge p(X-I)-Z_+$, hence the indicated lower on
$\int d^3$ by Cauchy. Counting activations inside each actual
neighborhood gives (2) for $q_3$ without permuting its history.
The denominator $X$ is positive even using $p=11/16,D=1/16$.

### Exact ceiling on the new graph

One can always use $A=.044978$ by [Levels](../../e6-chain/levels/README.md).
For $h'\in[.223,.229]$ use the stronger consecutive closed intervals
of width .0002 in [the receipt](certificates/row5_all.log).
These are the [Round IV degree-history construction](../round-4/FOCUSED_HISTORY.md)
with $n=24000$ and only $\sigma'\ge0$. No defect bound from the
original graph is transported. In this range all switch thresholds
are zero. The late-row price uses only the first .03 in reverse
survival rank. Its slope conditions, $1/3$ lower reference,
monotonicity, directed reciprocal sums and quadratic maximization
are recalculated by the imported proof code. In particular the
assumptions in that proof concern the actual reference inequalities
and hold on each new density interval, independently of the old
Focus range. The extra variance floor in Levels uses
$V'\le h'_- -4(h'_-)^2$, valid since $h'>1/8$. The continuous
density comparison applies also at a shared endpoint, by the chord
bound or vanishing extension of the slab. The receipt checks that
the 30 rounded upper bounds increase, so the last intersected
slab suffices when the **entire** reweighted interval lies inside.
On a shared right endpoint one may use the earlier closed slab.

### Rational coverage and audit

[The verifier](row5_all.py) starts with the closed box on $p,h,D$
above after the low-density step. For every box tighten $h_+$ and
$D_+$ using $h\le pc-pD$ and the decreasing function $p(1-p)$.
Use interval bounds $[x,X_+]$ for crossing and $[i,I_+]$ for
internal mass. Reject inconsistent intervals or $4i>c_+^2$.
For (2) upper-bound $R$ at $(c_+,i)$ by integer square root plus
one unit at scale $10^{12}$. Bound $L$ at $(h_+,p_+)$ since both
partial derivatives there and throughout the domain are positive.
Use $c-R=I/R\ge i/R_+$ in the other term, so there is no
subtraction of nearly equal rounded roots. Reject a negative upper
on either $L$ or $Z_+$. In $J$ use $p_+^2X_+/2$, subtracting the
square of $[p_-(x-I_+)-Z_{\rm upper}]_+$ divided by $3X_+$.
A negative $x-I_+$ gives zero in this last lower bound.

At each rational $t$ used by the verifier, enclose $h'$ by using
$h_--tX_+$ and $h_+-tx$ in the numerator, and $p_-,p_+$ respectively
in the denominator. Use $p_-,h_-,i$ for the positive multiplier
and the two subtractions in (1). Each comparison is a sufficient
bound for the full cell, with no need for a common $t$ across cells.
A failed price leads to two closed midpoint children along the largest
of the $p$, fourfold $h$, and $D$ widths. A depth failure aborts.
No tolerance-based success is permitted.

[All leaves](certificates/row5_leaves.csv) include their exact
intervals and either a structural contradiction or a multiplier,
density price and rational score ceiling. The tree has 1,161 leaves,
of which 1,060 are score leaves. The two zero error columns mean all
rounding is inside the ceilings and no time windows are substituted.
The positive lower threshold on $\sigma$ remains an exact ledger
condition. Only its upper bound is needed by (2). This proves the
assertion for the entire row, independently of whether each projected
leaf admits a realization.
