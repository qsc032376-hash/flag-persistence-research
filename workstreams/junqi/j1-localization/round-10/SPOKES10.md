# H50 · Pricing exterior spokes against an incomplete rectangle

Assume $J+Z_+\le ez$ in [the completion proof](COMPLETION10.md).
Use [the inverse clocks](CLOCK10.md). We prove (4) with the
slightly enlarged $\epsilon=.00001001$.

## A common upper price for contact savings

Fix a typical exterior root $l$. On $D/z\le s\le1$ use $t=zs-D$
and put
$$
 g=|\{i\in A:p'_{li}>t\}|,\qquad k=|\{j\in B:p'_{lj}>t\}|.
$$
These whole masses are nonincreasing and their sets nested.
The live rectangle edges (mass $\ell=z(1-s)$) are covered
by the withheld rows and columns by the triangle inequalities
on prices. The contribution to $K_B-K_l$ is the integral of
$\beta-g-k$ against $z\,ds$ plus at most $bD$ on the padded
interval.

For $.20\le s\le.85$ with $g\le.42$ we claim
$$
                 k\ge b(1-s)-.0022-36 B'.                    \tag{10}
$$
The active columns have fraction at least $y_s$ and contain
at most $\epsilon z$ live mass. Outside them the width is at
most $\beta+B'\le b(1-s)+.0001 b+B'$ by the early order bound.
Write $j\le k$ for the withheld inactive width and $W$ for
the width bound. The expression $uj+g(W-j)_+$ increases
with $j$ since $u\ge g$, even when some withheld columns are
active. Hence
$$
 z(1-s)\le uk+g[b(1-s)+.0001 b+B'-k]_++\epsilon z .
$$
For positive bracket solve using $u-g\ge.012$. Otherwise the
inequality gives $k\ge b(1-s)-b\epsilon$ directly. This proves
(10). On any interval of length $.005$ in this regime there
is a point with $k\ge b(1-s)-.0024$, by the integral bound
on $B'$ after (8).

If $g(.20)>.42$, let $s_0$ be the last such level (supremum).
For $s_0\ge.83$ already $K_l/z\ge.42(.83-\epsilon)>.345$.
Otherwise pick the good point $s'$ in $(s_0,s_0+.005)$,
use monotonicity of $k$ up to $s'$ and integrate (10) from
$s'$ to $.85$. This gives
$$
 K_l/z\ge .42s_0+b[.85-.85^2/2-(s_0+.005)^2/2]-.0024-\epsilon
          >.345.
$$
The error covers $.0024s'+.0022(.85-s')+36e/.05$
and the missing initial interval has cost at most $\epsilon$
separately. The lower bound is concave in $s_0$, so check its
two ends. As $K_B<.291z$, this saving is negative enough
to pay $R_l^*+.001|N_l\cap B|$. Indeed the root has original
degree into $A$ at most $u-.42$ and total core degree at most
$.05$ (if both sides are met, both degrees obey the small
omission caps). Use $.054z>(.256+.001)\cdot.05$.
No further budget goes to these roots.

Otherwise (10) applies throughout. The good points just
after $.20,.70$ imply $k\ge b-.12$ through $.20$ and
$k>b-u$ through $.70$. Thus up to $.70$,
$$
        \ell\le uk+g(b-k)\le u(k+g),\qquad
        \beta-\ell/u=\beta X\le b X(.85).
$$
Thus savings density up to $.70$ is at most $bX(.85)$.

After $.70$ apply (7) on fractions $\min(x_s,X),\min(y_s,Y)$.
The two selected parts together contain at most
$R=2\sqrt{2\epsilon z M(t)}$ live mass by the geometric mean
bound. The remaining rows and columns have widths
$\alpha+A',\beta+B'$, so
$$
  g+k\ge\frac{\ell-R}{\max(\alpha+A',\beta+B')}.
$$
For $\ell>0$ the denominator is at least $\sqrt\ell$. At
zero delays $\ell/\max(\alpha,\beta)=\min(\alpha,\beta)$
and increasing the denominator decreases the quotient with
slope of magnitude at most one. Hence
$$
       \beta-g-k\le M_0+R/\sqrt\ell .
$$
Since $t\ge.69z$, $M(t)\le\mathcal F/(.69z)$. Integrating
$R/\sqrt\ell$ against $z\,ds$ over the late range costs at
most $3\sqrt{\epsilon\mathcal F}$, using
$\int_{.70}^1 (1-s)^{-1/2}\,ds=2\sqrt{.30}$. The very last
level is null. Call the nonnegative early and late upper
bounds together $L(s)$.

## Spoke charges by convex splitting at a single level

Let $d(t)=|\{i\in N_l\cap A:v_{li}>t\}|$. For every such
live spoke and every cheap column ($p'_{lj}\le t$), the
intervening core pair must be a hole with $p'>t$. Thus
$d(t)(b-k)\le M(t)$. Use weight $\theta=d(t)/.20$ of
the bound $\beta-g-k\le-bY+(b-k)$. Here
$Y\ge.84s-X(.85)$, by the early order estimate for $s\le.85$
and monotonicity thereafter. In particular the weighted
negative term integrated against $dt=z\,ds$ pays
$$
    \frac{.84 b z}{2\cdot.20}
        \int_{N_l\cap A}(v_{li}/z)^2\,di
        \ge .256\int_{N_l\cap A}(v_{li}/z)^2\,di ,
$$
using $\int_0^v(t+D)\,dt\ge v^2/2$.
The error from $b-k$ costs at most $5\mathcal F$ per root.
The error from $X(.85)$ costs at most $bz X(.85)$
**together with** the early part of $L$, since their two
weights sum to at most one.

Write $d_B=|N_l\cap B|$. If $d_B>0$, a.e. such spoke has
$v_{lj}\le.20z$. Otherwise at $s=.20$ almost every original
row neighbor of a positive-measure set of live columns
would have to be withheld, giving $g\ge(1-\epsilon)u>.42$
by Fubini. Also on $0<t<.15d_B$, where $s<.20$, the
original core pairs between cheap rows and these $d_B$
columns must have $v\le t$. Their mass is at least
$[(1-\epsilon)u-g]d_B$ and at most $t$.
As $k\ge b-.12$, this implies $\beta-g-k\le-.16$.
Use weight $1/2$ of this estimate on that interval only.
It pays $.012d_B>(.256\cdot.20^2+.001)d_B$. When
$d_B>0$ we have $\theta\le u\epsilon/.20<1/2$, since
triangle-freeness forbids the rectangle of original neighbors
of the root. Thus the weights are feasible even for mixed
attachment. Give all remaining weight to $L$.

## Sharing the fill reserve

Integrating these bounds over exterior roots gives at most
$$
 ebD+ebzX(.85)+ez\int_{s>.70} M_0\,ds
              +5e\mathcal F+3e\sqrt{\epsilon\mathcal F}
$$
for the left side of (4). In particular the coefficient
of the linear fill cost is $5e$, independent of the number
or overlap of root types. The square-root term is bounded by
$.1\mathcal F+22.5\epsilon e^2$. Use $22.5\epsilon<.0004$,
$5e+.1<.2$ and (9) to finish. All comparisons apply to the
same compressed prices. No independence or conditional
resampling of contacts has been used.
