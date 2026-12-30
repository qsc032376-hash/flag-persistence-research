# M08 · Global row 66 and the 20 percent case of Focus 2

**Status.** Partial. In the [source ledger](../../e6-chain/ledger.csv)
global 66 is OPEN, indices $(7,8,7,0,0,0,0)$, with upper
$11244256319404501/250000000000000000$. No replacement row was
used. We retain both orientations of the [canonical pivot](../../e6-final/domain/README.md).
Write $p$ for the limiting maximum degree and fix its independent
neighborhood of mass $p$ along the approximating sequence. In this
note $a=\min(p,1-p)$, $b=1-a$, $z=ab$ and $D$ is the actual
cross-hole mass. The chart's two last coordinates are zero.
Here $\kappa=D/z$ refers only to a relative hole fraction.
The row conditions include
$$
 a\in[7/16,1/2],\quad b\in[1/2,9/16],\quad
 h\in[7/32,1/4],\quad \sigma\in[10^{-3704},1/128],
 \quad D\in[0,1/32].
$$
Retain all chart constraints, including $2h\le p$,
$0\le I=h+D-z\le\min(D/2,(1-p)D,(1-p)^2/4)$ and the degree
restrictions. A score bound proved on an overset also applies
on this intersection. Retain the pivot coloring by a common
pullback as in [FOCUS_JOINT](../refinement/FOCUS_JOINT.md),
even if the maximum degree in the limit is not attained.

## Global 66

In this row impose on the pivot cut the additional closed bounds
$$
 .467\le a\le .475,\qquad .030\le\kappa\le.0324,\qquad
 k,l\le.22,\qquad H_A(.07),H_B(.07)\le.003 .
$$
Here $k,l$ bound **relative** omission degrees on the two sides
and $H_\nu$ is the volume strictly above threshold, with all
normalizations as in [the profile theorem](CONSISTENT_CLOCKS.md).
The caps force $I=0$. For every suffix the upper is
$B_*-.000020$ by line three of that theorem. All window and
rounding errors are already included by continuous comparison.
The same proof works on any qualifying proper cut if the chart
conditions are separately retained on their original pivot.

One can test the two tail hypotheses by an alternative scalar
condition. With $I=0$ expand both degree squares to get
$$
 \sigma=D-z(b Q_A(0)+a Q_B(0)),\qquad
 b v_A+a v_B=(D-\sigma)/z-\kappa^2 .
 \tag{9}
$$
If the last quantity is at most $.0000295$ then (6) in
[the potential proof](MOMENT_POTENTIAL.md) gives both tails at most
$.003$, since
$$
 .0000295<.467\,\frac{.003(.07-.0324)^2}{.07-.003}.
$$
This only replaces the tail test. The individual caps remain.

For an explicit profile take $a=.469$, $\kappa=.031$ and
probability measures on the two sides. Make row group $.01$
fully adjacent. On a disjoint group $.011$ omit exactly the
same $.22$ fraction of columns. On all remaining rows use
constant omission probability
$w=(.031-.011\cdot .22)/(1-.01-.011)$.
Then $p=b$, $H_A(.07)=.011\cdot .22$, $H_B(.07)=0$,
$h=.241318791$, $D=.007720209$. Equation (9) gives
$\sigma=18172204706148675399/2447500000000000000000$.
This tests the nested tail bound with substantial individual
omissions. Dropping the tail test alone makes the numerical
comparison inconclusive, as shown by the fourth line of the
potential table.

## Focus 2

Keep the original row $a\in[15/32,1/2]$, $b\in[1/2,17/32]$,
$D\in[0,1/64]$, $.24007\le h\le.24013$ and
$.007576368\le\sigma\le.007636368$. Suppose simply that on
this pivot cut each relative omission degree is at most $.20$.
Then $I=0$ and $D=z-h$. By (9), since both second moments are
at most $.20\kappa$, one has $\sigma\ge.80D$. Thus
$$
 z\le .24013+.007636368/.80<.482(1-.482),
$$
so $a<.482$. Write $g(t)=t(1-t)$.

* For $a\le.474$, $1-.24013/g(15/32)\le\kappa
  \le1-.24007/g(.474)$, inside $[.0357,.0372]$.
* For $a\ge.474$, $1-.24013/g(.474)\le\kappa
  \le.007636368/(.80g(.474))$, inside $[.0368,.0384]$.

The first two lines of the theorem give $V_W\le B_*-.000017$
in this entire subcase, without requiring $p$ to be the larger
side. In particular a Focus 2 competitor would need some positive
mass above the 20 percent cap on at least one pivot side.

A witness outside both earlier [chart and residual tests](../refinement/FOCUS_JOINT.md)
uses $a=.469$, $h=.2401$, $m=.149$, $r=\kappa/m$. On a rectangle
of relative side fractions $r,r$ take omission probability $m/r$
and elsewhere take all cross pairs original. Then $0<m<r<1$,
$p=b=.531$ and $\sigma=D(1-m)=.007607089$.
One has $2ph-h+\sigma>.000048$.
For any prescribed small side of mass $\alpha_*$, the integral of
degrees on it is at most
$$
 T=b a(1-r)+a(.432585-a(1-r)).
$$
Indeed the fully adjacent rows have mass $a(1-r)<\alpha_*$
and every other degree is at most $a$. The original weight cut by
that side is at most $T$, so its discrepancy is at least
$h+g(\alpha_*)-2T$. Applying this to the true minimum $s$ gives
for the [previous residual](../refinement/FOCUS_TILT.md)
$$
 R\ge h-\sigma-4h^2-
 \frac{(T-2\cdot .432584 h)_+^2}{g(.432584)}>.0001 .
$$
This estimate uses only a one-sided bound on the minimum edit.
All witnesses can be realized as limits of finite bipartite
prefixes by fixing the group sizes up to rounding, retaining the
specified deterministic edges and independently sampling the
other cross pairs with their given probabilities. Hoeffding and
a union bound give uniform convergence of the normalized degrees.
A fully adjacent row realizes the pivot, and no degree exceeds
$b$ in the limit. Chart coordinates and moments therefore converge.
The certificates concern the limiting kernels, including a cap
attained exactly in the limit.

## Remaining scope

Outside these two tests retain all older bounds and any independent
new exclusions. For example the same missing rectangle construction
with $a=.45,\kappa=.027,m=.14$ gives a genuine row 66 input of
$h=96327/400000$, $\sigma=114939/20000000$ outside both tests.
This supplies no lower bound on the optimized score. In particular
the new comparison by itself leaves row 66 open, including the
case of a pivot with internal originals, and gives no whole-row
closure for Focus 2. A failed potential test is not a witness of
chronological realizability.
