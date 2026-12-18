# Sharp upper localization on both sides of the target density

Consider a triangle-free graph, or a symmetric triangle-free probability
kernel on an atomless probability space. Give vertices mass $1/n$ in a
finite graph. Let $h$ be edge mass in unordered units, $f$ the normalized
degree, $Q=\int f^2$, $\sigma=h-Q$ (the one-edge triple mass). Fix
$.43258\le a\le .43259$, $b=1-a$, $c=b-a$, $h_*=ab$, $\Delta=h-h_*$.
This covers $a=\alpha_*$. Let $D_a$ be minimum unordered edit to a
spanning biclique with smaller part of mass **exactly** $a$, taking
an infimum and allowing fractional cuts by atomless blow-up.

We address the score-free question of
[PR 18, §2](https://github.com/qsc032376-hash/flag-persistence-research/blob/d2f954bc0827185f5c7b9c60a027de8ee6f9d1c6/workstreams/sicheng/lxxvi-j1/README.md).
[PR 17](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-1/EXACT_MOMENT_ENVELOPE.md)
proves the sharp upper for $\Delta\ge0$, $|\Delta|+\sigma\le.0015$.
Below we prove a two-branch formula, extending the range and resolving
the low-density side with a second sharp family. The bounds require
neither maximality of a score nor a particular insertion order.

## Results

**Theorem 1.** Assume
$$
 h\ge .1945,\qquad \Delta_++\sigma\le .00215 .
$$
Define
$$
 S=1-\sigma/h,\qquad X,Y=(S\mp\sqrt{S^2-4h})/2,\qquad
 p_0,r_0=(1\mp\sqrt{1-4h/S})/2.
$$
In increasing order these are $X\le Y$ and $p_0\le r_0$.
The sharp upper at fixed $h,\sigma$ is
$$
             D_a\ \le\ h+ab-2\min\{aY,\ bSp_0\}.                 \tag{1}
$$
The first branch is attained by a complete biclique of masses $X,Y$
with isolates. The second is attained by the kernel constant $S$
across a spanning $p_0,r_0$ cut, zero elsewhere. Equality refers to
atomless limits. The same upper holds for every finite graph at an
integral target $an$. Rounding $an$ to a nearest integer adds at
most $1/(2n)$.

[Dense extension](DENSE.md) proves the same sharp formula (1) for
$h\ge.24$ and $S\ge2\sqrt h$, including the repeated root.

**Theorem 2.** If $h\ge.24$, without any condition on $\sigma$,
$$
                    D_a\le h+ab-4ah.                            \tag{2}
$$
This is sharp at each such density, by the balanced bipartite kernel
of constant cross density $4h$. The same rounding convention applies.

At $\sigma=0$ equation (1) recovers exactly $g(|\sqrt{1/4-h}-(1/2-a)|)$
for $g(z)=z(1-z)$. Near $(h_*,0)$ the supremum in (1) is
$$
 \frac{\max\{\Delta+2\sigma,-\Delta-2a\sigma\}}{c}
        +O((|\Delta|+\sigma)^2).
$$
Indeed expand the positive square roots at this point, where both
discriminants are $c^2>0$. The two smooth upper functions have these
linear parts and bounded second derivatives locally. The switch is
at $\Delta=-(1+a)\sigma$ to first order. For fixed $.1945\le h<h_*$,
the second branch is strictly active for sufficiently small $\sigma$,
since at $\sigma=0$ the smaller root is below $a$. In this range the
worst possible edit **decreases** as $\sigma$ increases, because
$Sp_0=h/r_0$ increases. An absolute error bound around the complete
split would miss this direction.

## 1. Common estimates on one maximum cut

Use a maximum cut of side masses $p\le r=1-p$. Denote its internal
masses by $I_A,I_B$ (first on side $p$), their sum by $i$, crossing
mass by $H=h-i$, and missing crossing mass by $m=pr-H$. At each
vertex write $g,j$ for crossing and internal degree. A single
vertex flip gives $j\le g$. The internal and crossing neighbors
span a missing rectangle, so $jg\le m$ and $j\le\sqrt m$.
On an internal edge $uv$ these two rectangles at $u,v$ are disjoint
by triangle-freeness. Thus
$$
 j_u+j_v\le\sqrt{2m}=:\nu,\qquad \int j^2\le\nu i.
$$
Summing crossing degrees at endpoints of internal edges on a side
$Z$ opposite mass $w$ gives $\int_Z gj\le w I_Z$ by disjointness.
Also $\int_Z (w-g)j\ge w I_Z$, whence
$I_Z\le m\sqrt m/w$. In fact $2 I_Z\le m$. For each internal edge,
$g_u,g_v>0$ and $g_u+g_v\le w$, so
$(w-g_u)/g_u+(w-g_v)/g_v\ge2$. Summing uses $j/g\le1$.
It follows that $pr\ge h$, and $p>.264$ under Theorem 1.

The cut around a uniformly chosen vertex has expected crossing mass
$Q$, by counting length-two walks, so $i\le\sigma$. Also
$$
                   Hm\le r(\sigma+r i).
$$
In the crossing graph alone the one-edge triple mass rises by
$2\int gj+\int j^2-i\le r i$, using the endpoint bound above and
$\int_Z j^2\le |Z|I_Z$ by triangle-freeness. In that graph take a
present pair $uv$ and a missing pair $u'v'$ in side order. If $uv'$
is absent use the one-edge triple $u,v,v'$, otherwise use $u,u',v'$.
The two triple types are disjoint and the unused vertex has at most
$r$ choices in mass units. This proves the product bound.

We recall the row estimate used in PR 17. If a bipartite subkernel
on rows of mass $l$ has row degrees of range width at most $l$ and
edge mass $u$, the sum of the two degree squares is at most
$lu+u^2/l$. Indeed the column squares are bounded by the double
integral of the smaller row degree, giving $lu$ minus half the
integral of the absolute row difference. The row squares are
$u^2/l$ plus the squared-difference integral divided by $2l$.
If the row degrees instead lie in $[0,Y]$ with $Y\ge l$, the bound
$Yu+u^2/Y$ follows by nesting the rows as initial intervals in $[0,Y]$
to maximize overlaps, then applying the first result to the transpose.

Apply the first estimate on the $r$ side of the missing kernel.
The sum of the missing degree squares is at most $rm+m^2/r$.
Expanding the degree squares around full crossing degrees, then
adding $2\int gj+\int j^2$, gives, with $k=r-p$,
$$
 \sigma\ge (p-m/r)m-(k+\nu)I_A+(k-\nu)I_B.                        \tag{3}
$$

## 2. The case $p\ge a$

Here $r\le b$. The product estimate yields $m<.010$ using
$H\ge.1945-.00215$, then $m<.0082$ using $H\ge ab-.010$.
By (3) and the separate caps on $I_Z$,
$$
 \sigma\ge m\left[p-m/r-\sqrt m\left(
 \frac{k+\nu}{r}+\frac{(\nu-k)_+}{p}\right)\right].
$$
Both $k,\nu\le.135$. Use $\sqrt m<.091$ and the sum of numerators
at most $.270$ to get $m<.0061$. Repeating with $\sqrt m<.079$
gives $m\le2.72\sigma$. Moreover $(h-m)/r\ge k+\nu$. Substituting
$m=pr-h+i$ in (3) therefore gives
$$
 \sigma\ge h(pr-h)/r,\qquad r(S-r)\le h .
$$
Since $r\ge 1/2\ge S/2$, this forces $r\ge Y$. The discriminant is
positive and $Y>.506$ on the whole domain of Theorem 1, as verified
below. Thus $Y-p>.012>i/h$, so $H/p>h/Y=X$.

Choose the top $a$ mass of rows on the $p$ side by crossing degree.
Write $u$ for their crossing mass, $T=u/a$, $L=H-u$, $l=p-a$.
The resulting target crosses at least $u$. We show
$u\ge\min(aY,bSp_0)$.

If $L\ge l(r-a)$ and $l>0$, selected degrees are at least $r-a$,
hence their range width is at most $a$. For $l=0$ the alternative
bound $u=H=ab-m$ below applies directly. The other rows have degree
at most $T$ and $l\le T$ since $T\ge H/p\ge 2H$. By the two row
estimates and the column cross term at most $2aL$,
$$
 Q_{\rm cross}\le u(a+T)+L(T+L/T)+2aL=H(T+H/T).
$$
Adding internal degrees gives
$$
 Q\le H(T+H/T)+(2r+\nu)i\le h(T+h/T)
$$
since $2r+\nu<2\sqrt{h+H}\le T+(h+H)/T$.
It follows that $T+h/T\ge Q/h=S$. As $T\ge H/p>X$, we get $T\ge Y$.

Otherwise $L\le l(r-a)=pr-ab$, so $u\ge ab-m$.
Put $t=1-m/(ab)$ and $W=Sp_0$. If both $aY$ and $bW$ were greater
than $ab-m$, we would have $W>at$ and $Y>bt$. As
$at\le W\le S/2\le bt\le Y$, monotonicity gives
$$
 at(1-at/S)<W(1-W/S)=h=Y(S-Y)<bt(S-bt).
$$
But the leftmost term minus the rightmost is
$$
 t\left[(b-a^2/S)\,\frac{\sigma}{h}
             -(b^2-a^2/S)\frac m{ab}\right]\ge0.
$$
Indeed $b^2-a^2/S>0$ and
$\frac{ab}{h}\frac{b-a^2/S}{b^2-a^2/S}>2.72$,
using $h\le ab+.00215$ and monotonicity of the ratio in $a^2/S$.
This proves the required crossing lower bound.

## 3. The case $p\le a$

Here simply taking an average $b$ mass of the $r$ side can lose
too much to internal originals. We bias the selection away from
large internal degree on that side and use a separate variance
payment on each side.

For a side of mass $z$ opposite mass $w$, its mean full degree is
at least $w-m/z$. For each internal edge choose an endpoint of
crossing degree $d\le w/2$. At this endpoint $j\le\min(d,m/d)$.
With $\mu=w-m/z$ and $t=\sqrt m$, put
$$
 P(w,z,m)=\min\left\{\frac{(\mu-2t)_+^2}{t},
            \frac{(\mu-w/2-2m/w)_+^2}{2m/w}\right\}.
$$
For $m>0$, the within-side variance integral is at least $P I_Z$.
Indeed sum the squared deviation divided by $j$ at the chosen endpoints,
so no vertex pays more than its squared deviation. For $d\le t$
each payment is at least the first bound. For $d\in[t,w/2]$ it is
at least $(\sqrt d(\mu-d-m/d))_+^2/m$. The expression inside the
positive part is concave in $d$ when $\mu\ge0$, so the endpoints
suffice. If $\mu<0$ the conclusion is trivial. For $m=0$, both
internal masses vanish and the graph is complete bipartite.

The full mean degree integrals on the two sides are $h+I_A-I_B$
and $h-I_A+I_B$. Squaring and adding, then discarding the nonnegative
quadratic term, gives
$$
 Q\ge h^2/(pr)+A I_A+B I_B,\quad
 A=P(r,p,m)+2hk/(pr),\quad B=P(p,r,m)-2hk/(pr).                      \tag{4}
$$

Take $\theta=8$ for $p\le.398$, $4$ for $.398<p\le.415$,
zero otherwise. On the $r$ side select with weight proportional
to $1-\theta j$, normalized to mass $b$. This is feasible since
$\theta\sqrt m<1$ and $d=r-2\theta I_B\ge b$. The latter follows
from $I_B\le.00215$ on the first two pieces and $p\le a$ on the last.
Taking the **top** $b$ mass by crossing degree does at least as well
as the fractional selector. Thus the target crosses at least $bG$, where
$$
 G=\frac{H-\theta p I_B}{d}
   =\frac hd-\frac{I_A+(1+\theta p)I_B}{d}
$$
by $\int_B jg\le p I_B$. We will show $G\ge W=Sp_0=h/r_0$.

If $G\ge2h$ this follows at once. Otherwise $G>h$ as checked below.
The function $\Psi(u)=hu^2/(u-h)$ decreases on $(h,2h]$ with
$\Psi(W)=Q$. Using $G-G_0=(-rI_A+\lambda I_B)/(rd)$ for
$G_0=h/r$ and subtracting $\Psi(G_0)$ gives
$$
 \Psi(G)-h^2/(pr)=K(rI_A-\lambda I_B),\qquad
 \lambda=\theta(2h-pr)-r,\qquad
 K=\frac{h^2}{p v}-\frac h{rd},
$$
where
$v=d(G-h)=hp-I_A-[1+\theta(p-2h)]I_B$.
The [fixed interval certificate](verify.py) proves
$$
                  v>0,\quad K>0,\quad A>K,\quad B+\lambda K>0.
$$
In particular the coefficient to pay on $I_A$ is $rK$. Omitting
$r$ in the subtraction would give a false identity. The interpolation
check below includes this factor. Since $A>K>rK$, (4) proves $Q\ge\Psi(G)$ and so $G\ge W$.
In particular there is a target crossing at least $bSp_0$.

## 4. Sharpness and limits

Every target with crossing mass $C$ has cost $h+ab-2C$.
The preceding sections prove (1). We have $X\ge p_0$ since
$X(1-X)=h+(1-S)X\ge h/S$ and $X\le1/2$.
Thus $aY\le bSp_0$ implies $a r_0\le bX$ and $X\ge a$.
The first example in Theorem 1 has maximum degree $Y$ and attains
crossing $aY$ by choosing $a$ mass in the $X$ part. Conversely
$bSp_0\le aY$ implies $bX\le a r_0$ and $p_0\le a$.
In the second example, the crossing mass as a function of $x$
(the mass of the target's smaller part in the $p_0$ class) is
$S[x(r_0-a+x)+(p_0-x)(a-x)]$, convex on $[0,p_0]$.
Its maximum is $bSp_0$. Both examples have edge density $h$
and degree square $hS$. The equality families may tie.

In a finite graph the chosen top set can split at most one vertex
block. Rounding it to the nearest allowed target toggles at most
$1/(2n)$ pair mass, and at integral target it can be taken whole.
All upper arguments pass to atomless kernels, for example by sampling
finite graphs, keeping triangle-freeness and taking limits of the two
moments and the prescribed-size minimum edit. The latter is continuous
in cut distance because the crossing integral on every fixed set changes
by at most the cut norm, uniformly before taking the supremum.
Here one may use the standard graphon sampling theorem (Lovász,
*Large Networks and Graph Limits*, graphon sampling convergence).
At boundary parameters, the strict scalar comparisons persist for
convergent samples. Equivalently, take limits of the finite cut
statistics before the displayed tests. All underlying inequalities
are closed after clearing positive denominators. At $m=0$ the limit
has $i=0$, $pr=h$ and a complete crossing graph up to vanishing edit.
The same sampling argument provides triangle-free finite sequences
approaching both equality families.

## 5. Without a defect cap

To prove (2), $i\le1/4-h\le.01$ by using the neighborhood of a
maximum-degree vertex. Indeed its independent neighborhood of mass
$u$ leaves internal mass $i'$ with $h+i'\le u(1-u)$ by the degree
sum in the complement. Hence $m\le.02$. Also $p\ge.4$ since
$pr\ge h$. When $p\le a$, the top $b$ mass on the $r$ side already
crosses at least $bH/r\ge2ah$. When $p\ge a$ and $p\le H/(2h)$
take the top $a$ mass on the $p$ side. Otherwise
$0\le t=1/2-p\le .01/.48$.

On either side $Z$ of mass $z$ opposite mass $w$, choose $a$ mass
with weight proportional to $1-\theta_Z j$, where
$\theta_Z=\min(5,(z-a)/(2I_Z))$ and the second term is omitted at
$I_Z=0$. The weights are feasible since $5\sqrt{.02}<1$. As before,
top selection guarantees at least $2ah$ crossing if
$$
              \theta_Z(4h-w)I_Z\ge i+(2z-1)h.
$$
If neither side is truncated at a value below 5, add the two tests
and use $5(4h-r)>2$ to obtain at least one success. A truncated
smaller side succeeds since $(4h-r)(p-a)/2>.01$. For a truncated
larger side,
$$
 (4h-p)(r-a)/2-2ht
  =\big[(4h-1/2)(1/2-a)-at+t^2\big]/2>.01 .
$$
This proves (2). The constant balanced example has degree $2h$
everywhere and supports an independent set of mass $a$.

## 6. Exact interval instructions

Run **python3 -BS verify.py** and compare [replay.log](replay.log).
Only integers and standard-library fractions are used. These tests
certify the numerical inequalities, with the analytical steps above
as mathematical input. They are not a formal kernel proof.

As a separate algebra check, the script expands the substitution in
(3), the row recombination, the alternative bound in §2, the
subtraction with $\Psi$ in §3, and the truncated-side identity in §5.
It clears denominators and evaluates both sides on integer Cartesian
grids. For instance, writing $U=dG$, the key §3 identity reduces to
$$
 prU^2-hdv=(hrd-pv)(rI_A-\lambda I_B).
$$
Both sides have individual degrees at most $(4,2,2,2,2)$ in
$(p,h,I_A,I_B,\theta)$ after substituting $r=1-p$, so the indicated
$5\times3^4$ evaluations prove polynomial equality by univariate
interpolation in each variable. The other grids use the same
degree-plus-one rule, with degrees read off from the products.

The discriminant check uses the intervals $[.1945,.24]$,
$[.24,.245]$ and $[.245,h_*+.00215]$. For the last, substitute
$h\le h_*+.00215-\sigma$ in $1-4h-2\sigma/.245$, minimized at
$\sigma=.00215$. For the others substitute their right endpoint for
$h$ and left endpoint in the denominator. In all cases $Y>.506$.

For §3 take 1686 closed intervals $[L,U]$ of width $.0001$
covering $[.264,.4326]$. Check each threshold piece separately,
using either valid assignment at shared endpoints. Write
$r_-=1-U$, $r_+=1-L$, $z_-=Lr_+$, $z_+=Ur_-$, $s=.00215$.
Start $M=r_+(1+r_+)s/(.1945-s)$ by the product estimate. In each
of six passes on (3) use the lower coefficient
$$
 \eta=L-M/r_-
 -\sqrt M\left[(1-2L+\sqrt{2M})/r_-+
                    (\sqrt{2M}-1+2U)_+/L\right].
$$
If positive, replace $M$ by $\min(M,s/\eta)$. Radicals are rounded
up at $10^{-8}$ by integer square roots. Then
$h\in[J,Z]=[\max(.1945,z_--M),z_+]$. Skip an empty interval.
For $A,B$ bound $P$ below using lower masses and upper $M,\sqrt M$.
Use $2J(1-2U)/Z$ for the positive correction and $-2(1-2L)$ for
the negative one. For $v$ use
$$
 JL-s\max(1,1+\theta(U-2J))\le v
 \le ZU+s\max(0,\theta(2Z-L)-1).
$$
Thus $K$ is at least $J^2/(U v_+)-Z/[r_-(r_--2\theta s)]$ and
at most $Z^2/(L v_-)-J/r_+^2$. For $\lambda$ use
$\theta(2J-Z)-r_+$. Multiply by the lower endpoint of $K$ for
nonnegative price, by the upper otherwise. These are fixed endpoint
tests on continuous intervals, without any candidate search.
