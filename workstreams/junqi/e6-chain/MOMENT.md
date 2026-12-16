# A correction using the reciprocal degree moment

The proof below is self-contained. It strengthens the snapshot
inequality in [EDGE_PRICE.md](EDGE_PRICE.md) when the omitted set
of a maximum-degree vertex is larger than the reciprocal degree
moment of the live edges. It does not assert that snapshot optimizers
can be combined across times.

## 1. The finite inequality

Let $J$ be a simple graph on $n$ vertices, with any set $M$ of marks
that belong to no triangle of $J$. Use uniform vertex mass $1/n$ and
unordered edge mass $1/n^2$. Thus $\int_M$ sums over marks with weight
$1/n^2$ each. Write
$$
 y_v=\deg_J(v)/n,\qquad m_v=1-y_v,\qquad \mu=\int m,
 \qquad z=\min(1/2,\min_v m_v),\qquad p=1-z .
$$
Here $z>0$ since the self omission counts. Every marked pair $uv$ has
disjoint current neighborhoods, so $y_u+y_v\le1$ and
$w_{uv}=\min(y_u,y_v)\in(0,1/2]$. Define
$$
 L=\int_M1,\qquad R=\int_M\frac1w,\qquad A=\int_M w,
 \qquad F_z(w)=\frac p w+\frac w z-2 .
$$
For $0\le v\le1$ put $a(v)=\min(v,1-v)$ and
$$
 \beta(v)=\frac{(a(v)-2z)_+}{2(1-a(v))},\qquad
 \eta=(1-R/z)_+ .
$$

**Theorem.** In this notation
$$
 \boxed{\displaystyle
   \mu-z\ \ge\ \int_M F_z(w)+\eta\int_M\beta(w).}                 \tag{1}
$$
In particular the formula holds with $(w-2z)_+/2$ in place of
$\beta(w)$. A version involving only $L,R,A,z$ is
$$
 \boxed{\displaystyle
 \mu-z\ \ge\ pR+A/z-2L+\tfrac12(1-R/z)_+(A-2zL)_+.}            \tag{2}
$$
A further lower bound on the right side is
$$
 \int_M\left[F_z(w)+\frac{w-2z}{2}
                  -\frac{L(1/2-2z)_+}{2zw}\right].               \tag{3}
$$
Indeed $\int_M(w-2z)_+\ge(A-2zL)_+$ and
$(A-2zL)_+\le L(1/2-2z)_+$. These imply (2) and (3) directly.
The positive correction in (1) requires $R<z<1/4$ and at least
one marked pair with smaller degree greater than $2z$.

## 2. Allocation of vertex budgets

Give vertex $v$ budget $p-y_v=m_v-z$. Each incidence assigned price
$c$ costs $c/n$ from its vertex. Summing the budgets in vertex units
gives $\mu-z$, so it suffices to pay the asserted price on every mark.
Use $g_v$ for normalized marked degree.

If $z=1/2$, all degrees are at most $z$. Divide each budget equally
among its marked incidences whenever possible. A marked pair receives
at least $(p-w)/w=F_z(w)+1-w/z$ from its smaller endpoint alone,
and $\beta$ vanishes identically. Thus suppose $z<1/2$. Let $C$ be
the omitted set of a vertex with $m_v=z$, including the vertex itself.
This set has mass $z$ and covers all marks because the neighbors of
the chosen vertex cannot contain a marked pair.

For a vertex inside $C$ let $t$ be its degree in vertex units, $d$
its normalized degree in marks within $C$, and $u$ its normalized
degree in crossing marks. With $b_t=p-t$ assign each internal
incidence price
$$
 \kappa(t)=
 \begin{cases}
 0,&t=0,\\
 b_t/t,&0<t\le z,\\
 \min\{F_z(t),b_t/z\},&z<t\le p .
 \end{cases}                                                     \tag{4}
$$
Since $d\le\min(t,z)$ this spends at most $b_t$. Each of its crossing
incidences, if any, gets $(b_t-d\kappa(t))/u$. Define $q=u/t$ when
$t>0$ and $q=0$ otherwise. Then
$$
               0\le q\le1,\qquad \int_C q\le R .                  \tag{5}
$$
Indeed a crossing mark contributes $1/t$ to the integral on the left
in edge units, no more than its $1/w$ contribution on the right.
Internal marks need no allocation in (5).

We use a function $B$ equal to $\beta$ when $R<z<1/4$, and identically
zero otherwise. At an outside vertex $x$ with omission $s$ and positive
marked degree $g$, pay the following price to the incidence with a
vertex of $C$ of value $q$:
$$
                  \frac{s-z-R B(s)}{g}+B(s)q .                   \tag{6}
$$
This is nonnegative. In the nonzero case $B(s)\le(s-z)_+$ and
$R<z<1$. By (5), the marked neighbors of $x$ have total $q$ in
vertex units at most $R$, so the entire allocation costs at most
$s-z$. This is the only use of the moment budget at $x$.
Any budget left over at a vertex remains unused.

Our target price on a mark is
$$
                 F_z(w)+(1-R/z)B(w),                              \tag{7}
$$
which is exactly the integrand of (1), including when $R\ge z$.

## 3. Internal marks and small endpoint degrees

For any marked incidence at an inside vertex of degree $0<t\le z$,
the price is at least $b_t/t$. For a crossing mark this follows from
$u\le t-d$ and (4). At an outside endpoint of degree $a\le z$, we
have $B(1-a)=0$, and (6) pays at least $(p-a)/a$. Thus an edge with
$w\le z$ receives at least $F_z(w)+1-w/z$ from its smaller endpoint,
and $B(w)=0$.

Consider an internal mark with degrees $z<a\le t\le1-a$. Put
$e=a-z$. As $b_t\ge e$ and $t\ge a$, both entries in the minimum
in (4) at $t$ are at least $e/z$. At $a$ the price is
$$
 \kappa(a)=\frac{b_a}{a}+\frac ez\min(1,b_a/a).
$$
Thus the sum is at least $F_z(a)+(e/z)\min(1,b_a/a)$. If $B(a)>0$,
then $z<1/4$ and $b_a/a\ge1-2z$, since $a\le1/2$. The extra term
is at least $e\ge B(a)$, sufficient for (7).

## 4. Crossing marks

Use $s,g$ for the outside omission and marked degree. Use $t,d,u$
for the inside degree, internal marked degree and crossing marked
degree as above. After §3 we only need
$$
 z<t\le s<p,\qquad 0<u\le t-d,\qquad 0<g\le z-d .
$$
The last bound holds because all marked neighbors of the outside
vertex lie in $C$ and avoid the inside endpoint's internal marked
neighbors. By (6) the pair receives at least
$$
 P(s)=\frac{s-z-R B(s)}{z-d}+B(s)\frac ut
                          +\frac{b_t-d\kappa(t)}u .              \tag{8}
$$
For fixed $t,d,u$, this expression is nondecreasing in $s$. This is
immediate if $B=0$. Otherwise $B$ is $2$-Lipschitz, by differentiating
$(a-2z)/(2(1-a))$ on $2z\le a\le1/2$. The slope of (8) on each
smooth piece is at least $(1-2R)/(z-d)-2\ge0$ since $R<z<1/4$.
The expression is continuous at the breakpoints.

### 4.1. Smaller degree inside

Suppose $t\le1-s$, so $w=t$. By monotonicity we may put $s=t$
in (8). Write $e=t-z$, $b=b_t$ and $B_0=B(t)$. Subtracting (7)
leaves
$$
 \frac{(e-RB_0)d}{z(z-d)}
 +\frac{b-d\kappa(t)}u-\frac bt-B_0(1-u/t).                     \tag{9}
$$
We will use
$$
 \frac{b-d\kappa(t)}{t-d}-\frac bt
       \ge-\frac{de}{z(t-d)},                                    \tag{10}
$$
which follows from $\kappa(t)\le b/t+e/z$.
For $B_0=0$, (9) is nonnegative by $u\le t-d$, (10) and $t\ge z$.

For $B_0>0$ we have $2z<t\le1/2$, $B_0\le e\le b$, $R<z<1/4$.
If $d\le z/2$, then $b-d\kappa(t)\ge b/2\ge B_0t$. As a function
of $0<u\le t-d$, (9) is nonincreasing, as seen by differentiating.
Evaluate it at $u=t-d$ and use (10) to bound it below by
$$
 \frac{de}{z}
 \left[\frac{1-z}{z-d}-\frac1{t-d}-\frac zt\right]\ge0 .
$$
Indeed $1/(t-d)\le1/(2(z-d))$, $(1/2-z)/(z-d)\ge1$ and
$z/t\le1/2$.

If $d\ge z/2$, bound the last term of (9) below by $-e$ and
apply (10) to the preceding terms as before. The result is at least
$$
 \frac{de}{z}
 \left[\frac{1-z}{z-d}-\frac1{t-d}-\frac zd\right]\ge0 ,
$$
since $(1/2-z)/(z-d)\ge2$ and $z/d\le2$.

### 4.2. Smaller degree outside

Now $a=1-s\le t\le s$, so $w=a$ and $s\ge1/2$. We have
$$
 F_z(s)-F_z(a)=(2s-1)\left(\frac1z-\frac p{s(1-s)}\right)\ge0  \tag{11}
$$
because $s(1-s)\ge z(1-z)$ on $[z,p]$.
If $B(a)=0$, then $B(s)=0$ and (8) is at least
$$
           \frac{s-z}{z-d}+\frac{b_t-d\kappa(t)}{t-d}.
$$
At $s=t$ this last expression is at least $F_z(t)$ by (10).
Its slope in $s$ is $1/(z-d)\ge1/z\ge F_z'(s)$, so it bounds
$F_z(s)$ from above. This proves the required bound by (11).

Suppose $B_0=B(a)=B(s)>0$, and let $e=a-z$, $b=s-z$. Then
$2z<a\le1/2$, $e\le b$, $0<B_0\le e/(2s)\le e$.
Since $b_t\ge e$, $\kappa(t)\le b_t/z$ and $t\le s$, (8) is at least
$$
          \frac{b-RB_0}{z-d}+B_0\frac us
                             +\frac{e(1-d/z)}u .                  \tag{12}
$$
For $d\ge z/2$, the first term is at least $2(b-RB_0)/z$,
which suffices because
$$
  2b-2RB_0-zF_z(a)-(z-R)B_0
  =b(2-z/a)-e-(z+R)B_0
  \ge e/2-2ze\ge0 .
$$

For $d\le z/2$, we have $e(1-d/z)\ge e/2\ge B_0s$, so (12) is
nonincreasing for $0<u\le s-d$. Substitute $u=s-d$. The value
at $d=0$ is then $F_z(s)+(1-R/z)B_0$, sufficient by (11).
The difference from that value is
$$
 d\left[\frac{b-RB_0}{z(z-d)}-\frac{B_0}s
                             -\frac{eb}{zs(s-d)}\right]\ge0 .
$$
Indeed, after multiplying the bracket by $z(z-d)/b$, the three
subtracted quantities satisfy
$$
 RB_0/b\le z,\qquad B_0z(z-d)/(sb)\le z,\qquad
 e(z-d)/(s(s-d))\le z/s\le1/2 .
$$
Their sum is at most $2z+1/2\le1$. This completes the allocation
for all cases, proving (1).

## 5. A strict gain in a finite history

Use 100 vertices partitioned into $U,V,W,I$ with sizes $50,40,5,5$,
respectively. Insert all $U$–$V$ and $V$–$W$ pairs as originals, in any
order, then complete the clique on $U$ before any other insertions.
The prefix is triangle-free. At this snapshot all $U$–$V$ edges are
triangular, and the live originals are exactly the $V$–$W$ pairs.
The normalized degrees on $U,V,W,I$ are $.89,.55,.40,0$. Consequently
$$
 z=11/100,\quad L=1/50,\quad w=2/5\ \text{on every mark},\quad
 R=1/20,\quad \eta=6/11,\quad \beta(w)=3/20.
$$
Thus the right side of (1) exceeds $\int_M F_z(w)$ by exactly
$9/5500$. One may continue with any order on the remaining pairs.
This is a strict improvement of a snapshot inequality at fixed $z$.
It makes no claim about a strict improvement of an optimized
integral unless the correction is retained through that optimization.

## 6. Optional supporting planes in log degree and cover mass

For a late snapshot the following consequence of (1) allows a
correction without knowing $R$. No choice of numerical parameters
in a time chain is assumed. Fix
$$
 0<L\le3/50,\qquad 0<r\le\sqrt{L/2},\qquad
 0\le\gamma\le\min\!\left(3/2,\frac{1}{1-\sqrt{2L}}\right).
$$
Define
$$
 c=\frac{\gamma L}{2}\left(\frac{L}{r^2}-2\right),\qquad
 \ell=\frac{\gamma L}{2}.
$$
Here $r$ is a free tangent point, not an observed degree. We have
$L\le z$, by the cover if $z<1/2$, and by the assumed range of $L$
otherwise. The separable lower bound is
$$
 \mu-z\ge\int_M G(\log w,z),\qquad
 G(v,z)=(1-z-c)e^{-v}+\frac{e^v-\ell}{z}
                     -2+\gamma(L/r-z).                           \tag{13}
$$
It need not improve the baseline everywhere.

**Derivation.** Cauchy–Schwarz gives $A/L\ge L/R$.
On $0\le w\le1/2$ the function $\beta(w)$ is convex and
nondecreasing, as is seen by differentiating above $2z$, with the
constant zero piece below. Thus Jensen gives
$$
 \eta\int_M\beta(w)\ge
 \frac L2\,(1-R/z)_+\frac{(L/R-2z)_+}{1-L/R}.
$$
Here $R\ge2L>0$. If $R\le\sqrt{L/2}$, then
$1/(1-L/R)\ge\gamma$ and the two factors before taking positive
parts cannot both be negative. The correction is therefore at least
$\gamma f(R)$, where
$$
 f(X)=\frac L2(1-X/z)(L/X-2z).
$$
This function is convex for $X>0$. Its tangent at $X=r$ is
$$
  L^2/r-L^2/(2z)-Lz-\frac L2(L/r^2-2)X .
$$
The tangent has nonpositive slope and at $X=\sqrt{L/2}$ is at most
$f(\sqrt{L/2})\le0$, since the factors there have opposite weak
signs. Consequently $\gamma$ times the tangent is also a lower bound
for the correction when $R>\sqrt{L/2}$. Inserting it into (1) gives
(13).

**Supporting-plane criterion.** Suppose also $c\le1/20$. At any
reference point $(v_0,z_0)$ with $L\le z_0\le1/2$ and
$$
         P=G_v(v_0,z_0)=e^{v_0}/z_0-(1-z_0-c)e^{-v_0}\ge-1,
$$
the affine tangent to $G$ supports it from below for all real $v$
and $L\le z\le1/2$. To prove this, minimize $G(v,z)-Pv$ in $v$
at fixed $z$, writing the minimizer as $v=\log(zx)$ where
$$
              x-D/x=P,\qquad D=(1-z-c)/z\ge9/10.
$$
There is a unique positive solution and it is smooth in $z$.
The minimized function has second derivative
$G_{zz}-G_{zv}^2/G_{vv}$ at this solution, by differentiating
$G_v=P$. Here
$$
 G_{vv}=x+D/x,\qquad G_{zv}=(1/x-x)/z,\qquad
 G_{zz}=2(x-\ell/z)/z^2 .
$$
Hence it suffices to show
$$
            (x^2-1)^2\le2x(x-\ell/z)(x^2+D).                      \tag{14}
$$
We have $\ell/z\le3/4$. For $x\ge3/2$ the right side is at least
$x^4$. On $1\le x\le3/2$ it is at least $x^4/2$, whereas the left
side is at most $(5/9)^2x^4$. If $x<1$, then $D=x(x-P)\le2$, so
$z\ge(1-c)/3\ge19/60$ and $\ell/z\le3/20$. Also $x>57/100$
since $x(x+1)\ge D\ge9/10$. Thus in (14) the left side is below
$.46$ and the right side exceeds $.58$ by direct substitution of
these rational bounds. This proves convexity of the minimized
function. Its tangent at $z_0$ has slope $G_z(v_0,z_0)$, since
$v_0$ is the minimizer at $z_0$. Adding back $Pv$ proves the
stated support. This argument does not require joint convexity of
$G$ on the entire strip.
