# Direct proof of the continuous static envelope

This is a second derivation of the live-mass bound used in the
[static integral](../e6-final/envelope/README.md).
It gives the continuous inequality needed here, without invoking
a discrete extremal comparison theorem. We make no priority claim
and do not address finite rounding of optimal part sizes.

## Statement

Fix a simple graph $J$ on $n$ vertices at a single time. Mark any
subset of its nontriangular edges. In particular, $J$ may be any
snapshot of one fixed chronological completion, with precisely the
still-live originals marked. Write $T=|E(J)|/n^2$ and $L$ for the
number of marks divided by $n^2$. For $1/4<T<1/2$ take the unique
$u>1$ satisfying
$$
 T=\frac{u^4-u^2+2u}{2(1+u^2)^2}.
$$
Then
$$
                     L\le\frac{u}{(1+u^2)^2}.                    \tag{1}
$$
For $T\le1/4$ use $L\le T$.

## A cover with internal marks

Write $m_v=1-\deg_J(v)/n$ and let $g_v$ be the marked degree in
vertex units $1/n$. Then $\mu=\int m=1-2T<1/2$, using uniform
vertex measure. Every marked pair has disjoint current neighborhoods,
hence $m_v+m_w\ge1$. Let $z=\min_v m_v\le\mu$ and let $C$ consist
of the omitted vertices of a minimizer, counting itself. Thus $C$ has
mass $z>0$ and covers every mark, since marks between two neighbors of
the minimizer would be triangular.

We claim that
$$
 K L\le\mu-z,\qquad
 K=2\sqrt{(1-z)/z}-2.                                             \tag{2}
$$
Observe $0<K\le(1-2z)/z$, by $2\sqrt{z(1-z)}\le1$. Each vertex
has budget $m_v-z$. The sum of budgets uses vertex measure $1/n$,
and incidence prices below use edge measure $1/n^2$.

For $y\in C$ let $d_y$ be its marked degree inside $C$. Charge
$$
 \kappa_y=K\min\{1,(m_y-z)/(1-2z)\}
$$
to each such incidence at $y$. The two prices on a marked internal
pair sum to at least $K$ by the omission inequality. Also
$d_y\kappa_y\le m_y-z$ since $d_y\le z$.
Divide the remaining budget at $y$ equally among its marked crossing
incidences, if any. Outside $C$, divide the entire budget among the
marked incidences when there are any.

Consider a marked crossing pair $xy$, with $x\notin C$, $y\in C$.
Write $s=m_x$ and $d=d_y$. The marked neighbors of $x$ all lie in
$C$ and avoid the marked neighbors of $y$. Hence $0<g_x\le z-d$.
The marked crossing degree of $y$ is positive and at most
$1-m_y-d\le s-d$. If $s\ge1-z$, the price at $x$ alone is at least
$(1-2z)/z\ge K$. Otherwise the residual budget at $y$ is at least
$(1-s-z)(1-Kd/(1-2z))$, since $m_y\ge1-s$ and the factor is
nonnegative. Thus the sum of prices is at least
$$
 \frac{s-z}{z-d}+
 \frac{(1-s-z)(1-Kd/(1-2z))}{s-d}.
$$
Subtract $K$ and multiply by $s-d>0$. The result is
$$
 \frac{(s-\sqrt{z(1-z)})^2}{z}
 +d\left[\frac{(s-z)^2}{z(z-d)}
             +\frac{K(s-z)}{1-2z}\right]\ge0.                   \tag{3}
$$
All denominators are positive and $s\ge z$. Every marked pair
therefore receives at least $K$, and no budget was spent twice.
This proves (2). In particular the estimate allows internal marks
even when the cover is far from independent.

## Optimizing the cover size

Put $v=\sqrt{(1-z)/z}>1$. The right bound from (2) is
$$
 W(v)=\frac{\mu-1/(1+v^2)}{2(v-1)}.
$$
Its derivative has the sign of
$$
 M(v)-\mu,\qquad M(v)=\frac{1+3v^2-2v}{(1+v^2)^2}.
$$
Here $M(1)=1/2$, $M(\infty)=0$, and
$M'(v)=-2(v-1)(3v^2-1)/(1+v^2)^3<0$ on $v>1$.
The unique maximum occurs at $M(u)=\mu$, equivalent to the
parameter equation in (1), with $W(u)=u/(1+u^2)^2$ as asserted.

## Stronger prices from the original graph

Suppose now $J$ contains a fixed triangle-free original graph $H$
of mass $h$. For a crossing mark $xy$ as before let $r=g_x$.
Thus $0<r\le z-d$. Let $S$ denote the marked neighborhood of $x$,
of mass $r$, and let $f$ be normalized original degree. Since the
current neighborhoods of $x$ and each vertex of $S$ are disjoint,
$f\le s$ everywhere on $S$. For any $\delta\ge1/4-h$, Mantel's
theorem on the original graph outside $S$ gives
$$
 1/4-\delta\le h\le\int_S f+(1-r)^2/4\le sr+(1-r)^2/4.
$$
Consequently, with $\psi(r)=1/2-r/4-\delta/r$,
$$
 s\ge\psi(r),\qquad
 \psi(z)-s\le \delta\frac{z-r}{zr}.                              \tag{4}
$$
No distributional hypothesis on the missing pairs is used.

Here is a single-variable bound, including the possibility of
internal marks in $C$. Write
$$
 s_0=\sqrt{z(1-z)},\qquad
 t=\min\left\{\psi(z),\frac{4z^2(1-z)}{\delta+4z^2}\right\},
 \qquad F_z(w)=\frac{w}{z}+\frac{1-z}{w}-2.
$$
Then for every $0<z\le\mu<1/2$ the correct price at that cover size
satisfies the following explicit inequality.
$$
       \boxed{\quad K L\le\mu-z,\qquad
               K=F_z(\max\{s_0,t\}).\quad}                      \tag{5}
$$
Here $z$ is the mass of the actual omitted set, as in (2). A bound
using only $\mu$ follows by taking the supremum of $(\mu-z)/K$
over this range of $z$.

If $t\le s_0$, this is (2). Otherwise $z<s_0<t\le1-z$.
Convexity of $F_z$ and its equal endpoint values on $[z,1-z]$
give $0<K\le(1-2z)/z$. Hence exactly the same vertex budgets and
internal incidence prices used for (2) apply with this $K$.
As there, the case $s\ge1-z$ is immediate. For the other crossing
pairs set $B=1-2z$, $e=s-z$ and $b=1-s-z$, so $b+e=B$.
Charging the outside endpoint its actual price $e/r$, we need
$$
 b(1-Kd/B)+(s-d)(e/r-K)\ge0 .
$$
The coefficient of $d$ is $e(K/B-1/r)\le0$. Substitution of the
upper bound $d=z-r$ reduces the left hand side to
$$
       s(F_z(s)-K)+(z-r)\left(\frac{e^2}{zr}+\frac{Ke}{B}\right).
                                                                    \tag{6}
$$
For $s\ge t$ this is nonnegative since $F_z$ increases from $s_0$
onwards. Otherwise $s<t$ forces $\delta>0$ by (4). Using
$t-s\le\delta(z-r)/(zr)$, expression (6) is at least
$$
 (t-s)\left(\frac{s_0^2/t-s}{z}+\frac{(s-z)^2}{\delta}\right)
 =(t-s)\left(\frac{s_0^2/t-z}{z}-\frac{\delta}{4z^2}
             +\frac{(s-z-\delta/(2z))^2}{\delta}\right)\ge0 .
$$
The last inequality is exactly where
$t\le4z^2(1-z)/(\delta+4z^2)$ is needed. This proves (5).

### Optional variance price

The same proof works whenever $t\le1-z$ and
$t-s\le D_z(z-r)/(zr)$, using $D_z\ge0$ instead of $\delta$ in
the second entry of the minimum defining $t$. For instance if
$h\ge h_0$ and $\operatorname{Var}f\le v$, then
$$
 sr\ge\int_S f\ge 2h_0 r-\sqrt{vr(1-r)}
$$
by Cauchy–Schwarz with the centered indicator of $S$. Accordingly take
$$
 \psi_v(z)=2h_0-\sqrt{v(1/z-1)},\qquad
 D_z=\tfrac12\sqrt{vz/(1-z)},\qquad
 t_v=\min\{\psi_v(z),4z^2(1-z)/(D_z+4z^2)\}.
$$
Indeed, rationalizing the difference of square roots gives
$\psi_v(z)-\psi_v(r)\le D_z(z-r)/(zr)$, and the case $v=0$ is
immediate. Since $h_0\le1/4$, we have $t_v\le1-z$ as required.
Either price can be used at the same $z$, hence one may replace $t$
in (5) by $\max(t,t_v)$ when both sets of inputs are certified.
This takes the stronger of two separately valid prices and adds
no charges to the budgets.

## Use for a chronological score

This calculation may be applied at every step of the same labelled
history. It places no sufficiency condition on a list of snapshots.
The bound $E(T)$ in (1) is decreasing above $1/4$. On this part its
integral in the parameter $u$ has primitive
$$
 \frac{3u^7+11u^5-43u^3+48u^2-3u}{96(1+u^2)^4}
 +\frac{\arctan u}{32}.
$$
Differentiation gives $E(T(u))T'(u)$ directly. Adding the integral of
$T$ up to $1/4$ gives $1/48+\pi/128$. For use with other pointwise
bounds take the minimum before integrating. For the limiting score,
put post-insertion live mass on consecutive slots of width $1/n^2$
and extend by zero to $1/2$. At each interior time the assigned
snapshot time tends to that time. The slot functions are bounded,
so reverse Fatou gives the integral comparison for the limsup.
