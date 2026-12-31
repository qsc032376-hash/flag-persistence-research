# H50 · Internal price advances and inverse clocks

Use [H50 notation](COMPLETION10.md). In particular the pair
measure is unordered. Write $U=1-x,V=1-y$. At an internal
event with compressed price $t$ let $M(t)$ be the whole core
hole mass with $p'>t$, and let $\ell=H-t$ be whole live core
mass. Thus $\int_0^H M(t)\,dt=\mathcal F$. The integrand in
$Z_-$ is $(\ell-zUV)_+$. The installed internal pair sets are
nested throughout. Install all tied holes at their price before
internal events at that price for purposes of this upper bound.
Every live original has rank strictly above that price.

## Two single-level bounds

Use probability measure within each side in this paragraph.
Let the active row fraction be $x+r$ and column fraction
$y+s$. Internal capacity gives $r,s\ge0$. The relative lives
on active rows are at most $\epsilon(x+r)$. A sharper bound,
for $c>2\epsilon$, is
$$
        L_A\le cr+\frac{\epsilon}{c-\epsilon}M(t)/z.           \tag{6}
$$
Let $\gamma=x+r$ and, at each column, $p,m$ count its relative
lives and residual omissions among active rows. Then
$p\le\gamma-m$. A live row there has internal degree at most $m$.
Integrating internal nonincidence against the lives gives
$\int p(\gamma-m)\le\epsilon(\gamma^2-x^2)$, since the total
internal degree is $x^2$. Put $R=\epsilon(\gamma+x)/c$,
$d=\gamma-R>0$ if $\gamma>0$. From $pR=p(\gamma-m)+p(m-d)$
obtain
$$
 \int p\le cr+\int(\gamma-m)(m-d)_+/R .
$$
By $m+\gamma d/m\ge2\sqrt{\gamma d}$ the last integrand divided
by $m>0$ is at most
$(\sqrt\gamma-\sqrt d)/(\sqrt\gamma+\sqrt d)
\le R/(2\gamma-R)\le\epsilon/(c-\epsilon)$.
The column version follows by transposition. Zero cases are
immediate.

We also use the [R3 trim bound](../round-3/CONSISTENT_CLOCKS.md#selected-endpoints-and-the-original-holes-outside-them).
For $0<x'\le x$, the top $x'$ fraction by installed internal
degree contains at most $(2/x'-1)d$ mass of vertices with degree
at most $d$. Indeed, if the fraction $w$ above $d$ is below $x'$,
then $(x')^2\le w^2+(d+\min(w,d))(1-w)$. For $w\le d$
use $w\ge(x')^2-d$ and $d\ge (x')^2/2$.
For $w\ge d$ one may use
$x'-w\le 2d(1-w)/(x'+w)$. If $w\ge x'/(2+x')$ this
immediately gives $x'-w\le(2/x'-1)d$.
More generally, for $d\ge1-\sqrt{1-(x')^2}$ use
$x'-w\le x'-d\le(2/x'-1)d$.
Below that threshold the quadratic gives
$w\ge d+\sqrt{(x')^2-2d+d^2}$ when $w\ge d$.
The ratio $(x'-d-\sqrt{(x')^2-2d+d^2})/d$ increases with $d$
by convexity of its numerator vanishing at zero. Its limiting
value at the threshold is $(1+\sqrt{1-(x')^2})/x'-1\le2/x'-1$.
At $d=0$ use capacity directly.
Integrate over columns with $d$ the column's residual omission
degree. The whole live mass on the selected rows is at most
$$
 \min\{\epsilon z x', (2/x'-1)M(t)\}.                         \tag{7}
$$
The first bound holds because the top fraction is active up
to null sets. Use zero for $x'=0$. The selections bound a
single integral at a time. The underlying installed sets,
omissions and actual contact vectors are never reassigned.

## Bounding $Z_-$

If a residual fraction is below $.001$ while the other is above
$.16$, consider the earlier ranks on the leading side with whole
residual in $[.00057,.012]$ and the later ranks on the other
side with residual in $[.036,.069]$. These exist since
$.568\cdot.001<.00057$ and $.432\cdot.16>.069$.
The enlarged side has the same residual mass as its core side
at all core ranks because $E$ went first. Both intervals are
in the unpooled tails. By [the inversion formula](../contacts/CONTACT.md)
$$
 J\ge(.012-.00057)(.069-.036)
      [.036(.432-.036)-.012\cdot.569]>2\cdot10^{-6}.
$$
Lives on the inactive rectangle contribute at most $zUV$,
so $Z_-\le2\epsilon z S_0<.13\epsilon$.

Otherwise, for $U,V\ge .001$ use (6) with $c=V/2$ on rows
and $c=U/2$ on columns. The inactive rectangle has area
$z(U-r)(V-s)$, and $2rs\le Vr+Us$ absorbs both slack terms.
Thus $\ell-zUV\le .041M(t)$.
Over all internal events the integrated residual satisfies
$$
 \int M(p')\,dS
  \le \int_{\rm holes} S_0
      \left(\frac{p'}{(1-2\epsilon)z}\right)^2
  \le 1.1\mathcal F
$$
by Fubini and the internal capacity estimate in H50.

The remaining increments have $x,y\ge.84$ with at least
one above $.999$. At their first entry (or the infimum of
entry positions), one radius is at least $.999$. Thus their
total internal mass is at most
$[.568^2(1-.84^2)+.433^2(1-.999^2)]/2$, allowing either
side to be the leading one. The active bound gives
$t\ge.999(1-2\epsilon)z$, so $M(t)\le\mathcal F/t$.
Trimming both sides by (7) leaves at most $zUV$ on the
complement. The excess is bounded by
$(2/.84+2/.999-2)M(t)$. These two regions together give
$Z_-\le.55\mathcal F$.

## Inverting the clocks exactly

For $s\in(0,1)$ let $X,Y$ denote radii at $w=zs$, and $x_s,y_s$
the installed radii through $T\le zs$. Use zero for the latter
when $zs<D$. Put
$$
 \alpha=u(1-X),\quad \beta=b(1-Y),\quad
 A'=u(X-x_s)_+,\quad B'=b(Y-y_s)_+ .
$$
Both compared positions belong to the same monotone path.
Before a side is exhausted the ideal $w$ increases strictly
in internal mass. In particular $\alpha\beta=z(1-s)$, and
$$
 Z_+= z\int_0^1
 \frac{u^2(X^2-x_s^2)_++b^2(Y^2-y_s^2)_+}{2}\,ds.            \tag{8}
$$
Indeed integrate the indicator $w(S)\le zs<T(S)$ over $S,s$.
The two sublevel sets are initial intervals. Their positive
difference in length equals the sum of the two positive radius
mass differences since both coordinates are ordered together.
The endpoint $w=z$ contributes no interval of $s$.
Similarly
$K_B=\int_0^1 \beta z\,ds$ by integrating $w$ over the
column increments. This step keeps both side clocks, also
across flat portions and price atoms.

## Order consequences for $J+Z_+\le ez$

The [R9 inversion calculation](../round-9/COMPLETION9.md#common-budget)
uses only the activation path with $E$ first. Thus $X\le.0001$
through $Y=.85$, $J\ge.00003z X(.85)$, $K_B<.291z$ and
$$
 e z\int_{s>.70}(\beta-\alpha)_+\,ds\le10^6 e J .
$$
Here $X(.85)$ means the value at $s=.85$.
For $s\ge.20$, $Y\ge\min(s-.0001,.85)$, so (8) gives
$\int_{s\ge.20} B'\,ds\le e/.05$. These statements require
no regularity of the derivative of the death clock.

For later use put $M_0=A'+B'+(\beta-\alpha)_+$. Then
$$
 e b z X(.85)+e z\int_{s>.70} M_0\,ds
                \le .8(J+Z_+)+8e^3 .                        \tag{9}
$$
The first term and the imbalance use less than $.01J$ combined.
By (8), whenever $X\ge12e$, half the row integrand of $Z_+$
pays $e A'$ in units of $z\,ds$, since $uX/4\ge e$.
The same holds for columns throughout the late range.
On $X<12e$ use $A'\le uX$ and
$ds=(1-Y)dX+(1-X)dY$ to bound the remaining charge by
$$
 eu z\left[72e^2+\int_{X<12e}X\,dY\right].
$$
The first term is at most $8e^3$. As in R9, the second takes
less than $.001J$ by the splitting debit
$z\int_{X<12e} u^2 X(.75-X)^2\,dY/3$. This proves (9).
All integral bounds here have been taken on one common path,
before allocating a budget to the population of roots.
