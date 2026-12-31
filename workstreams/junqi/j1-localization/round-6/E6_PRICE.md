# H33 · A linear degree price from the total exterior budget

For triangle-free designated prefixes of unordered density $h$ and
**every** chronological suffix,
$$
 .2001\le h\le 13/64
 \quad\Longrightarrow\quad q_n-h/(2n^2)\le .043724628782547177 .
$$
Here $q_n$ counts inclusive lifetime in final-graph vertex units
$n^{-4}$. The limiting designated envelope satisfies the same bound.
Together with [Round IV](../round-4/DEGREE_HISTORY.md), this gives
$.043726$ on the full range $h\le13/64$. No stationarity or total
Betti reduction enters. The certificate is [short standalone
Python](verify_e6_price.py), using integer and rational arithmetic.

Applying the same proof with $N=12000$ on a further 19 consecutive
closed slabs from $13/64$ to $1/4$ yields the global all-order bound
$C\le .044831038869781378$. The two ranges cover every possible
density by Mantel and the earlier low-density comparison.

The new step prices one and the same exterior surplus twice with
**complementary coefficients**. This permits a linear, positive
slope in the actual smaller degree of a surviving original. Later
in reverse rank we can repay this slope by the ordinary logarithmic
supports, keeping the identities of the edges.

## Snapshot theorem

Use vertex units $1/n$ and edge units $1/n^2$. Let $J$ be the
current graph, $y$ its normalized degree, $\mu=1-\int y$, and
$z=\min(1/2,1-\max y)$. Put $P=1-z$. Mark any mass $L$ of
nontriangular edges, allowing fractional weights at most one.
On each mark let $w$ be the smaller of the **current** endpoint degrees.
For $H=\sqrt L\in[.005,.225]$, the following price holds:
$$
 \mu\ \ge\ H B(H)+\frac{p(H)}{H}\int_{\rm marks}w.                  \tag{1}
$$
At $H=k/200$, $1\le k\le45$, take $B$ and $p$ from the first 45
pairs in INPUT divided by $10^4$ and $10^3$ respectively. Interpolate
$B$ and $Hp$ affinely in $H$. Outside this interval we make no claim
for (1).

Take $\lambda=11/20$, $\eta=1-\lambda$. A vertex has budget $P-y$.
When $z<1/2$, the omitted set of a maximum-degree vertex, including
that vertex, is a cover of all marks. Call the labels there inner,
the others outer. Let $U$ be the total budget at outer vertices.
An inner label of degree $t$ has internal marked degree $d$ and
crossing marked degree $u$. Use $(P-t)/z$ per internal incidence
and distribute the remaining $(P-t)(1-d/z)$ equally over its crossing
marks. At each outer label of omission $s$ with marked degree $g>0$
pay $\lambda(s-z)/g$ on its marked incidences. Spread the other
$\eta U$ uniformly over **all** marks, including internal ones.
These expenses sum to at most $\mu-z$. Finally spread $z$ uniformly
over all marks. We check the price paid on a single mark multiplied
by $H$.

Internal marks receive at least $z/H+H(1-2z)/z\ge 2-2H$, as
their endpoint degrees sum to at most one. For crossings with $t\le z$,
the inner incidence alone receives at least $(P-t)/t$ before scaling,
using $u\le t-d$. This again suffices with $z/H$. The table checks
$2-2H\ge B+p/2$ by monotonicity on each interval. The same comparison
works if $z=1/2$, since $\mu\ge1/2$ and $1/(2H)\ge2-2H$.

On a crossing mark with $t>z$, all $u$ marked neighbors outside have
omission at least $t$, so
$$
 U\ge u(t-z).
$$
This is a lower bound on the same global quantity in the uniform
payment on each mark. It is **not** a sum of claims on $U$.
Also $g\le z-d$, as the outside endpoint's marked neighbors
are inner and avoid all internal marked neighbors of this inner
endpoint. The disjointness argument applies to the supports and
therefore to arbitrary fractional weights. Put $v=z/H$, $r=1-d/z>0$.
The scaled receipt is at least
$$
 v+\lambda\frac{t-z}{v r}
 +\frac{H(1-z-t)r}{u}+\eta\frac{(t-z)u}{H}.                       \tag{2}
$$
We need (2) at least $B+p\min(t,1-t)$ since the outer degree is at
most $1-t$. For $t\ge1/2$, drop the bound $u\le t-d$. Both sides
are affine at fixed $v,H,r,u$ through $t=P$. For $t\le1/2$, use
the feasible interval $[\max(z,u+d),1/2]$. Hence four endpoint
checks suffice.

* At $t=z$, where used, $u\le z-d$ gives the preceding small-degree
  bound. At $t=P$, use $r\le1$ and AM–GM. It suffices that
  $2\sqrt{\lambda(1-Hp)}-2\lambda H\ge B$.
  The left side is concave between knots and the inequality is
  checked there by squaring.
* At $t=1/2$, put $x=1/2-Hv$. Two terms in (2) give at least
  $2x\sqrt{\eta r}$. The minimum of
  $\lambda/(v r)+2\sqrt{\eta r}$ over $0<r\le1$ equals
  $\lambda/v+2\sqrt\eta$ up to $v_0=\lambda/\sqrt\eta$,
  and $3(\lambda\eta/v)^{1/3}$ thereafter. In the latter range
  $v+3x(\lambda\eta/v)^{1/3}$ has derivative
  $1-2H(\lambda\eta/v)^{1/3}-(\lambda\eta/v)^{1/3}/(2v)>0$
  by the rational check at $.225,v_0$. Thus the first range
  and AM–GM yield the sufficient test
  $$
   \sqrt{2\lambda(1-2H\sqrt\eta)}+\sqrt\eta-\lambda H
      \ge B+p/2.                                                  \tag{3}
  $$
  The left side is concave. On a knot interval $[a,b]$,
  $p=A+C/H$, $C=(p(a)-p(b))ab/(b-a)\ge0$. The convex $p/2$
  is therefore bounded above by its chord on each eighth, so it
  suffices to check both endpoints. The checker does this,
  enclosing $\sqrt\eta$ by $.67082039,.67082040$ and flooring the
  remaining radical at scale $10^{13}$.
* At $t=u+d\le1/2$, put $j=(t-z)/u\in[0,1)$.
  Subtracting $pt$ in (2) gives
  $$
   v(1-Hp)+\frac{(1-j)(1-ju)}{v}
    +H\left(\frac{\lambda j}{1-j}-2(1-j)\right)
    +j(\eta u^2/H-pu).                                           \tag{4}
  $$
  At fixed $j,v,u/H$ this is affine between knots. The actual
  $u\le1/2$ and the ratio of consecutive knots is at most two,
  so at the bounding knots $0\le u\le1$. We verify (4) at every
  knot over the **whole** unit square in $j,u$, independently of
  the original feasibility constraints. By AM–GM on the first
  two terms, with
  $$
    R=B(1-j)-H\lambda j+2H(1-j)^2
           +j(1-j)(pu-\eta u^2/H)
  $$
  it suffices that $R\le0$ or
  $4(1-Hp)(1-j)^3(1-ju)-R^2\ge0$. Both polynomials have bidegree
  at most $(4,4)$. A monomial $j^i u^k$ has Bernstein coefficient
  $\binom ri\binom sk/(\binom4i\binom4k)$ at $(r,s)$.
  After clearing positive denominators we bisect the square by
  alternating axes. Each de Casteljau split uses sums at adjacent
  coefficients, with powers of two restoring a common scale.
  A leaf passes only if **all** coefficients of one polynomial
  have the required weak sign, valid on its entire closed rectangle
  by the nonnegative partition of unity. A depth failure aborts.
  All 4,624 leaves are checked in the [receipt](certificates/e6_price.log).

This proves (1). The program also checks a harmless virtual first
interval in (3), using constant $p$ there. In the actual score we
pay zero on rows reaching below $.005$.

## Chronology and directed history arithmetic

Keep the order, all colors, inserted pairs, activations and witnesses
as in [Levels §§1–2](../../e6-chain/levels/README.md). Rank the
originals by decreasing last live slot, breaking ties once. At rank
$l$ let $J(l)$ be that post-slot graph. With $\mu(l)$ as above,
$$
 q_n-h/(2n^2)=h(1-h)/2-\tfrac12\int_0^h\mu(l)\,dl.                \tag{5}
$$
Indeed this counts last slots minus the sum of the preceding birth
slots. Every earlier rank is live at that graph. Along each original
pair its current smaller degree is nonincreasing as $l$ increases.

Take $N$ equal bins. At $l\in(ih/N,(i+1)h/N]$ mark only the first
$i$ columns, each of rank length $h/N$. Write $L_i=ih/N$. For
$0<i\le m$ with $\sqrt{ih_+/N}\le.225$, using the largest such $m$,
take (1) in the weaker form $\mu\ge b_i+\int k_i w$ where $b_i$
bounds $HB$ below at $h_-$ and $k_i$ bounds $p/H$ below at $h_+$.
Both are zero when the lower radical rounded down falls below $.005$.
These substitutions use the verified increase of $B$ and decrease of
$p$ (also between knots by affine interpolation of $Hp$).
Use scale $S=10^{13}$, floor the lower radical and ceil the upper
one by integer square root plus one, clipping only at the known top.
Interpolate the integer knot numerators and floor $Sb_i,Sk_i$.
At $i=0$ use zero.

For $i>m$ use the ordinary $F_z(w)=(1-z)/w+w/z-2$ bound of
[the edge price](../../e6-chain/EDGE_PRICE.md). For nondecreasing
references $Z_i\in(0,1/2]$ define
$$
 a_j^2=\frac{\sum_{i\ge j,\ i>m}(1-Z_i)}
 {\sum_{i\ge j,\ i>m}1/Z_i+\sum_{j\le i\le m}k_i}.
$$
Every $a_j\ge2/7$, verified below. This suffices for the ordinary
logarithmic support of [Levels §4](../../e6-chain/levels/README.md)
with unit coefficient. The ordinary tangent at $(\log a_j,Z_i)$
has log slope $a_j/Z_i-(1-Z_i)/a_j$, plus the support remainder
$(z-Z_i)^2/(16Z_i)$. On the new rows use
$k_i w\ge k_i a_j(1+\log w-\log a_j)$. The log slopes sum to
zero down each column and can only go from nonnegative to nonpositive
since $Z_i(1-Z_i)$ is nondecreasing. Thus their sum against the
**same pair's** log degrees is nonnegative. Integration over each
rank column and bin position justifies dropping these terms without
changing labels across windows or exchanging the two clocks.

In bounds(), $Z_i$ are chosen by eight fixed iterations. Only their
last values are used, checking range and monotonicity. For each column
the numerator of $a_j^2$ is exact at scale $S$. The denominator is
rounded down termwise with error at most $(N-j)/S$. Integer square
roots give lower references $a_j^-$ and a check encloses $a_j$ above
by $a_j^+=a_j^-+2/S$. For a row put $A=\sum_{j\le i}a_j^-$ and
$E=\sum_{j\le i}1/a_j^+$, the latter floored termwise. The new
rows contribute at least $b_i+(h/N)k_i A$. On ordinary rows the
linearized lower after dropping log terms is
$$
 z+\frac hN\left[\frac{2A}{Z_i}+E-2i-
        z\left(\frac{\sum_{j\le i}a_j^+}{Z_i^2}+E\right)
       +\frac{i(z-Z_i)^2}{16Z_i}\right].
$$
Use the same lower $E$ on both terms since its net coefficient
is nonnegative. The intercept is rounded down, the magnitude of
the negative slope up. Lower-bound the minimum over $0\le z\le1/2$
by the larger of dropping the square and completing it over the real
line, rounding both down. The true relaxed minimum is concave in
$h$ since the expression at fixed $z$ is affine. Thus the chord of
the two endpoint lower sums divided by $N$ bounds the mean omission
below on the slab. Formula (5) reduces to a rational quadratic tested
at both ends and the clipped critical point for a concave maximum.
Ceilings round up to $10^{-18}$, with all grid and rounding costs
already included. The receipt gives $N,m$, least lower reference
in scale $S$, both integer lower sums in units $1/(N^2 S10^6)$
and the ceiling.

The finite inequalities hold on closed density intervals. For
sequences approaching a boundary of the asserted **union**, extend
by choosing a vanishing fraction of additional isolated labels to
approach an upper density endpoint from below (or simply apply the
continuous proof). To clarify this transfer, at the upper endpoint
one may keep all old slots and append the remaining pairs last, so
the normalized score loses at most the fourth-power rescaling.
At the lower endpoint the preceding low-density theorem covers
approach from below. For a marked law, use [marked
sampling](../round-5/INDEPENDENT_PRICING.md#4-limits-and-dependencies)
with the same original pair labels, retaining any strict successes.
The old union below $.2001$ and the new continuous certificate thus
bound all designated histories at the limiting density. For the
sharper new ceiling exactly at $.2001$, the first slab proof extends
by continuity from just below it. Indeed the first active row lies
at a strictly positive distance from $.005$ by checking $i h_-/N
\ne .005^2$ with the stated grid. Its constants need only be reduced
by $o(1)$, since $0<w\le1$ and all row counts are fixed. There is
no need to change the ordinary supports or column slopes.

## Joint defect corollary

The same new price gives $q\le .043726$ if $\sigma\ge.037$.
The low-density result above covers $h\le13/64$.
For $h\ge.205$, $\sigma\le h-4h^2<.037$. Split the intervening
closed range at $.2036,.204,.2044,.2048$. Use $N=10000$ and one
additional cover floor on the ordinary rows. Since the original
degree integral over a cover of size $z$ is at least $L_i$,
centered Cauchy gives $L_i\le2hz+\sqrt{V z(1-z)}$ with
$V=h-4h^2-\sigma$. Thus one may use
$$
 z\ge i/(2N)-\sqrt{h_--4h_-^2-.037}/(4h_-).
$$
When $z=1/2$ this is immediate. Floor each summand separately,
using an upward integer square root on the negative term. Clip at
zero and restrict the linear minimum to this floor and $1/2$.
Use it also in choosing the references. Nothing changes in the
chronological sum. The last five slabs of the receipt have maximum
$.043715645557414651$. Limits at the defect boundary follow by
vanishing perturbation of the cover floor with $N$ fixed.
