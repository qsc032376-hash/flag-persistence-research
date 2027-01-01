# H56 · Paying internal advances using one eighth of the order loss

In [the theorem](COMPLETION11.md) we need
$$
                    Z_-\le J/8+.685\mathcal F .              \tag{6}
$$
The certificate adapts [the directional argument](../refinement/asymmetric_caps.md)
before its cubic reservation. Two modifications are essential.
The comparator has a larger column side than the core, and a
large fraction of $J$ must remain available for the exterior.
Indices here refer exclusively to the core clocks.

## Installed pairs and prices

For the current internal event with compressed price $t$ install
all holes with price $\le t$, all originals and the internal
events through this position of its price tie. In whole mass
write $M(t)=|\{AB\text{ holes}:p'>t\}|$. The current live
core mass is $H-t$ and the excess in (6) is
$$
       [(H-t)-z UV]_+,\qquad U=1-x,\quad V=1-y .
$$
Use relative crossing units $\ell=(H-t)/z$ and $m=M(t)/z$.
All live constraints of the directional argument apply by the
compressed witness inequalities. A hole on a live witness leg
must still have price strictly above $t$. The active sets are
those of the installed internal events. They are fixed along
each interval idle in their own internal clock.

Here are the ingredients from that argument. Write $x+r,y+s$
for the active fractions and $k=.020$ for both caps.
For $A$ let $C(x)=C_k(x)$ be the decreasing trim price of
[the directional proof](../refinement/asymmetric_caps.md#credits-and-instantaneous-bounds),
unavailable at zero. The highest $x$ fraction by internal
degree has at most $C(x)m$ live crossing mass. The strip
price $p_A(c)$ there pays for the whole active strip by
$cr+p_A(c)m$, with $p_A(c)=0$ if
$x>k,\ c\ge k(x+k)/(x-k)$. Use the transpose on $B$.

Before charging $J$ we have $(\ell-UV)_+\le f m$ with
$$
 f=\min\{C(x)+C(y),C(y)+p_A(V),C(x)+p_B(U),
                     p_A(V/2)+p_B(U/2)\} .
$$
These are respectively the two trims, one trim plus the
opposite strip, and two strips with $2rs\le Vr+Us$.
Also when $p_B(U)=0$, the directional estimate (B) gives
$$
       (\ell-UV)_+\le \min(k,V)r_A,\qquad
       r_A\le x,\quad
       r_A\le k C(x)\ \text{if }x^2>2k-k^2 .                 \tag{7}
$$
Here $r_A$ is the positive part of $x$ minus the fraction
with internal degree above $k$. All right sides used in
these estimates are nonnegative, hence taking the positive
part is valid.

## Ordering debit

The [pooled identity](../contacts/CONTACT.md#1-actual-clocks-and-two-distinct-sources-of-order-loss)
applies to the full comparator with coordinates
$x,\tilde y=(e+by)/(b+e)$. Its order loss $J$ is measured
in whole units. Core ranks invert with Jacobian $z\,dx\,dy$,
since the extra factor $(b+e)/b$ cancels $d\tilde y/dy$.
The splitting debit in $J/z$ on $dy$ is exactly
$u^2 x(.75-x)_+^2/3$. On $dx$ it is at least
$b^2 y(.75-y-1/N)_+^2/3$ because
$0\le\tilde y-y\le e/b<1/N$, $N=200$.
Discard all other exterior-specific debits.

A rank of core coordinate $w\le .745$ has pooled priority
$3p^2/16$ on a side of comparator mass $p$. A core coordinate
$w\ge.75$ has priority at most $p^2 w(1-w)$ since its actual
comparator coordinate is at least $w$.

Assign at most one eighth of each splitting and inversion debit.
Let $R=.96$. On a lagging increment of a side at coordinate
$w<T$ and opposite coordinate at least $R$, use (7) in the
appropriate orientation to bound excess by $kw$. Use
$(T,v)=(.20,.89)$ on rows and $(.30,.75)$ on columns.
The zero strip test is checked over each such cell. If this
lag occurs, all ranks of the opposite side through $R$ preceded
the lagging ranks $[T,.74]$. Charge the integral of excess
over this region to the subrectangle of these inversions with
earlier coordinate in $[v,R]$. Dividing by the lagging side's
squared **core** mass, it suffices that
$$
 \frac{.74-T}{8}\int_v^R
       [3/16-((1-a)/a)^2 y(1-y)]\,dy>kT^3/3,
$$
where $a=.43$ for lagging rows and $.56$ for lagging columns.
Here the lagging mass is at least $a$ and the leading
comparator mass at most $1-a$. The integrand is nonnegative
throughout by the endpoint check.

For any other increment, say $dy$, with $p_B(U)=0$, price
its excess times $b^2 y$ either by $b^2 y f m$ or by
$D_0\ge b^2 y\min(k,V)r_A$. Against the second use a lower
bound $H_0$ on the available one-eighth splitting debit plus,
only when $y\ge R$, one eighth of the inversion debit at
this rank against later rows up to $.745$. Such earlier ranks
are outside the reserved lag rectangle up to null boundaries.
The two directions use opposite orientations. Interpolating
with weight $\min(1,H_0/D_0)$ on the second estimate leaves
rate $f(1-H_0/D_0)_+$ against $m\,dS$. Use zero for $D_0=0$,
and simply $f$ if the zero strip test fails.

## Integer cells and integration

[The reader](completion11.py) bounds rates in each closed
cell of width $1/N$. The trim and strip upper rounding rules
are [those of R2](../refinement/asymmetric_caps.md#uniform-verification-over-continuous-paths).
Use millionths, upper radii for increasing factors, lower radii
for decreasing trim and the zero strip test, lower residual
fractions in strip price arguments, and rounded-down radicals
where subtracted. For the increment on the side indexed $i$
and opposite index $j$ write $A,B$ for the upper advancing
and lower opposite mass in percent. Thus $(A,B)=(44,56)$ on
row increments and $(57,43)$ on columns. With
$p=(3N/4-j-2)_+$ use the integer scale $48\cdot100^2N^3$.
The width $p/N$ bounds the later inversion interval from
below because $.745N=149$. It also includes one cell of
safety for the splitting debit. The bounds on this scale are
$$
\begin{aligned}
 D_0&=48 A^2(i+1)\min(kN,N-i)\widehat r,\\
 H_0&=2B^2p^2j+
 \mathbf1_{i\ge NR}
 \left\lfloor 3p[3B^2N^2-16A^2 i(N-i)]_+/8\right\rfloor ,
\end{aligned}
$$
where $\widehat r$ is the smaller applicable upper for $Nr_A$
in the orientation of (7), using $j+1$ and $NkC(j/N)$.
The shortcut using $r_A\le x$ cancels the opposite radius
before rounding. The fraction of fee left over is rounded
up, never below zero. The reader checks every rate a second
time by adapting the earlier implementation only at the
split, inversion and margin lines.

Compute the maximum accumulated charge at nodes from zero
using the larger adjacent fee per incoming edge, multiplied
by the internal mass increment with upper whole side mass.
For example the $i$th horizontal increment has weight
$.44^2(2i-1)/(2N^2)$. Bilinear interpolation in squared
radii dominates both coordinate rates on every cell,
also on a boundary along the moving coordinates. Thus the
node potential bounds the cumulative integral along every
chronological path, including simultaneous movement.
An exceptional value of a coordinate at a threshold can
contribute no derivative in that coordinate while held
constant. No mesh error on paths is required.

At any fill of compressed price $t$, the elementary active
bound gives
$t\ge z(1-2k)\max(x,y)$ and $z\ge.43\cdot.57$ by
$u+b=1-e$. The upper corner of each noninitial cell,
divided by the corresponding lower bound on $t$ at the
lower corner, has rounded-up ratio at most $.684798$.
For the initial cell the cumulative charge itself is at most
$(.44^2+.57^2)\max(x,y)^2$ by both rates being at most two.
This is below $.685t$ at positive radii by direct comparison
on $[0,1/N]$. At zero radii use zero.

For each residual hole the rates apply only while its
price is strictly greater than the current internal price.
Thus the internal mass before that fill accumulates at most
$.685$ times its compressed price. Multiply the relative live
inequality by $z$ and integrate using $zm=M(t)$. Tonelli
gives the total $.685\mathcal F$ allowance. This proves (6).
The [receipt](certificates/completion11.log) checks the
integer and scalar inequalities. The continuous implications
use the preceding argument.
