# H56 · An integrated price for exterior contacts

Use the [notation of H56](COMPLETION11.md) with
$\epsilon=.02$ and assume $J+Z_+\le ez$. We prove
$$
 \int_E(K_B-K_l+R_l^*)+.001P_B
       \le ebD+.20J+.5Z_+ + .051\mathcal F
                     +(.00005+9e)e^2.                       \tag{8}
$$

## The common path

Use $s\in(0,1)$ and ideal radii $X,Y$ at
$w=z(X+Y-XY)=zs$. The radii after installing through
$D+p'\le zs$ are $x_s,y_s$, zero below $\kappa=D/z$.
Write $\alpha=u(1-X),\ \beta=b(1-Y)$,
$A'=u(X-x_s)_+,\ B'=b(Y-y_s)_+$. From
[the inverse clocks](../round-10/CLOCK10.md#inverting-the-clocks-exactly)
$$
 \alpha\beta=z(1-s),\qquad K_B=z\int_0^1\beta\,ds,\qquad
 Z_+=z\int_0^1
 \frac{u^2(X^2-x_s^2)_++b^2(Y^2-y_s^2)_+}{2}\,ds .
$$
Whenever $s\ge\kappa$ write $t=zs-D$, $\ell=H-t$,
$M(t)=|\{AB\text{ holes}:p'>t\}|$. Thus $dt=z\,ds$,
$\ell=\alpha\beta$, $\int M\,dt=\mathcal F$. All comparisons
below use the same sets installed through $t$.

At every path point with $Y\le y_0$ for $y_0=.75,.85$, the
earlier rows crossed the later column ranks $v\in[y_0,.87]$.
Those columns have priority at least $b^2v(1-v)$ even in
the enlarged comparator. Rows have priority at most $3u^2/16$.

Consequently the order loss satisfies
$$
 J\ge zX\int_{y_0}^{.87}[b^2v(1-v)-3u^2/16]\,dv ,
$$
with integral greater than $.00165,.00007$ respectively.
It follows that $X\le .00061,.015$ on those ranges.
For $Y\le .85$ the [splitting debit](COMPLETION11_CLOCK.md)
also gives $\int X\,dY\le C J/z$ with
$C=3/(.432^2\cdot.735^2)$. In particular
$$
 K_B/z=b\int(Y+X(1-Y))\,dY
 \le b(1/2+Ce+.15^2/2)<.291 .
$$
For $s\ge.20$, $Y\ge\min(.85,s-.015)$.
If $y_{.25}<.15$, the column term of $Z_+/z$ on
$[.20,.25]$ is at least
$.05b^2(.185^2-.15^2)/2>e$, impossible.
Hence
$$
 \int_{.27}^{.85} B'\,ds\le \frac{2e}{b(.255+.15)} .
$$
On $s\le.85$ one has $Y\le.85$. The substitution
$ds=(1-Y)dX+(1-X)dY$ and the splitting estimate give
$$
 \int_{0}^{.85} X(1-Y)\,ds
 \le (.00061^2+.25^2\cdot.015^2)/2 + Ce .
$$
Indeed bound the $dX$ contribution on the two sides of
$Y=.75$ separately. Thus for
$C_s=bX(1-Y)+B'$,
$$
                   35\int_{.27}^{.85}C_s\,ds<.00108 .        \tag{9}
$$
This is a single integrated error estimate, independent of
the omitted mass on any one set of vertices.

## Withheld sets and the early obstruction

For a typical exterior root $l$ at $s\ge\kappa$, take whole
withheld masses $g=|\{i\in A:p'_{li}>t\}|$ and
$k=|\{j\in B:p'_{lj}>t\}|$. Both sets decrease with $s$.
Every live core original is covered by their union by the
witness inequalities. We claim that on $.27\le s\le.85$
with $g\le.42$,
$$
                    k\ge b(1-s)-35 C_s .                    \tag{10}
$$

Let the active column fraction be $y_s+d$. Since $y_s\ge.15$,
the zero-fee strip bound in [the clock proof](COMPLETION11_CLOCK.md)
gives lives on active columns at most $u c b d$ with $c=.03$,
using $\epsilon(y_s+\epsilon)/(y_s-\epsilon)\le c$.
The inactive width is at most $W-bd$, where
$W=b(1-s)+C_s=\beta+B'$. Thus
$$
 u b(1-s)=\ell\le uW-u(1-c)bd,\qquad
 \ell\le gW+(u-g)k+(uc-g)bd .
$$
For the second estimate, use the withheld inactive columns
first and then the withheld rows intersected with the rest.
Replacing the withheld inactive width by $k$ increases this
upper bound since $u\ge g$. When $g\ge uc$, discard the
last term and use $g/(u-g)\le35$. When $g<uc$, use
$bd\le C_s/(1-c)$, giving coefficient $c/(1-c)<35$.
This proves (10) without a pointwise cap error on the strip.

If $g\le.42$ throughout $[j,j+\Delta]\subset[.27,.85]$,
then monotonicity and (9) give
$$
 k(j)\ge b(1-j)-[b\Delta/2+.00108/\Delta].
$$
The bracket is at most $.037$ for $\Delta=.045$ and
$.077$ for $\Delta=.015$.

**Large early row withholding.** Suppose $g(.27)>.42$.
Write $s_0=\sup\{s:g(s)>.42\}$. For $s_0\ge.835$ already
$K_l/z+b\kappa\ge .42(.835-\kappa)+b\kappa>.349$.
Otherwise apply the last estimate just to the right of
$s_0$, using $\Delta=.045$ if $s_0\le.805$ and $.015$
otherwise. At the endpoint $.805$ one may take the right
limit in the integrated bound over $(.805,.85)$. Call
the bracket upper $r$. Use the resulting lower bound
on $k$ back to $\kappa$ and integrate (10) from $s_0$ to
$.85$. This gives
$$
 K_l/z+b\kappa
 \ge .42s_0+b(.85-.85^2/2-s_0^2/2)-r s_0-.00108-.42\kappa
 >.349 .
$$
The last comparison uses both ends of both intervals, by
concavity. The backward extension lost at most $b\kappa$
because the plateau lower does not exceed $b$. Withheld
row mass implies original row neighbors of mass at most
$u-.42$. The total core degree at this root is at most
$.05$, by the two caps in the mixed case. Hence
$$
 K_B-K_l+R_l^*+.001|N_l\cap B|\le bD
$$
by $(.349-.291)z>(.278+.001)\cdot.05$.

**Small early row withholding.** Otherwise apply (10)
and the averaged lower at $.27,.65$. Thus $k\ge b-.191$
through $.27$ and $k>b-u$ through $.65$. Up to $.65$
one has $\ell\le uk+g(b-k)\le u(k+g)$, so the savings
density $\beta-g-k$ is at most
$\beta-\ell/u=\beta X\le bX(.85)$, with $X(.85)$ the
ideal row fraction at $s=.85$. The interval below
$\kappa$ costs at most $bD$ in total.

## The late price at a small-withholding root

For $s>.65$ apply [R10 (7)](../round-10/CLOCK10.md) to the
top $x'=\min(X,x_s)$ and $y'=\min(Y,y_s)$ fractions in
installed internal degree. Denote their live upper bounds
by $R_A,R_B$, so
$$
 R_A=\min\{\epsilon z x',(2/x'-1)M(t)\}
$$
with zero at $x'=0$, and similarly for columns.
The remaining rectangle has sides $\alpha+A',\beta+B'$.
Putting $m=\max(\alpha+A',\beta+B')\ge\sqrt\ell$ gives
$(g+k)m\ge\ell-R_A-R_B$. For fixed $\ell$ the function
$\ell/m$ has slope of magnitude at most one on this range.
Consequently
$$
 \beta-g-k\le A'+B'+(\beta-\alpha)_++(R_A+R_B)/m.
$$
The last level $s=1$ is irrelevant. The right side here and
the earlier bound $bX(.85)$ are nonnegative.

We price these last two live terms **over the whole root
population** of mass at most $e$. All charges below include
this factor and use $z\,ds$.

* If $x'<X/2$ then $R_A/m\le 2\epsilon b x'\le.06 A'$,
  since the remaining row width is at least $u/2$.
* If $x'\ge X/2$ and $X\ge.02$, use $x'\ge.01$.
  Always $y'\ge.15$. The row term in this case and column
  term on the whole late region together cost at most
  $820e\mathcal F$. Indeed $M(t)\le\mathcal F/(.63z)$
  by monotonicity and $t\ge.63z$. The numerator is at most
  $213M(t)$. Integrate $1/\sqrt{z(1-s)}$ against $z\,ds$.
* In the remaining row case $X<.02$ and $m\ge.98u$.
  Use $ds\le dX+dY$. On $dY$ bound $R_A/m$ by
  $\epsilon b X/.98$, to be paid by splitting below.
  On $dX$ bound $R_A$ by
  $\sqrt{2\epsilon zM(t)}$ by the geometric mean.
  The total cost from $dX$ is at most
  $$
    \frac{.02 e z}{.98u}\sqrt{2\epsilon\mathcal F/.63}
      \le .022e\sqrt{\epsilon\mathcal F}
      \le .05\mathcal F+.00005e^2 .
  $$
  Restricting the radius increment here is important.
  Applying the geometric mean charge throughout the entire
  late range loses the desired quadratic coefficient.

To price delays and the $dY$ remainder, use half the column
term of $Z_+$ to pay $ez\int_{s>.65}B'\,ds$,
since $bY/4\ge e$. Use half the row term to pay
$1.06ez\int A'\,ds$ where $X\ge12e$, since
$uX/4\ge1.06e$. Earlier row charges are bounded by
$1.06eu z\int_{X<12e} X(dX+dY)$, whose $dX$ part costs
less than $9e^3$. The remaining $dY$ charges are at most
$$
 e z(1.06u+\epsilon b/.98)\int_{X<.02}X\,dY
 \le \frac{3e(1.06u+\epsilon b/.98)}{u^2(.75-.02)^2}J
$$
by the splitting debit.

Finally, if $\beta>\alpha$ at $s>.65$ then
$\alpha^2<.35z$. The last $.03\beta$ whole mass of earlier
rows and first $.03\beta$ whole mass of later columns exist.
Their residuals are at most $1.03\beta$ and at least
$.97\beta$ respectively. For $\beta\le.1$ the column
priority advantage is at least
$\beta[.97(.567-.1)-1.03\cdot.433]\ge.007\beta$.
For $\beta>.1$ use
$.097(.567-.097)-3(.433)^2/16>.007\beta$.
Thus $J\ge6\cdot10^{-6}\beta^3$ at every such level.
Using the supremum of those $\beta$ and $z(1-s)\le\beta^2$
there gives $ez\int_{s>.65}(\beta-\alpha)_+\,ds\le.17J$.
Together with the early charge $ebzX(.85)\le ebJ/.00007$
and the $dY$ terms, this uses less than $.20J$ even if their
inversion and splitting supports overlap. The other appearances
of $J$ in (9) merely establish scalar restrictions in the case
$J+Z_+\le ez$.

## Simultaneous spoke receipts

We still need the spoke terms of (8). Split the savings
density by weights, using the nonnegative bounds already
priced above only for the remaining fraction.

* Put $d(t)=|\{i\in A\cap N_l:v_{li}>t\}|$. Each such
  live spoke forces holes still withheld between that row
  and every cheap column. Thus $d(t)(b-k)\le M(t)$.
  At weight $\theta=d(t)/.20$ use
  $\beta-g-k\le -bY+(b-k)$ and $Y\ge.84s-X(.85)$.
  The latter follows for $s\le.85$ from $s\le X+Y$,
  and later by monotonicity and $Y(.85)\ge.85-X(.85)$.
  The positive $X(.85)$ allowance and earlier bound use
  weights summing to at most one. The $b-k$ term costs
  at most $5e\mathcal F$ after averaging over roots.
  Since $\int_0^v(t+D)\,dt\ge v^2/2$, the debit
  $\theta\cdot.84bs$ integrates to at least
  $$
    \frac{.84 b z}{2\cdot .20}
       \int_{A\cap N_l} (v_{li}/z)^2\,di .
  $$
  Its coefficient exceeds $.278$.
* Put $d_B=|B\cap N_l|$. If positive, almost every such
  spoke has $v_{lj}\le.27z$. Otherwise at $s=.27$ a
  positive mass of live spokes forces
  $g\ge u(1-\epsilon)>.42$ by their original row
  neighborhoods, impossible. On $0<t<.20d_B$, where
  $s<.27$, all core originals from cheap rows into these
  $d_B$ columns have compressed rank at most $t$.
  Their mass gives $g\ge u(1-\epsilon)-t/d_B$.
  Use weight $.90$ on just this interval and bound
  $\beta-g-k\le.191-u(1-\epsilon)+t/d_B$.
  The integrated debit is at least
  $$
     .90\cdot.20[u(1-\epsilon)-.191-.10]d_B
     > (.278\cdot.27^2+.001)d_B .
  $$
  When $d_B>0$, triangle-freeness gives
  $\theta\le u\epsilon/.20<.10$, so these weights fit
  simultaneously. No budget is reset between the two
  types of spokes.

Adding the charges proves (8), using
$.05+(820+5)e<.051$. All limits in the proof concern
integrals on one rank-price presentation and only use
essential incidences. No regularity assumption on a
chronological death density enters.
