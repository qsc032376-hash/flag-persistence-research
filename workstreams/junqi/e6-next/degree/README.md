# A two-sided degree price for E6

**Conclusion.** Let P be a cap on normalized maximum original degree,
independent of the chart coordinate of the same name. All orders satisfy
the indicated limiting upper bounds on the closed ranges in
[replay.log](replay.log). In particular, maximum degree at most $.405$
suffices with **no density condition**. At maximum degree at most
$7/16$, density at most $.19656$ suffices. Both give strict separation
from $B_0=.04372729422144104836<B_*$, with the comparison certified
[here](../../e6-final/BENCHMARK.md). These are subregions. In the
global chart the two orientations taken together give smaller upper
bounds on rows 28 through 36 than in the original
[ledger](../../e6-final/ledger.csv). **All nine rows remain OPEN.**

The proof uses an incidence cost on a vertex cover of the current
live graph. Charging both endpoints at the same degree cap loses a
positive term when the cover is small. Keeping the second endpoint's
smaller cap recovers that term explicitly. There is no assumption
that the original graph is bipartite or that live degrees are uniform.

## 1. Same-history convention

Keep the original triangle-free graph $H$ and the actual suffix,
including the labels. For any fixed cut, retain both inserted internal
edge sets, their counts, the two unions of their endpoints, and the
inserted crossing pairs. Each update adds one specified pair and
changes only the corresponding sets. In particular no insertion on
the second side means its active set is unchanged. All snapshot
bounds below are inequalities on this same history. We integrate
majorants and make no assertion that separate extremizers can be joined.

Use vertex units $1/n$, unordered edge units $1/n^2$, and write $h$
for the original mass. At post-insertion time $T$ the current graph
has mass $T$. Its live edges are the inserted original edges still in
no triangle. Let $L$ be their mass, $g_v$ their normalized degree and
$m_v$ one minus the normalized current degree, including a self
omission. Use $\int$ for vertex averaging. Thus
$$
 \int m=\mu=1-2T,\qquad \int g=2L,\qquad
 g_v\le\min(P,1-m_v).
$$
Each live pair $vw$ has disjoint current neighborhoods, so
$m_v+m_w\ge1$. The following argument applies at $T\ge1/4$.
For $L=0$ the caps below are immediate, so suppose $L>0$. Take
$0<P<1/2$ and write $l=L/P\le1/2$.

## 2. Cover and endpoint prices

Take a minimum-omission vertex and write $z=\min m\le\mu\le1/2$.
Its omitted set $C$, of mass $z$, covers all live edges since two
neighbors cannot form a live edge. Thus $z\ge l$ and
$g_v\le z$ off $C$. Even without using this latter cap, pricing each
positive live incidence by $(m_v-z)/g_v$ gives
$$
               \mu\ge z+(1-2z)l\ge2l(1-l).                 \tag{1}
$$
Indeed, the summed price at any live edge is at least $(1-2z)/P$,
and vertices of zero live degree have nonnegative unspent cost.

For $z\le P$ put
$$
 \lambda=(P-z)^2/z,\qquad K=(1-2z+2\lambda)/P.
$$
Price a live incidence by $(m_v-z+\lambda 1_C(v))/g_v$. Within $C$
the two prices sum to at least $K$. For an edge from $v\in C$ to
$w\notin C$ put $y=1-m_v$. Then $m_w\ge y$ and the sum is at least
$$
       \frac{1-y-z+\lambda}{\min(y,P)} + \frac{(y-z)_+}{z}.
$$
This decreases up to $z$, has derivative
$1/z-(1-z+\lambda)/y^2\le0$ from $z$ to $P$ because
$z(1-z+\lambda)-P^2=z(1-2P)\ge0$, and is nondecreasing thereafter.
At $P$ it equals $K$. Summation therefore gives
$$
 \mu\ge z-\lambda z+K L
 = (1+2P)z-z^2-P^2+(1-4P)l+2lP^2/z=:J(z).                 \tag{2}
$$

Fix any rational $0<c<P$ with $c(1+2P-2c)\ge2P^2$. If
$c\le l\le P$, the function $J$ is increasing on $[l,P]$.
Indeed $J'(z)=1+2P-2z-2lP^2/z^2$ is concave there. At $l$ its
nonnegativity follows from the condition on $c$ because
$x(1+2P-2x)$ increases up to $P$. At $P$ it is $1-2l\ge0$.
When $z\ge P$ the first bound of (1) is at least $J(P)$.
Consequently in either case
$$
      \boxed{\mu\ge J(l)=2l(1-l)+(P-l)^2}\qquad(c\le l\le P). \tag{3}
$$

## 3. Exact integral

Set $s=P(1-P)$, $t_c=1/2-s$, $t_1=s+(1-P-c)^2/2$. For
$T\ge t_c$ inequality (1) implies $l\le P$, so (3) applies whenever
$l\ge c$. Inverting yields
$$
L\le
\begin{cases}
 P(1-\sqrt{4T-1})/2,&1/4\le T\le t_c,\\
 P(1-P-\sqrt{2(T-s)}),& t_c\le T\le t_1,\\
 Pc,&t_1\le T.
\end{cases}
$$
In the last range, $l>c$ would contradict (3).
Also $L\le\min(T,h)$. To use the formula for limiting degree
bounds, take subsequences converging in the maximum original degree
and use caps tending to $P$ from above if necessary. Equivalently,
pass (1) and the summed prices to the limit first, with any limiting
$L>0$ ensuring $z\ge l>0$. This gives exactly the displayed continuous
bounds, including the rational endpoints.

For an upper original density $r$, replace $r$ by $\min(r,P/2)$.
All uses have $Pc\le r$. Let $t_h$ be the crossing of $r$ with the
displayed decreasing cap. The integral through $t_h$ is at most
$r t_h-r^2/2$. Put $a=1-2P$ and $b=1-P-c$. Use primitives
$$
 U(x)=P(x^2/2-x^3/3)/4,\qquad V(x)=P((1-P)x^2/2-x^3/3)
$$
on the first two pieces in coordinates $T=(1+x^2)/4$ and
$T=s+x^2/2$, respectively. If $r\ge P^2$, set $d=1-2r/P$,
$t_h=(1+d^2)/4$ and add $U(a)-U(d)+V(b)-V(a)$. Otherwise
$d=1-P-r/P$, $t_h=s+d^2/2$ and add $V(b)-V(d)$.
Finally add $Pc(t_s-t_1)$ and the static tail from $t_s$.

For the tail use the [direct price proof](../STATIC.md) or Gruslys and Letzter,
[Theorem 3](https://arxiv.org/abs/1605.00528), with the
[static integral derivation](../../e6-final/envelope/README.md).
For any rational $u>1$ chosen with $t_s=T(u)\ge t_1$ this gives
$$
 T(u)=\frac{u^4-u^2+2u}{2(1+u^2)^2},\qquad
 \int_{t_s}^{1/2}L\,dT\le
 \frac{\arctan(1/u)}{32}
 -\frac{3u^7+11u^5-43u^3+48u^2-3u}{96(1+u^2)^4}.
$$
The integral here and above is understood as an upper bound for the
limsup of slot integrals. Put each post-insertion $L$ on its slot
of width $1/n^2$ and extend by zero through $1/2$. The integral
equals the normalized score. At any fixed interior time the assigned
time tends to that time, hence the bounds hold for the pointwise
limsup. Bounded reverse Fatou gives the claimed score comparison.

## 4. Combining the two chart orientations

For global rows 28–36 use the [structural certificate](../../e6-final/structural/README.md)
and its [rational density inputs](../../e6-final/structural/bounds.json).
The small orientation has maximum degree $p\le P=7/16$. In the
large orientation $p\ge p_0=9/16$. For $z_0=p_0(1-p_0)$ and
lower bin faces $D_0$ and $\sigma_0$, the structural proof gives
$$
 h\le z_0-p_0D_0,\qquad
 z_0(h-4h^2-\sigma_0)\ge
 ((2p_0-1)h+(h+D_0-z_0)_+)^2 .
$$
Indeed $p(1-p)\le z_0$ and internal mass is
$h+D-p(1-p)\ge0$. The second bound follows by enlarging the
nonnegative left factors of structural (5) and decreasing the
nonnegative terms inside the square. Above $1/8$ the left side
decreases while the right side increases. Each large-orientation
trial $r$ in the script therefore bounds $h$ by direct substitution.
Use $rT(u)-r^2/2$ plus the static tail in this orientation.
Outside the archive's density floor the prior
[low-density upper](../../e6-final/domain/) is smaller than every
combined upper. Neither orientation needs a relaxation of the
archive's positive $\sigma$ gate.

## 5. Replay

Run from this directory, or copy these three files to an empty directory.

```sh
python3 -BS verify.py > actual.log
diff -u replay.log actual.log
```

The only nonrational term is bounded above by the alternating
arctangent series through $k=60$ inclusive, with error at most
$u^{-123}/(123\cdot32)$ in the score. Each printed score numerator
includes a final ceiling to units $10^{-15}$. No time-window
discretization or extra rounding debit is needed. The first table
checks the fixed $(P,c,u,r)$ inputs independently of any chart.
The second checks the displayed bounds conditional on the
structural density inputs, whose source certificate should also be
replayed in an integrated run. There is no optimization in this script.
