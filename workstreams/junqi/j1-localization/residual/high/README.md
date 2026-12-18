# H2 · A neighborhood cap for high triple mass

**J1-20261214-2137-Q-relief, Junqi.** Start at
e02bfead6f00f03b0db98f5f36fe38df9dcf72a4 (PR 9).
The [production audit](AUDIT.md) records the two pinned predecessor
branches and the separate replays. This note strengthens their cutoff
by using original edges **inside** each current neighborhood, then
interpolating the two endpoint prices together.

**Theorem (analytical reduction and rational certificate).** For every
sequence of triangle-free designated originals on $n\to\infty$ vertices,
with arbitrary chronological completions, write $q$ for total designated
lifetime divided by $n^4$ (post-insertion convention). Then
$$
 \liminf \sigma\ \ge\ .040875
 \quad\Longrightarrow\quad
 \limsup q\ \le\
 \frac{7411741102959366727}{169500000000000000000}
 < .0437272942214410-2\cdot10^{-7}\le B_*-2\cdot10^{-7}.             \tag{1}
$$
Use the [restricted benchmark](../../../BIPARTITE_RESULTS.md)
and the Gruslys–Letzter static theorem as in the audit.
There is no prescribed edit or density condition. No optimality or
Betti transfer assumption enters the proof.

The extension is nonvacuous inside the assigned moment region.
For $h=.196$ and $.040875\le\sigma<.040899$, put $S=1-\sigma/h$.
Since $4h<S<1$, choose $p(1-p)=h/S$ and take the bipartite kernel
constant $S$ on the cross rectangle. It has density $h$ and
$\int f^2=hS$. For example $\sigma=.04088$ gives $V=.001456$.
Throughout this interval $V>4\cdot10^{-11}$. Also
$0<|h-\alpha_*(1-\alpha_*)|\le s=D_*\le1/4$, hence $\sigma>s^2/9$.
Finite triangle-free samples realize these limiting moments by
convergence of edge and two-star densities. The score conclusion
on the new strip uses all orders, with no claim of global separation.

## 1. A constraint from the inactive neighbors

Use unordered masses. At an actual suffix snapshot of time $T$, let $f$
be the original degree, $m$ one minus current degree (diagonal included),
and $g$ the degree of current live original edges, all in vertex mass units.
Set
$$
 h=\tfrac12\int f,\quad V=\int(f-2h)^2=h-4h^2-\sigma,\quad
 L=\tfrac12\int g,\qquad \mu=\int m=1-2T.
$$
Here $\sigma$ is the one-edge original triple mass with denominator
$n^3$, by disjointness of original neighborhoods across every original
edge. All quantities and inequalities below refer to one fixed graph
at this snapshot.

For any vertex of omission $x=m(v)$ write $C$ for its current
nonneighbors, including itself. Its current open neighborhood
$P=C^c$ contains no live edge. In particular $C$ covers every
live edge, and Cauchy–Schwarz applied to the centered indicator
of $C$ gives
$$
                L\le \int_C f\le 2hx+\sqrt{Vx(1-x)}.              \tag{2}
$$
Moreover each live neighbor of $v$ has no current neighbor anywhere
in $P$, since such an adjacency would make a triangle through $v$.
All original edges in $P$ thus lie on at most $1-x-g(v)$ mass.
If $e(B)$ denotes internal original mass on $B$, then
$$
 h-\int_C f=e(P)-e(C)\le e(P)\le (1-x-g(v))^2/4
$$
by Mantel. This proves
$$
 g(v)\le G(x)=1-x-2\sqrt{\big[h(1-2x)-\sqrt{Vx(1-x)}\big]_+}.   \tag{3}
$$
This uses the mass of inactive neighbors even when the chosen vertex
is incident to many original edges that have died. The estimate also
holds with a common thinning of the live graph, though none is needed
in the new certificate.

## 2. Pricing a whole continuum of endpoint pairs

Fix a lower bound $z\in[.3,.5]$ on all omissions, a positive $\lambda$
and a center $c$. Give each vertex cost $m-z+\lambda(f-c)^2$.
For an endpoint with omission at least $y\ge z$ and $0\le g\le U$
we can pay price $a\ge0$ per live incidence if
$$
     a\min(d,U)\le y-z+\lambda(d-c)^2\qquad(d\ge0).              \tag{4}
$$
Indeed put $d=f$ and use $g\le f$. Two exact scalar tests suffice.
The range $d\ge U$ requires $aU\le y-z+\lambda(U-c)_+^2$.
This also checks the endpoint $U$ of the remaining quadratic on
$[0,U]$. Its value at zero is nonnegative. If its stationary point
$c+a/(2\lambda)$ lies below $U$, also require
$a(a+4\lambda c)\le4\lambda(y-z)$. These are precisely the integer
assertions in **price**, independently of how a candidate was obtained.
The centers used are positive. If an upper formula for $g$ is nonpositive,
use $U=0$.

Orient each live edge by increasing omission, and let $x$ be the first
omission clipped above at $1/2$. Current open neighborhoods are
disjoint across a live edge, so the two omissions dominate $x$ and
$1-x$. Divide $[z,1/2]$ into cells of width $\Delta=1/5000$ with
$z$ itself a grid point. At node $w$ use the union
$[a,b]=[w-\Delta,\min(1/2,w+\Delta)]$ enclosing both incident cells.
In the following formulas $\underline h$ is a density lower bound and
$\overline V$ a variance upper bound shared by a group of cells.

* Use $U_2=b$ for the second live degree because $f_2\le1-m_2\le x$.
* For the first, let
  $R(t)=\underline h(1-2t)-\sqrt{\overline Vt(1-t)}$.
  If a lower bound on $R(b)$ is positive, take
  $U_1=1-b-2\sqrt{R(b)}$ rounded **up** and clipped below at zero.
  Indeed $R$ decreases on $[a,b]$ and $1-t-2\sqrt{R(t)}$ increases
  there. Its derivative is at least $-1+2\underline h/\sqrt{R(t)}$
  since $R'(t)\le-2\underline h$. This is positive as
  $1-2a\le .4004<4\underline h$ and $\underline h\ge.1945$.
  Otherwise take $U_1=1-a$. If the first omission exceeds half then
  $x=1/2$ and only this latter case is used.

Compute (4) for $(y,U)=(w,U_1)$ and $(1-w,U_2)$, getting prices
$a_1(w),a_2(w)$. Take $K_z$ to be the minimum of the price sums at
all nodes $w\in[z,1/2]$, capped down at 10. For an interior $x$, take
the two linearly interpolated prices between its bounding nodes.
Each endpoint cap at **both** nodes holds throughout the cell. Thus
each actual endpoint receives no more charge than its vertex cost,
because (4) in the form $a g\le y-z+\lambda(f-c)^2$ interpolates
linearly in $a,y$ at fixed $f,g$. Each price sum is at least $K_z$.
At $z=1/2$ use its single node.

Prices may vary among the edges at a vertex. The **largest** of them
times its live degree still fits its cost. Summing over the graph yields
$$
                K_z L\le \mu-z+\lambda[V+(2h-c)^2].              \tag{5}
$$
The endpoint interpolation preserves the pairing $x,1-x$, without
assuming the cap (3) itself to be monotone across the whole interval.

## 3. From conditional prices to unconditional live mass

Fix a closed density cell $[l,r]$ with variance upper $v$. Set
$$
 B_z\ge 2rz+\sqrt{vz(1-z)},\qquad
 F_{\lambda,c}\ge\lambda\left(v+\max\{(2l-c)^2,(2r-c)^2\}\right).
$$
If $L>B_z$, (2) forces every $m\ge z$, since the right side of (2)
increases up to $1/2$. So for every price pair (5) applies. Form
$$
 M_z=\max_{\lambda,c}(z-F_{\lambda,c}+K_z B_z)
$$
using the $K_z$ belonging to each price pair, and retain the maximizing
$K_z$. Thus, for a known $\mu\le\mu^+$, either of the following
gives a rigorous upper cap.
$$
 \begin{array}{ll}
 \mu^+\le M_z &\Longrightarrow L\le B_z,\\
 \mu^+> M_z,\quad K_z>0 &\Longrightarrow
                     L\le B_z+(\mu^+-M_z)/K_z .
 \end{array}                                                     \tag{6}
$$
For the first line one needs $K_z>0$ or $B_z\ge h$. When $z<1/2$,
one of the two endpoint differences $y-z$ is at least $\Delta$ on
every node. Its price is positive by the candidate formula below.
For $z=1/2$ one has $B_z\ge h$. The second line follows by considering
$L>B_z$ and rearranging (5). This deduction does not mix different
centers' budgets.

The integer implementation stores $M_z$ in units $10^{-16}$,
initialized to zero. A zero entry can never be used in the
first line here ($\mu^+>0$), nor in the second when $K_z=0$.
Sweep time cells in order of increasing $\mu^+$. At each step move
forward through $z$ until the first test in (6) passes, with a sentinel
cap $r$ at the end. Also use the second test at the preceding node if
present and its $K_z>0$. The sweep uses no monotonicity in $z$.
Any missed improvement only gives a weaker valid upper bound.
Always intersect with $L\le r$.

## 4. Closed input ranges and integration

Pass along a score-limsup subsequence with $h,\sigma$ convergent. For
the limiting lower threshold in (1), the admissible variance obeys
$V\le h-4h^2-.040875$. The right side decreases throughout $h\ge.1945$.
Starting at $.1945$, use 2,685 consecutive closed cells of width
$.0000015$. In each take the left endpoint in this formula, rounding
up. Stop at the first negative upper bound. Every eight successive
cells share one table of endpoint prices using the first lower density
and first variance upper, including the final shorter group.
The omission and fee tests use the individual density cells.
Prices use all 20 choices $\lambda=2,3,4,5$ and
$c=.34,.35,.36,.37,.38$.

At a fixed limiting time take a further subsequence attaining the
pointwise limsup of live mass. If this limit exceeds $B_z$, there is
strict slack in (2) for all $m\le z$ eventually, so all omissions exceed
$z$. Bounds on $g$ derived at the limiting inputs hold within $o(1)$
uniformly over the nodes and vertices, by continuity of (3) and the
finite grid. This remains true when a bound is zero. Prices are capped
at 10 individually, so applying (4) within this error increases the
summed vertex costs by $o(1)$. Passing to the limit proves (5) and (6)
at the closed boundary. This argument does not assume that the finite
triple masses eventually exceed their liminf.

Use the [static integration formula](AUDIT.md). On $1\le u\le1.6$
take 12,000 consecutive cells of width $1/20000$ in the static parameter.
For each use $\mu^+$ from the left endpoint and $E^-$ from the right.
With cap $U$ from (6), the cell contributes certified loss at least
$\Delta T^-(E^--U)_+$. Add the prefix loss $(1/4-r)^2/2$ and use
zero further loss after $u=1.6$. For $h\le.1945$ the single small-density
test in the audit already gives loss above $.0016541$.

### Rounding specification

[extension.cpp](extension.cpp) uses $P=10^8$ per unit of degree and
$W=10^{10}$ per unit of time. Every radical is an integer ceiling checked
by squaring. Subtract one from a positive ceiling to obtain a lower bound
when needed. In **cap**, $P^2R(b)$ uses an upper inner square root, then
a lower outer square root to bound $P U_1$ above. In evaluating $P B_z$
both radical and final division are rounded up, as is the fee. The
suggested price before truncation at 10 is
$$
 \begin{cases}
 (y-z)/U,&0<U\le c,\\
 2\sqrt{\lambda(y-z+\lambda c^2)}-2\lambda c,
                &U>c,\ \lambda(U^2-c^2)\ge y-z,\\
 [y-z+\lambda(U-c)^2]/U,&\text{otherwise for }U>c.
 \end{cases}
$$
All are rounded down. In the middle case the ceiling-minus-one for the
square root costs at most $2/P$ in price. Each proposed price before
rounding with $y-z\ge\Delta$ is at least $\Delta$ (minimize (4)'s
cost divided by $\min(d,U)$ with $U\le1$), giving strict positivity
even after rounding. The second test in (6) rounds the excess up.

The **times** function computes $1-2T$ directly as a rational. The previous
endpoint floor plus one gives an upper bound used for $\mu^+$, rounded
up again to degree units. The lower time width is half the difference
of the left floor and right ceiling in omission units $1/W$, rounded
down. The $E^-$ value is floored in units $1/P$. The accumulated loss
is a lower bound in units $1/(PW)$. With the hardcoded ranges, table
products fit signed 64 bits. In particular the quadratic assertions use
at most $10(10+4\cdot5\cdot.38)P^2<2\cdot10^{18}$. Time products and root
radicands widen to signed 128 bits before multiplication and stay below
$10^{33}$. Losses are nonnegative and bounded by $PW$.
The replay requires assertions and uses undefined-behavior sanitization.

## 5. Result and limitations

Run **python3 -BS verify.py** here (Python 3, C++17 with 128-bit
integers and undefined-behavior sanitizer, GNU timeout). The replay
needs no repository files outside this directory. [Actual log](replay.log).
The smallest certified loss over the static upper occurs at the cell
starting at $.19662250$ and equals
$1649941870446214/10^{18}$. Subtract it from $1/48+355/(113\cdot128)$
to obtain (1). The checks use strict rational comparison to the
benchmark lower bound. This is an analytic proof using exact scalar
and finite-cell computation. Neither the external theorem nor the
continuous argument has been formalized here.

The interval $[.040875,.040899)$ is added to the closed previous high
tail. For $\sigma<.040875$ this table alone gives no general exclusion.
One may intersect the surviving conditions with H1, the annulus theorem
and the structural tests. Adding their loss terms directly to the
static loss would require a separate disjointness proof.
