# H40 · Exact omission costs up to the first priority crossing

[Round VII](../round-7/HOLES7.md) obtained an exact formula under
40% column support. We charge an additional inversion region at the
**later** rank. This allows essentially the full first column pool
and part or all of its descending continuation. The rate bound also
controls delayed fills when the column support is unrestricted.

The statements concern asymptotic designated scores, including
arbitrary chronological suffixes. We use a proper split, smaller side
$A$ of mass $a$, larger side $B$ of mass $b=1-a$, $z=ab$. Let $D$
be the cross omission mass, $h=z-D$, $\kappa=D/z$. Write $k,l$ for
a.e. upper bounds on the original row and column omissions as fractions
of the respective opposite sides, and $m$ for the decreasing rearrangement
of column omissions in relative column mass, so $\int_0^1m=\kappa$.
The score bounds allow weighted omissions. The rank conclusions use
a binary prefix. No assertion concerns arbitrary Betti extensions.

## Theorem

Set
$$
 c=(a/b)^2,\qquad Y_*=\frac{1+\sqrt{1-3c/4}}2.
$$
Use any row below. All decimal endpoints are exact, and the aspect
intervals are closed except at $1/2$. Caps can be decreased. If
several rows apply take the largest $Y$.

| $a$ | $k$ | $l$ | $Y$ |
|---|---:|---:|---:|
| $[.42,.45]$ | .10 | .10 | .79 |
| $[.45,.46]$ | .10 | .10 | .77 |
| $[.46,.47]$ | .10 | .10 | .70 |
| $[.47,.48]$ | .10 | .10 | .60 |
| $[.48,.49]$ | .10 | .10 | .45 |
| $[.49,.50)$ | .10 | .10 | $2.5\sqrt{1-2a}$ |
| $[.42,.49]$ | .04 | .04 | $Y_*$ |
| $[.43,.48]$ | .05 | .05 | $Y_*$ |
| $[.46,.48]$ | .06 | .06 | $Y_*$ |
| $[.42,.48]$ | .025 | .23 | $Y_*$ |
| $[.43,.48]$ | .03 | .23 | $Y_*$ |
| $[.43,.45]$ | .015 | .24 | $Y_*$ |

For a fill $f$ let $d_f$ be the mass of originals already dead there,
in whole-space units. Put $S_I=(a^2+b^2)/2$ and
$$
 U_Y=F(a)-D^2/2-\frac{zb^2}2\int_0^Y v^2m(v)\,dv,\qquad
 E_Y=z S_I\int_Y^1m(v)\,dv.
$$
Then every order and the optimized value satisfy
$$
 \boxed{q\le U_Y-.01\int_{\rm fills}d_f\,df,\qquad
                    U_Y-E_Y\le V_W\le U_Y.}                  \tag{1}
$$
Within each stated cap and aspect range $D>0$ gives strict exclusion
for **all orders**.
If $m=0$ a.e. above $Y$, the value is exactly $U_Y$, and every
optimizer fills first up to null sets. At **every minimizing rank**
of such a binary prefix, $\delta=0$. Thus with $D>0$,
$$
      \delta<D^2/2+H_r+L_r+B_*-F(a).                          \tag{2}
$$
This last test is sufficient only. [A connected example](HOLES8_BOUNDARY.md)
outside the caps violates (2) at every minimizing rank despite
arbitrarily small $D$. A [different completion](HOLES8_REPAIR.md)
recovers an all-order strict gap throughout that example family.

For instance at $a=\alpha_*$ we have $Y_*>.87$. Omit the product of
a .23 row set with the first .01 columns. On the next .84 columns
omit a cyclic band of width .02 after rescaling that group to a
unit circle, comparing each column's coordinate to the row coordinate
modulo one. Row omissions are at most $.01+.84\cdot.02=.0268$.
The formula is exact with $m=.23$ on the first .01 and $.02$ on
the next .84. No alignment assumption with the band enters the bound.

## Proof of the rate bound

Use the real history and the common labels of
[CONTACT §§1–2](../contacts/CONTACT.md). Internal radii are $x,y$
at installed masses $a^2x^2/2,b^2y^2/2$, with $U=1-x$, $V=1-y$,
$P=UV$ and $dT=a^2x\,dx+b^2y\,dy$. In cross units write $\ell$
for live originals, $M$ for unfilled holes, $W_d=1-\kappa-\ell$
for dead originals. The contact identity gives
$$
 q\le F(a)-D^2/2+z\left[\int(\ell-P)dT-I-z\int W_d\,d(-M)\right].
                                                               \tag{3}
$$
In $I$, the split debit on $dy$ is $H_a(x)=a^2x(3/4-x)_+^2/3$.
For $0\le y<Y\le Y_*$ use
$$
 \pi(y)=\begin{cases}3/16&y\le3/4,\\ y(1-y)&y>3/4,\end{cases}
 \qquad \Delta(y)=\pi(y)-3c/16>0 .
$$
An earlier $x$-rank through $3/4$ and this later $y$-rank incur
inversion cost $b^2\Delta(y)$ per unit area. At the vertical
increment take the entire available
$b^2\Delta(y)\min(x,3/4)\,dy$ from precisely these pairs.

Why is it free? Start from [directional contact caps](../refinement/asymmetric_caps.md),
sections on instantaneous bounds, allocating order losses and uniform
verification only, **before** the cubic reservation. The directional
rates there price $\ell-P$ by a multiple of $M$, the current split
cost and selected inversion rectangles. All inversions used there
have **earlier** coordinate strictly above $3/4$, including both
lagging-clock reserves. Therefore the new payment is disjoint even
for $y>3/4$. We retain the old horizontal estimates everywhere and
replace selected vertical estimates, never adding two split charges
on a vertical increment. All pre-cubic trim, strip, strong-degree
and reserve estimates apply for $k,l<1/2$ subject to the individual
scalar tests. See also the application beyond .10 in
[Round VII §2](../round-7/HOLES7.md). The new potential tests below
recheck both reserves and the entire accumulated fee.

### A vertical replacement

Write $G(y)=\int_y^Y m(v)\,dv$ for $0\le y\le Y$. Let $x+t,y+s$
be the actual active row and column fractions. Active columns have
live mass $L_B$ in cross units. Inactive columns together contain
at least $G(y)-ls$ original omissions by rearrangement. On removing
the active rows one loses at most $k(x+t)$ of that lower bound.
Adding the inactive rectangle, the active row contribution of at
most $k(x+t)$ and $L_B$ gives
$$
 \ell-P+G(y)\le 2kx-(V-s-2k)t-(U-l)s+L_B.
$$
If $V-s\ge2k$ discard the $t$ term. Otherwise bound lives on all
inactive columns together by $V-s-G(y)+ls$, giving
$x(V-s)-(U-l)s+L_B$ for the same left side. Thus
$$
 \ell-P+G(y)\le x\min(2k,V)-(U-l)s+L_B.
$$
The column strip estimates are $L_B\le 2ls+M$ and, for $y>k$,
$L_B\le l(y+k)s/(y-k)$. These follow from the active internal
nonincidence and strong-column counts in the cited proof. Hence
whenever $U\ge3l$,
$$
 \ell-P+G(y)\le x\min(2k,V)+M\,1_{\{y(U-2l)\le kU\}}.         \tag{4}
$$
At appended zero-credit increments with $U\ge3l$ this also follows
directly from $G(y)\le lV\le P$.

Since $m$ is decreasing and its integral is at most $k$,
$G(y)\le\min(k/Y,l)(Y-y)$. Define
$$
 X(y)=\frac{y\min(k/Y,l)(Y-y)}{\Delta(y)}.                     \tag{5}
$$
The scalar tests for our table are
$$
 X(y)<\min(3/4,1-3l,x_{\rm cap}),\qquad
 y\min(2k,1-y)\le\pi(y)-c[X(y)/2-X(y)^2/3] .                 \tag{6}
$$
Here $x_{\rm cap}=.75,.275,.20$ respectively for symmetric caps,
$l=.23$ and $l=.24$. If $x\ge X(y)$ the fresh inversion debit
alone pays $b^2yG(y)\,dy$. Keep the old estimate for $\ell-P$.
If $x<X(y)$, use (4) instead. The two debits
$$
 H_a(x)+b^2 x\Delta(y)=b^2x[\pi(y)-c(x/2-x^2/3)]
$$
pay $b^2yx\min(2k,V)$ by (6) since $x/2-x^2/3$ increases up to
$3/4$. Only the indicated fee on $M$ remains. For $y\ge Y$ keep
the old vertical estimate. This proves an additional integrated
loss $b^2\int_0^Y yG(y)\,dy=b^2\int_0^Y v^2m(v)\,dv/2$, provided
the replacement fees fit.

### Accumulated fees and exact replay

[holes8.py](holes8.py) regenerates all estimates with integers and
rational arithmetic. Its scalar part subdivides $y$ into intervals
$[u,v]$ of width at most $.001$ split at $3/4$. Bound $c$ at the
upper aspect endpoint. For fixed $Y$, use numerator at most
$v\min(k/Y,l)(Y-u)$ and denominator at least $\pi(v)-3c_{\max}/16$.
For $Y=Y_*$ use its upper enclosure in that numerator below $3/4$,
since $\min(k/Y,l)(Y-u)$ is nondecreasing in $Y$. Above $3/4$
cancel $Y_*-y$ in (5) to get
$\min(k/Y_*,l)y/(y+Y_*-1)$ bounded using $u$ and the **lower**
enclosure for $Y_*$. Integer square roots give the two enclosures
with outward allowance $10^{-8}$. The second test uses
$v\min(2k,1-u)$ and $\pi(v)$. For the near-half row, $Y<.354$
and
$$
 X\le lY^2/[4(3/16)(1-c)]\le .10(2.5)^2(.51)^2/[4(3/16)]
 =867/4000 ,
$$
which directly suffices. No division by zero occurs at a balanced
split, which is outside this table.

For the path check, use the rate and reserve routines of
[asymmetric.py](../refinement/asymmetric.py) with $N=200$ and
$S=10^6$. Both reserve triples in each receipt are in units $1/N$.
Take the vertical fee maximum with one on cells that may need it in
(4). With lower grid indices $i,j$, $u=N-1-i$, include
$i\le Nx_{\rm cap}$ and $(u-2Nl)j\le uNk$. Indeed the switch
threshold $kU/(U-2l)$ decreases in $U$ for $U>2l$, and a cell
reaching $U\le2l$ passes the inclusion test automatically. The
symmetric .10 path certificates work also for the smaller symmetric
caps since the switch region only shrinks. Only the indicator fee is
enlarged, with the actual smaller caps retained in (5)–(6).

On each grid edge require the greater adjacent directional rate times
the clock length, bounded with the upper side mass. Use the larger
incoming requirement at each node and interpolate bilinearly in
$(x^2,y^2)$. Each slope interpolates two valid slopes, bounding
both simultaneous and single-clock increases, including tangential
motion on faces. The upper corner potential of each noninitial cell
is compared with lower bounds on $zW_d$ using lower radii, as in the
cited uniform verification. In the initial cell both fees are at
most two, giving accumulated cost at most
$(a^2+b^2)\max(x,y)^2$. Compare this with
$z(1-2\max(k,l))\max(x,y)$ for $\max(x,y)\le1/N$. Every test
bounds cumulative charges before a fill by $.99 z W_d$ at that
fill. The worst rounded-up ratio in the noninitial cells is
$.988202$. Integrating over the actual fills by Tonelli pays the
fees on $M$ with at least $.01$ left from the debit in (3).
See the [receipts](certificates/holes8.log).

The proof uses actual nested internal graphs and active sets, also
on windows with an idle coordinate. As in CONTACT §1, increasing
conditional pair kernels of the same integral agree a.e., and the
marked triangle constraint by conditional independence enforces all
live and missing degree tests. The clocks are absolutely continuous
in whole event time, including their monotone square roots by
integration away from zero and passage to zero. Retaining cut labels
in the [marked reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
transfers the upper to finite sequences with this limiting split.
No exact finite identity is asserted.

## Sharpness and the onset of deficiency

Fill first and use the full split's pooled merge with columns sorted
in decreasing original omission degree. Break ties by fresh uniform
keys. Through $Y_*$ the column priority is at least the maximal
row priority, so all those columns activate before any row. Thus
compared with the full split, the first $Y$ of columns lose exactly
$zb^2\int_0^Y v^2m(v)\,dv/2$ of internal credit. The rest lose at
most $E_Y$, bounding each omitted original's credit by all internal
time. This uses the actual complete crossing after the fills and the
nested clique order of [Round VII §3](../round-7/HOLES7.md).
Sampling that order realizes the lower limit. This proves (1).
When $E_Y=0$, equality forces $d_f=0$ a.e. Since
$d_f\ge z\max((1-2k)x,(1-2l)y)$, all fills precede both internal
clocks at any optimum, modulo null sets.

For the binary rank problem let $p$ be feasible and
$P_F=\int_{\rm fills}p_f$. Sorting by these prices guarantees
$h-p_f$ credit at each fill, giving extra credit at least $p_f-d_f$
there over the rank lower bound, as in Round VII (6). Thus
$$
 Q(r,p)=h^2/2+h(1/2-h)-\int p\le U_Y-.01 P_F,\qquad
 P_F\le100(E_Y+\varepsilon)
$$
for every $\varepsilon$-optimal pair in the second inequality.
If $E_Y=0$ every minimizing rank admits minimizing prices with all
fills free, by [Round VI §4](../round-6/DEATH_RANK_DUAL.md).
The triple constraints then force each internal price to its
endpoint cap or higher. The caps with free fills are feasible,
so $\delta=0$, proving (2) on the exact domain.

There is a further necessary condition beyond that domain. At a
joint minimizer write $j_i(t)$ for the opposite mass of originals
incident to $i$ of rank above $t$. For arbitrary $\xi_A,\xi_B>0$
put
$$
 R_\xi=\int_0^h [a|\{i\in A:0<j_i(t)<\xi_A\}|
                  +b|\{i\in B:0<j_i(t)<\xi_B\}|]\,dt .
$$
Then
$$
 \delta\le R_\xi+100(a/\xi_A+b/\xi_B-1)_+ E_Y.                \tag{7}
$$
Indeed clip internal prices to the caps. Their integrated advance
is $\delta+P_F$. For almost every time $t$, orient each advanced
internal pair toward an endpoint $i$ with $T_i>t$. When
$j_i(t)\ge\xi_A$ on rows, every partner at a price below $t$
forces a product of that partner set with these surviving columns
into the holes of price above $t$, by the triple constraints. Thus
its partner mass is at most $|\{f:p_f>t\}|/\xi_A$ by Fubini, using
only crossing holes for $f$. Integrate over row centers of mass at
most $a$ and bound the thin centers trivially by $a$ partners each.
Transpose and integrate in time, then subtract $P_F$. This proves
(7). In particular a deficiency bounded away from zero as $E_Y$
tends to zero requires a nonvanishing measure of **thin** surviving
stars for each fixed sufficiently small cutoff. There is no uniform
rate here for $R_\xi\to0$ over different inputs. Nor does the
counterexample outside the caps settle (2) for global maximizers.
