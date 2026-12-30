# H14 · Close to equality in the lower prescribed-edit bound

Write $a=\alpha_*$, $b=1-a$, $s=D_*$, $s_0=h+ab-4ah$ and
$$
 R=\min_{\lambda\ge0} R_\lambda=V-\frac{(s_0-s)_+^2}{4ab},
 \qquad V=h-\sigma-4h^2 ,
$$
using the [degree residual](TILT.md). Work throughout with
$h_-=.24007\le h\le h_+=.24013$ and
$.007576368\le\sigma\le.007636368$. These conclusions use distinct
inputs.

* In [Focus 3](../../e6-final/domain/README.md), necessarily
  $R>10^{-5}$. This structural exclusion requires no order bound.
* For $R\le2\cdot10^{-8}$, the designated envelope satisfies
  $V_W\le.043724$. This implication uses the following score input
  only on the retained graph. For smaller mass in $[.4559,.4582]$,
  respective weighted relative omission caps $.205,.055$ and
  relative mean omission in $[.0314,.0336]$, we use the [three-clock all-order
  upper](THREE_CLOCK.md) $.04368$ for bipartite original graphs.
  Both Focus 1 and Focus 2 meet the stated residual strip.

## Variance left after using the target cut

Use the finite equal-block graphon, then pass to limits. Prescribed
edit, density and variance are continuous in cut distance as in
[TILT](TILT.md). Take a minimum-discrepancy target set $A$ of mass
$a$. It exists by compactness of the finite vector of memberships,
and all but one vertex can have integral membership. Indeed the
crossing expression is affine plus a nonpositive sum of multiples
of products of memberships on adjacent vertices. Along an opposite
shift of two fractional memberships it is convex, so an endpoint
is at least as good. Iterate. We can discard the one split vertex
in the subsequent deletion argument at vanishing cost.

In either strip $R<V$ since $V\ge.0018439644$. Thus the minimizing
$\lambda=(s_0-s)/(2ab)$ is positive and $\lambda^2ab=V-R$.
Let $d=2h-\lambda a$, $u=2h+\lambda b$ and
$Y=f-d-\lambda1_A$. We have $\int Y=0$ and
$$
 J=\int_A Y\ge0,\qquad \int Y^2=R-2\lambda J .
$$
Indeed $\int_A f$ is at least the crossing mass $(h+ab-s)/2$.
In particular $J\le R/(2\lambda)$ and on any set of mass $v$,
the integral of $Y$ has absolute value at most
$\sqrt{v(1-v)R}$ by centering its indicator.
Throughout use $a\in[a_-,a_+]=[.43258404247009,.43258404247010]$
from the [split certificate](../../effective-local-radius/curvature_certificate.json).
For convergent finite sequences with closed limiting inputs all
subsequent estimates allow $o(1)$, with strict slack in each
application of a threshold.

## A structural obstruction on row 3

If $R\le10^{-5}$ then $.0864<\lambda<.08935$ by squaring at
adverse endpoints, giving $.5291<u<.531$. Let $N$ be the
canonical maximum-degree neighborhood of mass $p$. Since the
mean degree on $A$ is at least $u$, $p\ge u$. On row 3,
$p\le17/32<b$ and $p>b/2$. Write $v=|A\cap N|$.
The projection of $1_N$ onto the two target classes takes values
$v/a,(p-v)/b$. The squared norm left after subtracting it is
$$
 p-v^2/a-(p-v)^2/b\le p-p^2/b+2v\le C+2v,\qquad C=.036.
$$
The last inequality uses $p\ge.5291$, $b\le1-a_-$ and
monotonicity for $p>b/2$. The integral against $Y$ of the
projection itself is at least $-J$. Hence
$$
 \int_N f\ge pd+\lambda v-J-\sqrt{R(C+2v)}
       \ge pd-J-\sqrt{RC},
$$
where concavity gives $\sqrt{C+2v}\le\sqrt C+v/\sqrt C$ and
$\lambda>\sqrt{R/C}$. The neighborhood is independent. Its
canonical hole mass is therefore at most
$$
 \begin{aligned}
 p(1-p)-\int_N f
 &\le u(1-u-d)+J+\sqrt{RC}\\
 &\le .531[1-4h_--.0864(1-2a_+)]+10^{-5}/(2\cdot.0864)+.0006
 <1/64 .
 \end{aligned}
$$
We used monotonicity of $p(1-p-d)$ for $p\ge u$. This contradicts
the closed lower face of Focus 3. The argument works with
the actual finite pivots even if no maximum degree is attained
by the limiting kernel.

## Extracting a retained rectangle on the smaller strip

For $R\le R_0=2\cdot10^{-8}$, one has
$\lambda_-=.08667<\lambda<.08935=\lambda_+$. Put
$$
 d_0=2h_--\lambda_+a_+,\quad d_1=2h_+-\lambda_-a_-,
 \quad U=2h_++\lambda_+(1-a_-),\quad T=.000142\ge\sqrt{R_0}.
$$
Delete vertices with $Y<-\tau$ for $\tau=.0085$. Their total
mass is at most $E=R_0/\tau^2=2/7225$, and their summed full degrees
are at most $\nu=EU$, because only the negative tail is removed.
Let $c\ge1-E$ be the retained mass. Every retained vertex has
induced degree at least $d-\tau-E>.4$ in whole-space units.
By the [shortest odd cycle argument](FOCUS_INTRINSIC.md) the
induced graph is bipartite. All surviving vertices of $A$ have
induced degree at least $u-\tau-E>.5$, so they are in the
smaller side of that bipartition, and there are some since $E<a$.

Write $y$ for the larger side's mass in whole-space units,
$x=1-y/c$ for the smaller side's normalized mass. The larger
side lies outside $A$. Its full degree sum is between $h-\nu$
and $h$, since the side is independent and the retained edges
alone contribute at least $h-\nu$. The same sum equals
$dy+\int_{\rm larger}Y$. Thus
$$
 \frac{h_+-\nu-T/2}{d_1}=y_0
 \le\frac{h-\nu-T/2}{d}\le y\le
 \frac{h+T/2}{d}\le y_1=\frac{h_-+T/2}{d_0}.
$$
Both ratios decrease with $h$ at fixed $\lambda,a$ because
$\lambda_-a_->2\nu+T$. Consequently
$$
 .4559<x_0=1-\frac{y_1}{1-E}\le x\le 1-y_0=x_1<.4582.
$$

The row omission cap on the smaller side is at most
$1-(d_0-\tau-E)/y_1<.205$. For the other side, keep the
dependence of $1-y$ on $d$. The retained degree as a fraction
of the smaller mass is at least
$$
 \frac{d-\tau-E}{1-y}
 \ge \frac{d_1^2}{d_1-h_-+\nu+T/2}-\frac{\tau+E}{x_0}
 >1-.055 .
$$
Indeed $y\ge(h_--\nu-T/2)/d$ and $d^2/(d-h_-+\nu+T/2)$
decreases on $[d_0,d_1]$, with $1-y\ge x\ge x_0$.
With $g(x)=x(1-x)$, the relative mean omission $\kappa$
satisfies
$$
 .0314<1-\frac{h_+}{(1-E)^2g(x_0)}
 \le\kappa\le1-\frac{h_--\nu}{g(x_1)}<.0336 .
$$
This proves the extraction independently of the score input.

Restrict the actual order to the retained vertices. All successful
comparisons wholly retained are still successful and the
[other four-label comparisons](../contacts/FOCUS.md) cost at most
$(1-c^4)/12$ up to vanishing errors. Applying the stated score
input gives the upper
$$
 (1-E)^4(.04368)+[1-(1-E)^4]/12<.043724 .
$$
This holds at the marked envelope by
[finite realization](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
Extraction takes no chronological liberties with the original order.

## Nonbipartite witnesses in the two score subregions

Let $H=.2401$, $l=.088$, $d'=2H-la_+$, $u'=d'+l$,
$y'=H/d'$ and $g=10^{-13}$. Set $(p,j)=(.535,10^{-8})$
on row 1 and $(u',0)$ on row 2. Use one column class of mass
$y'$ and three row classes with masses $j,a_+-j,1-a_+-y'-5g$
and respective degrees $p,u',d'$ to the columns. Make each
rectangle biregular, for example with a circular band of relative
width equal to the prescribed degree divided by $y'$. Add a
disjoint complete five-cycle blow-up of mass $g$ per class.
There are no further originals. These are binary, triangle-free,
nonbipartite prefixes. For exact finite realizations use a common
subdivision count on each nonempty class divisible by all relative
width denominators, joining consecutive subdivisions cyclically.
All class masses are rational and their subdivisions may then be
blown up proportionally. This preserves every stated degree.

Let $z$ denote the common column degree. The canonical crossing
mass is $pz$. At the target mass $a$ select the highest-degree
rows, giving crossing mass $au'+j(p-u')$, optimal by integrating
the largest degrees on mass $a$. Hence $s$ is exact. The
[checker](focus_tilt.py) computes $h,V,\sigma$ from the degree
law and verifies both strict chart memberships and
$R\le R_l<10^{-12}$. The calculation substitutes
$a_-$ in the positive deviation $(u'-2h)a$ subtracted in $R_l$
and uses $a_+(1-a_+)$ for the positive quadratic coefficient.
[Exact log](focus_tilt.log) includes the structural and conditional
score substitutions. The witnesses certify nonemptiness only.
