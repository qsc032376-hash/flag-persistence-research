# The capped chronology price

**Lemma.** In a unit bipartite core with smaller side mass
$.21\le a\le1/2$, larger mass $b=1-a$, unordered cross omissions
$D\le.007$ and **absolute** missing degrees bounded by $k=.107$
on both sides, every completion satisfies
$$
 q\le F(a)+C^+D-D^2/2+\frac{h}{2n^2}.                          \tag{10}
$$
Here $h=ab-D$ and $n$ is the core vertex count. For $a\in[i/200,(i+1)/200]$,
$C^+$ is the $i$-th entry in the [chronology table](replay.log),
divided by $10^8$. Either overlapping cell can be used at endpoints.
The [verifier](verify.py) computes the table directly.
All units in this note refer to the core.

The argument is on the given order with its actual active labels.
It sharpens [the rank comparison](../../ranks/README.md) in two places.
An active column has at most $k$ live degree. Also, large relative
radii give smaller trim coefficients under the degree cap. This
allows the two orders of precedence to use their own pooling
primitives without transferring any of either primitive.

## 1. Bound an actual state

Use radii $x\in[0,a]$, $y\in[0,b]$ for the two installed internal
edge masses $x^2/2$, $y^2/2$ and let $z=x/a$, $v=y/b$. Fix a
common relative cap $\eta<1$ satisfying $\eta\ge k/\min(a,b)$.
Define the decreasing majorant
$$
 T_\eta(z)=\begin{cases}
 \max(1,1+\sqrt{1-z^2}-z),& z^2\le 2\eta-\eta^2,\\
 2z(1-z)/(z-\eta+\sqrt{z^2-2\eta+\eta^2}),&z^2>2\eta-\eta^2 .
 \end{cases}
$$
On the second branch the denominator divided by $z$ increases.
The right limit at the join is $2-\eta-z=1+\sqrt{1-z^2}-z$, so the jump can only
decrease the bound.

For $z>0$ keep the lowest-internal-degree $1-z$ fraction of the
first side, splitting ties. If $M$ denotes the current cross-hole
mass, the omitted part carries at most $M T_\eta(z)/z$ live
crossing mass. The first branch is exactly [trim (2)](../../ranks/README.md).
For the improvement on the second branch, fix an opposite vertex
missing fraction $p\le\eta$ and write $w$ for the first-side fraction
having internal degree greater than $p$ in first-side units.
Each live neighbor has degree at most $p$. Counting the high square
and both uses of the low degrees gives
$z^2\le w^2+(1-w)(p+\min(w,p))$. When $z^2>2\eta-\eta^2$
we have $w>p$ and $w\ge p+\sqrt{z^2-2p+p^2}$. The live fraction
outside the selection is at most $(z-w)_+$. The convex function
$z-p-\sqrt{z^2-2p+p^2}$ vanishes at $p=0$, so dividing by $p$
gives an upper at $\eta$, equal to $T_\eta(z)/z$. Integration
proves the claim, including zero omissions by continuity.

On first-side increments, subtract the reference $(a-x)(b-y)$
from the current live mass, multiply by $x\,dx$ and allow the
own-side error $aM T_\eta(z)\,dx$. The remaining excess per $dx$
is bounded above by
$$
 E_A=\min\left\{R(x)y,\ xD T_\eta(v)/v\right\},
 \qquad R(x)=x\min(a-x,k).                                      \tag{11}
$$
At $v=0$ take zero. For the second alternative trim on both sides,
then use $M\le D$. For the first alternative trim on the first side
only. At least $y$ mass on the second side has positive internal
degree, by capacity. Any such vertex has a current internal neighbor,
and every live neighbor across the cut must be a cross hole of that
internal neighbor. Its live degree is thus at most $k$. Take any
$y$ mass from this active set. Against the retained first-side mass
it contributes at most $y\min(a-x,k)$. This proves (11).
The same argument applies with sides reversed. No selection replaces
the actual active support. During an internal event, use its post-event
live mass and interpolate its event measure. All the inequalities use
only lower bounds on installed masses, so they apply throughout this
slot. Append any remaining radii to the full endpoint with zero actual
credit to account for finite cardinalities.

## 2. Own-side charges and the actual fill debit

The original block and all cross fills provisionally credited at
$h$ on each fill contribute $(ab)^2/2-D^2/2+h/(2n^2)$.
At a cross fill put $Z=\max(z,v)$. Summing the own-side errors
only while each pair remains missing charges that fill at most
$$
 (a^2+b^2)\int_0^Z T_\eta(t)\,dt
$$
per unit of fill mass. This follows by exchanging the missing-pair
sum with the two own-clock integrals. Appended moves occur after all
fills and are charged zero. By trimming at the larger relative radius
the post-fill live mass is at most $ab(1-Z)+DT_\eta(Z)/Z$ for
$Z>0$. Deduct the lower bound
$[abZ-D(1+T_\eta(Z)/Z)]_+$ on the lost fill reward, or zero at
$Z=0$. Use the supremum of the resulting charge over $Z$ and multiply
by $D$. This spends the debit once.

## 3. Opposite-side charges against disjoint pooling primitives

Let $G_b=3b^2/16$, $P_a(x)=a^2 g(\max(3/4,x/a))$ with $g(t)=t(1-t)$.
Use the exact [pooled path identity (4)](../../ranks/README.md).
In the integral of the reference reward plus $(ab)^2/2$, the loss
relative to $F(a)$ per $dx$ is at least
$$
 y\left[(P_a(x)-G_b)_++G_b(1-4v/3)_+^2\right]=y U.
$$
Indeed, replacing earlier second-side priorities by the pooled ones
adds their primitive
$\int_0^y(P_b(t)-t(b-t))\,dt=yG_b(1-4v/3)_+^2$.
The maximum of pooled priorities adds at least
$y(P_a(x)-G_b)_+$. The transpose uses the disjoint pairs in which
the first-side priority was earlier. The sum of the larger pooled
priorities over all pairs gives the complete biclique optimum.

We have $R(x)\le\max(P_a(x),G_b)$. If $a\ge1/2$, use
$k\le a/4$ on the plateau and $R(x)\le x(a-x)$ off it.
If $a\le1/2$ and $a\ge2k$ use $R(x)\le k(a-k)\le3/64\le G_b$,
where $k\le1/8$. For $a<2k$ use $R(x)\le a^2/4<k^2$.
Consequently $U/R(x)\ge(1-4v/3)_+^2$ when $R(x)>0$.

If $E_A-yU$ is positive, (11) implies
$$
 E_A-yU\le xD\,\frac{T_\eta(v)}{v}
                   [1-U/R(x)]_+ .                              \tag{12}
$$
In fact $y\ge E_A/R(x)$, before applying the second alternative
of (11). When $v=0$ or $R(x)=0$ the excess is nonpositive.
The coefficient of $xD$ in (12) is in particular bounded by
$$
 T_\eta(v)
 \begin{cases}8/3-16v/9& v\le3/4,\\1/v& v\ge3/4,\end{cases}
$$
a decreasing function. Integrate (12), taking the supremum over the
other radius at each $x$. Add its transpose and the per-fill charge
in §2. This proves (10) for the sum of any valid upper bounds on
these three coefficients.

## 4. Exact continuous enclosure

The checker uses $N=200$, $R_0=10^8$. For the smaller split interval
$[l,u]$, let $\eta=.107/l$. All radicals are rounded on the grid
$1/R_0$ upward in numerators, downward in denominators, and $T_\eta$
itself upward. For §2 tile $Z$ by $N$ intervals, using the left
rectangle sum through the right endpoint for the integral, multiplied
by $1-2g(l)$. Evaluate the debit at the left endpoint with $ab\ge g(l)$
and $D\le.007$, rounding the subtracted trim term upward. This
lower debit is valid by monotonicity. Take the largest net charge.

For each orientation use $[a_l,a_u]$, $[b_l,b_u]$ for the two side
intervals, allowing the larger side to move first in this notation.
Tile $z$ by $N$ intervals $[z_0,z_1]$. Use
$$
 P_-=a_l^2g(\max(3/4,z_1)),\quad
 G^\#=\operatorname{clamp}(P_-,3b_l^2/16,3b_u^2/16),\quad
 R_+=a_u z_1\min(k,a_u(1-z_0)).
$$
Here clamp denotes projection onto the given interval. For
$v\in[v_0,v_1]$, also on the $N$ grid, the lower bound on $U$ is
$(P_--G^\#)_++G^\#(1-4v_1/3)_+^2$. Indeed the expression
$(P_--G)_++Gw$ for fixed $0\le w\le1$ is minimized at the available
$G$ closest to $P_-$. Floor the difference, $G^\#$ and the square
separately at scale $R_0$ and ceil $R_+$ there. In (12) use this lower
bound and upper $R_+$, ceiling $T_\eta(v_0)/v_0$ independently, then
round the product upward. Cap by the preceding decreasing upper at
$v_0$, again rounded up. At $v_0=0$ use only that decreasing bound
or zero if the bracket is proved nonpositive. Take the largest price
over the $v$-intervals and multiply by $a_u^2(z_1^2-z_0^2)/2$.
Integer products in the script use arbitrary precision. All such
intervals are closed. The table rounds the final sum up at scale
$R_0$. No optimizing orders, active sets, or sampled states are inputs.
