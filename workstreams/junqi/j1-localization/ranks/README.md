# Pooling on the actual clocks

## Theorem

For a triangle-free prefix with unordered edge mass $h$ and **every**
chronological completion, choose any cut of masses $a,b=1-a$. Write
$i$ for the total internal original mass, $D=ab-h+i$ for the cross
omissions, and $S=a^2+b^2$. Then
$$
 q\le F(\min(a,b))+i(1/2-h)+i^2/2-D^2/2+C S D-D(ab-3D/2)_+,
 \qquad
 C=1+\frac{\pi}{8}+\frac{20}{9}+\frac{\log 3}{2}<4.165 .        \tag{1}
$$
Here $F$ is the [restricted biclique profile](../../BIPARTITE_OPTIMUM.md).
The bound is for the limiting designated lifetime. In the normalized
finite post-insertion convention use a partition of the vertices and
add $h/(2n^2)$. In either case the term $C S D$ can be replaced by
$(C S-\zeta |a-b|)D$, where
$$
 \zeta=1.27\quad\text{always},\qquad
 \zeta=1.60\quad\text{if }\min(a,b)\ge .39 .                  \tag{1a}
$$

This improves the coefficient $16/3+\pi/2$ of
[PR 18, MIDDLE](https://github.com/qsc032376-hash/flag-persistence-research/blob/d2f954bc0827185f5c7b9c60a027de8ee6f9d1c6/workstreams/sicheng/lxxvi-j1/MIDDLE.md).
Both internal clocks start at zero. The new step is to integrate one
bounded correction against the pooling primitive up to a threshold
chosen jointly for the two sides. The same accounting works when one
clock has a flat interval or when the threshold is never reached.

## Actual path and the live-mass bound

Keep the prefix, the cut, the inserted edges and the active vertex labels
on each side fixed along the history. Each insertion adds its own
endpoints to the corresponding internal support if it is internal.
No support can change without an internal insertion on that side.

First count internal originals as the first suffix block after the
crossing originals. This just chooses their order inside the original
triangle-free prefix. Removing their designation costs $i^2/2+i/(2n^2)$
in that block and at most $i(1/2-h)$ later. Together the crossing
prefix and all cross fills contribute at most
$(ab)^2/2-D^2/2+(h-i)/(2n^2)$. Any empty side now gives (1) directly.
For $D=0$ use the complete-cross comparison below with zero error.

During the internal events use whole-graph radii $x,y$ so installed
internal edge masses are $x^2/2,y^2/2$. Thus $x\le a,y\le b$.
Interpolate each finite insertion by assigning its post-event live
mass $L$ throughout that slot. At any intermediate radii the actual
post-event internal masses are at least the corresponding radius
masses. The following bounds use only those lower bounds. Write $M$ for current
cross omissions in whole-graph units.

For $0<z\le1$ put
$$
 c(z)=\max(1,1+\sqrt{1-z^2}-z)\le 2-z .
$$
The [two-trim inequality](../../e6-final/high/README.md#2-a-bound-for-each-actual-state)
with current cross omissions $M\le D$ gives
$$
 L\le c(x/a)\frac{aM}{x}+
 \min\left\{(a-x)b,(a-x)(b-y)+c(y/b)\frac{bM}{y}\right\}.       \tag{2}
$$
Use the first alternative for $y=0$ and the transpose on $B$.
For completeness, select the $1-z$ fraction of lowest internal
degrees in one part, with $z$ the fractional radius there. For an
opposite vertex missing fraction $p$ of that part, a live neighbor has
internal degree at most $p$ in part units. If a fraction $t$ has higher
degree, the live mass outside the selection in these units is at most
$(z-t)_+$. Counting the high square, the low degree sum and the
high-to-low edges one more time gives
$z^2\le t^2+(1-t)(p+\min(t,p))$.
Writing $p_0=1-\sqrt{1-z^2}$, for $0\le p\le p_0$ and $p<1$
this gives $t\ge p+\sqrt{z^2-2p+p^2}$. Indeed the right side of
the counting bound for $t\le p$ is $t+(1-t)p\le 2p-p^2\le z^2$,
forcing equality and $t=p$ there. For $t\ge p$ complete the square.
The difference
$z-p-\sqrt{z^2-2p+p^2}$ is convex and vanishes at zero, so its
ratio to $p>0$ is bounded by $(z-p_0)/p_0$. For $p_0\le p\le z^2$,
$p<1$, use $t\ge(z^2-p)/(1-p)$. Then $(z-t)_+/p$ is at most
$(1-z)(z+p)/(p(1-p))$, maximized at an endpoint by the derivative
sign $p^2+2zp-z$ for $z<1$. For $p\ge z^2$ use $z/p\le1/z$.
These bounds are all at most $c(z)/z$. Integrate, using one selection
or their product rectangle. The selections are estimates on the given
state and never substitute for the actual active sets.

On an $A$ move, multiply (2) by $x\,dx$. The own-side error integrates
to at most $a^2D\int_0^1 c(z)\,dz=(1+\pi/8)a^2D$, since the two
branches meet at $1/\sqrt2$. We will retain the actual $M$ instead of
$D$ in this own-side term. The remaining excess over the reference
$(a-x)(b-y)x\,dx$ per $dx$ is at most
$$
 E_A=\min\{w_a(x)y,(2-y/b)bD x/y\},\qquad w_a(x)=x(a-x).        \tag{3}
$$
At $y=0$ set $E_A=0$. Define $E_B$ by transposition. Append monotone
moves to $(a,b)$ if the finite clocks finish short, charging zero
actual credit on appended moves. These preserve the upper bounds.

## Charging each still-missing pair to its fill

Write $d=D/(ab)$. At a cross fill use the post-event
$m=M/(ab)\le d$, $X=x/a$, $Y=y/b$, $Z=\max(X,Y)$. By interchanging
the own-side integrals with the missing-pair sum, the total own charges
allocated to this fill per unit fill mass are at most
$$
 a^2\int_0^X c(u)\,du+b^2\int_0^Y c(u)\,du
 \le S(\pi/8+Z).
$$
This uses $c\ge1$. Appended ranks come after all fills and have zero
own charge. The provisional full credit for this fill was $ab(1-d)$.
By the one-sided trim in (2) the actual crossing reward is at most
$ab(1-Z+m(2-Z)/Z)$ if $Z>0$. Hence after its own debit the per-fill
cost is at most
$$
 S(\pi/8+Z)-ab[Z-d-m(2-Z)/Z]_+ .                                 \tag{2a}
$$
At $Z=0$ set the debit to zero. This bound is nondecreasing in $Z$.
In the positive-debit region $Z^2\ge2m+(d-m)Z\ge2m$ so the derivative
is at least $S-2ab\ge0$. Elsewhere the assertion is immediate, with
continuity at the join. Evaluate (2a) at $Z=1$. Integrating
$ab(1-d-m)_+$ over all fills gives at least $D(ab-3D/2)_+$,
since the mean post-fill value of $m$ is at most $d/2$. This is exact
as an inequality on finite ordered fills and also follows by integrating
the decreasing hole clock in the limit. Thus after all fill debits the
own charges cost at most
$$
 (1+\pi/8)S D-D(ab-3D/2)_+ .
$$
The same fill debit is never used again. In particular (3) only uses
the original upper $D$ on the opposite omission cost.

## Exact pooling identity

Put $G_a=3a^2/16$, let $P_a=G_a$ up to $3a/4$ and $P_a=w_a$ thereafter,
and write
$$
 S_a(x)=\int_0^x(P_a-w_a)=x(3a/4-x)_+^2/3,
 \qquad J_A(x,y)=\int_0^y(P_a(x)-P_b(v))_+\,dv .
$$
The integral of the reference on the path plus $(ab)^2/2$ equals
$$
 F(\min(a,b))-
 \int [S_b(y)+J_A(x,y)]\,dx-
 \int [S_a(x)+J_B(y,x)]\,dy .                                 \tag{4}
$$
Indeed for each pair of ranks the earlier rank earns its $w$ value.
Replacing it by the $P$ value increases the integral over earlier
ranks by the corresponding primitive $S$. Taking the larger pooled
value on each pair then adds exactly the two $J$ integrals. This
last envelope is attained on the complete biclique by merging
nonincreasing pooled values with each initial plateau kept whole
([pooled path identity](../../second-order-rigidity/CORE_ORDER_STABILITY.md)).
These identities use ordinary integrals on a monotone path.
Finite orders give axis-aligned paths. In the continuum, both
coordinates are continuous and nondecreasing and one can parameterize
the path by $x+y$. Coincident rank points on the curve form a null
set for the product measure.

One useful local calculation is the following. Suppose an excess $T$
per $dx$ obeys $T\le P_a(x)y$ and $yT\le Q$ with $Q\ge0$. Since
$J_A\ge(P_a-G_b)_+ y$, if $T-J_A>0$ this difference is at most
$G_b y$ and also at most $T\min(1,G_b/P_a)$. For $P_a=0$ use
factor one. Since $S_b(y)=G_b y(1-4y/(3b))_+^2$, this implies
$$
 T-J_A-S_b(y)
 \le \frac Qb \min(1,G_b/P_a) H(y/b),
 \qquad H(v)=\begin{cases}
 8/3-16v/9,&0\le v\le3/4,\\
 1/v,&3/4\le v\le1 .
 \end{cases}                                                  \tag{5}
$$
In fact subtracting $S_b$ retains at most a fraction
$1-(1-4y/(3b))_+^2$ of a positive difference. The zero and
nonpositive cases are immediate. The function $H$ is decreasing.

## Allocating the two primitives

Assume $D>0$ and put $r=\sqrt{8D/(ab)}$. For $r\le1$ orient the
names so that $x=ar$ is reached no later than $y=br$. For $r>1$
either orientation works. This single decision is made on the
given completed path. Set
$$
 f(0)=0,\qquad f(y)=\min(y,b^2r^2/y)\quad(y>0),
 \qquad T_A=E_A+(P_a-w_a)f(y).
$$
Integration by parts, with $S_a(0)=S_a(a)=0$, gives
$$
 \int E_A\,dx=\int T_A\,dx+\int S_a(x)\,df(y)
 \le\int T_A\,dx+\int_{y<br}S_a(x)\,dy .                      \tag{6}
$$
Only the part of the second primitive before $br$ is spent. We have
all of $S_b$ for the $A$ estimate and the rest of $S_a$ for the $B$
estimate. The two $J$ terms in (4) also remain separate.

### The corrected direction

With $t=x/a$ define
$$
 M(t)=\begin{cases}
 3/4-3t+4t^2,&0\le t\le1/4,\\
 3/[16(1-t)],&1/4\le t\le3/4,\\
 t,&3/4\le t\le1 .
 \end{cases}
$$
We claim $T_A\le P_a y$ and $yT_A\le2abD M(t)$. For $t\le1/4$
the correction is nonnegative. Use $f\le y$ and $yf\le8bD/a$
in the two bounds separately. For $t\ge3/4$ there is no correction.
In the middle let $\lambda=2bD/(a-x)\le b^2 r^2$. Then
$E_A\le w_a\min(y,\lambda/y)\le w_a f(y)$ and $P_a\le w_a$.
Consequently $T_A\le(P_a/w_a)E_A\le P_a\min(y,\lambda/y)$,
with the zero endpoint interpreted by continuity. This proves both
claims.

Apply (5) with $H\le8/3$. On the plateau
$\min(1,G_b/P_a)=\min(1,b^2/a^2)$. The three integrals of $M$
are $11/96$, $3\log(3)/16$, $7/32$. Thus
$$
 \int (T_A-J_A-S_b)\,dx
 \le D\left[\left(\frac{11}{18}+\log 3\right)\min(a^2,b^2)
              +\frac76 a^2\right].                           \tag{7}
$$

### The other direction

For $y<br$ just use $E_B\le y\sqrt{2abD}$ by the geometric
mean in (3), interchanging the sides. This costs at most
$2b^2D\min(r,1)^2/r$. For $r\ge1$ that already suffices.
For $y\ge br$, $r<1$, one has $x\ge ar$. Therefore $E_B\le P_b x$.
Indeed for $y\le3b/4$ use $2aDy/x^2\le by/4\le G_b$, and thereafter
use $w_b=P_b$. Apply the transpose of (5) with
$x E_B\le (2-r)aDy$ and $H(x/a)\le H(r)$. The sum of both costs
in units of $b^2D$ is at most
$$
 2r+(1-r/2)(1-r^2)H(r)\le 8/3 .                              \tag{8}
$$
For $r\le3/4$ drop $1-r^2$ and expand to get
$8/3-10r/9+8r^2/9\le8/3$. For $r\ge3/4$ drop $1-r/2$ to get
$r+1/r\le25/12$. This completes the charge on both clocks.

Finally, putting $L=11/18+\log3>8/3-7/6$, the expression
$L\min(a^2,b^2)+7a^2/6+8b^2/3$ is at most
$(L+7/6+8/3)S/2$. Use (4), (6), (7), (8) and add the own-side
costs net of the fill debits. This proves (1), without claiming that a scalar history
maximizing any one intermediate bound is realizable.

## Retaining the imbalance gain

We prove (1a) by refining the other direction, with the orientation
still fixed by the two clocks. In the geometric mean used before (8)
retain $E_B\le y\sqrt{2a(b-y)D}\le y\sqrt{2abD}(1-y/(2b))$.
In the late part of the same estimate keep the factor
$m=\min(1,a^2/b^2)$ from (5) for $y/b\le3/4$. Thus the upper
bound in units of $b^2D$ becomes $4/(3r)$ for $r\ge1$ and, for
$0<r\le1$,
$$
 U(r,m)=2r-\frac23r^2+
 (1-r/2)H(r)
 \big[1-r^2-(1-m)(9/16-r^2)_+\big].
$$
Indeed the initial integral now uses $\int_0^r v(1-v/2)\,dv$ and
the late integral uses $\int_r^1 v\,dv$ with weight $m$ up to
$3/4$ and weight one thereafter.

For $3/4\le r\le1$ this is $r+1/r-1/2-r^2/6$, decreasing from
$143/96<3/2$. For $r\le3/4$ use affinity in $m$. At $m=1$ the
bound $8/3$ follows from (8). At $m=0$ the expression is
$7/6+23r/36-5r^2/18$, increasing to $143/96$. At $m=2/5$ it is
$$
 \frac{53}{30}-\frac{11}{180}r-\frac{103}{90}r^2+
 \frac{56}{45}r^3-\frac{16}{45}r^4\le\frac{53}{30},
$$
since $(56/45)(3/4)<103/90$. Interpolating on $[0,1]$ or
$[2/5,1]$ therefore saves $\kappa(b^2-a^2)_+D$ in (8), with
$\kappa=7/6$ always or $\kappa=3/2$ when $m\ge2/5$.
The latter holds in either orientation if $\min(a,b)\ge .39$.

Before this saving the averaging step after (8) discarded
$(L-3/2)(b^2-a^2)D/2$ for $b\ge a$ and
$(L+3/2)(a^2-b^2)D/2$ for $a\ge b$. Hence in both orientations
one may deduct
$$
 \left(\frac{L-3/2}{2}+\kappa\right)|a-b|D,
$$
using $a+b=1$ and $\kappa\le3/2$. Rounding down gives (1a).
In units where the two masses sum to $c$ the corresponding linear
coefficient on cross omissions is $C(a^2+b^2)-\zeta c|a-b|$.

## Direct annular consequence

Let $s=D_*$ be prescribed-size unordered edit, $\sigma=h-\int f^2$
the one-edge triple mass (here $f$ denotes original degree),
$k=.2116$, $C_0=4.165$, $g(t)=t(1-t)$, $\gamma=1/2-\alpha_*$.
Put
$$
 m=\max\left(\left|\sqrt{1/4-h-\sigma}-\gamma\right|,
            g^{-1}((s-3\sigma)_+)\right).
$$
Use the increasing branch. For every order,
$$
 B_*-q\ge k m^2-
 \big[2C_0+1/2-(4C_0+5/2-2C_0\lambda^2)h\big]\sigma
 +2C_0(2-\lambda)^2\sigma^2 ,                                    \tag{9}
$$

where $\lambda=(2C_0+1)/(4C_0)$. Indeed take a uniform pivot and its independent neighborhood cut.
$\mathbb E i=\sigma$, $\mathbb E D=2\sigma$ by counting
two-step walks. For the pivot degree $p$, $p(1-p)=h+D-i$.
The exact correction cost to the prescribed size is $g(t)$
with $t=||p-1/2|-\gamma|$. Then $s\le i+D+g(t)$, so
$\sqrt{\mathbb E t^2}\ge m$ by concavity and the reverse triangle
inequality in $L^2$. Use the
[global split bound](../../effective-local-radius/SPLIT_CURVATURE.md).
In (1) use the weaker debit $D(ab-3D/2)$ and $C\le C_0$.
With $ab=h+D-i$, the terms beyond $F$ become
$$
 \big[C_0(1-2h)-h\big]D+(1/2-h)i
 +(1/2+2C_0\lambda^2)i^2-2C_0(D-\lambda i)^2 .
$$
Use $i^2\le hi$ and Jensen on the last square.
This proves (9) in the limit, and with $h/(2n^2)$ subtracted on the
right for a finite fractional target. The finite pivot cuts themselves
are integral. Only the distance comparison with the target uses
fractional splits of the vertex blocks. For a nearest-integer target
replace $s$ inside $m$ by $(s-1/(2n))_+$. The limit arguments can be
taken along finite subsequences. Equivalently use the marked-law
sampling upper bound and prescribed-cut continuity of
[the Betti bridge](../../BETTI_BRIDGE.md).

For $s>0$, if $\sigma\le s^2/N$ with $N\ge3$, then
$s-3\sigma\ge g(s)$ and $s\le1/2$ by the sum of edge masses, so
$m\ge s$. The following denominators suffice using (9) directly.

| Lower on $h$ | $N$ for loss $.1s^2$ | $N$ for loss $.0002s^2$ |
|---:|---:|---:|
| 0 | 80 | 42 |
| .1945 | 51 | 27 |
| .24 | 44 | 23 |

These conditions are sufficient. They do not exclude a positive-distance
competitor outside the indicated ranges. Run **python3 -BS verify.py**
to check constants and polynomial identities in this proof. No order
search or Lean formalization is involved.
