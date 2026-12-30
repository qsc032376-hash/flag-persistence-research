# H12 · An anchored bipartite extension by a second pass

**Theorem.** Let $H$ be a triangle-free designated prefix on
$n\ge10^6$ vertices. Write $h=|E(H)|/n^2$ and $m=4/11$. Start
from **any** bipartite terminal graph of the removal procedure
in [CORE](../contacts/CORE.md) with retained mass $r$. Assume
$$
 h-\frac{m(1-r)}{2n}\ge c=.1997 .
$$
For each of the following targets the procedure below retains an
induced bipartite subgraph of $H$ containing that terminal graph,
of order at least $Rn$ and with minimum degree greater than
$\beta$ times its own order.

| $R$ | $\beta$ |
|---:|---:|
| .55 | .313 |
| .5841 | .295 |
| .598 | .288 |

The initial terminal graph may be smaller. The second pass restores
vertices using their actual degrees into the growing induced graph.
The conclusion does not assert an improvement at a fixed minimum
degree of $4/11$. It gives an anchored core with a different minimum
degree. Without a minimum degree or anchoring, a larger but weaker
induced bipartite set is elementary. For a uniformly sampled edge
the expected sum of its two normalized degrees is at least $4h$ by
Cauchy. The neighborhoods of the endpoints are disjoint independent
sets.

## Procedure and shared budget

Stop if $r\ge R$. Otherwise let $p\le q$ be the two masses of a
proper bipartition of the initial terminal graph, in whole-graph
units. Set
$$
 k=1-2m,\quad \rho=(c-m/2)/(k/4)=1967/7500,\quad
 d=\frac{k}{4}(r^2-\rho),\quad
 \delta=q-r/2,\qquad D=d-\delta^2 .
$$
Write $D_C$ for the initial core's missing mass inside its crossing
rectangle. For each removed vertex $v$ let $s_v$ be the mass of
still-to-be-removed vertices including itself at the moment of
removal, and $t_v$ its normalized degree in the remaining graph.
The removal deficiency is $\xi_v=m(r+s_v)-t_v\ge0$. Counting
each removed edge once, and using $pq=r^2/4-\delta^2$, gives
$$
 D_C+\frac1n\sum_v\xi_v
 =pq+\frac m2(1-r^2)+\frac{m(1-r)}{2n}-h\ \le\ D.               \tag{1}
$$
In particular $D\ge0$ and $r\ge\sqrt\rho>.512$.
Set $\epsilon=10^{-6}$ and fix the whole-graph degree threshold
$$
 \eta=mr-\sqrt{kD}-\epsilon.
$$
Starting from the initial retained graph, adjoin **any** outside
vertex of degree greater than $\eta n$ into the currently retained
set. Stop when the mass reaches $R$. We prove that the bipartition
always extends and that a premature stop is impossible.

## Two estimates on the threshold

Use the elementary inequality
$$
 a r-b\sqrt{r^2-\rho}\ \ge\ \sqrt{\rho(a^2-b^2)}
 \qquad(a>b\ge0),
$$
which follows by squaring and completing a square. Applying it to
$a=m,b=k/2$ gives $\eta\ge\sqrt{1967/66000}-\epsilon>.17263$.
Write $L=1/2+2m$. Cauchy gives
$\delta+2\sqrt{kD}\le\sqrt{(1+4k)d}$. Thus
$$
 2\eta+r-q
 \ \ge\ \sqrt{\rho[L^2-(1+4k)k/4]}-2\epsilon
 =\sqrt{1967/5500}-2\epsilon>.598 .                            \tag{2}
$$

Next let $U=q-mr=kr/2+\delta$. We show
$$
 \eta+r-U-D/U>.598 .                                           \tag{3}
$$
To verify this uniformly, split at $\delta=.02r$. In each row
use the indicated $A$ and lower bound $u$ on $U/r$.

| Range | $A$ | $u$ | $C$ below |
|---|---:|---:|---:|
| $\delta\le.02r$ | .03 | $k/2$ | $.02-J(.02)^2$ |
| $\delta\ge.02r$ | .023 | $k/2+.02$ | $1/(4J)$ |

Put $J=1/u+k/(4A)$ and $w=Jk/4$. The positive terms obey
$\sqrt{kD}+D/U\le Ar+JD/r$ by a square. Also
$\delta-J\delta^2/r\le Cr$ by monotonicity on the first range
and the parabola maximum on the second. Hence
$$
 \eta+r-U-D/U
 \ge (L-A-C-w)r+w\rho/r-\epsilon
 \ge 2\sqrt{(L-A-C-w)w\rho}-\epsilon>.598 .
$$
The [exact checks](extension.py) include positivity of both
coefficients and the final strict inequalities.

## Extending the same cut

Suppose the current set consists of the initial graph and restored
labels of mass $g<R-r$. All edges of the induced graph cross the
current cut by induction. Let $v$ be a candidate. As $g<.086<\eta$,
it has a nonempty neighborhood in the initial graph. If this meets
both initial sides in masses $x,y>0$, then $x,y\le U$. Indeed a
contact on one side has more than $mr$ neighbors on the other,
none of which can be a contact of $v$. The missing rectangle
between the contacts gives $xy\le D_C\le D$. Thus
$(U-x)(U-y)\ge0$ implies $x+y\le U+D/U$. Even adding $g$ to
this bound cannot give degree above $\eta$ by (3).

Name the unique initial side seen by $v$ the first side, and
let $g_1,g_2$ denote the restored masses on the first and second
sides. If $v$ has a neighbor $w$ among the second side's restored
vertices, then $w$ has more than $\eta$ neighbors in mass on
the current first side by its admission and the induction hypothesis.
The first-side neighbors of $v$ have mass greater than $\eta-g_2$.
By (2), $2\eta-g_2>q+g_1$, so these two neighborhoods intersect.
This contradicts triangle-freeness. Accordingly all current
contacts of $v$ lie on the first side, and assigning it to the
second preserves the cut. The argument preserves every label
already admitted.

## Excluding premature termination

Suppose no vertex can be added while $r+g<R$. Every outside
vertex now has degree at most $\eta$ into the retained set.
For any integer number of the **last** outside vertices in the
original deletion order, of total mass $b$, let $T$ be this set.
At the original deletion times, the remaining neighbors of $T$
outside the enlarged graph can only be in $T$. The edges to the
enlarged graph charge at most $\eta b$ in total, and the induced
edges in $T$ charge at most $b^2/4$ by Mantel. In the threshold
sum, $(1/n)\sum_{v\in T}s_v\ge b^2/2$. Consequently (1) yields
$$
 D\ \ge\ \frac1n\sum_{v\in T}\xi_v
 \ \ge\ (mr-\eta)b-\frac k4 b^2 .
$$
The maximizing mass $b_*=2(mr-\eta)/k$ is at most
$\sqrt{r^2-\rho}+2\epsilon/k<1-.598$, so enough outside
vertices are available. Use $b=\lfloor nb_*\rfloor/n$.
The displayed right side is at least
$$
 \frac{(\sqrt{kD}+\epsilon)^2}{k}-\frac{k}{4n^2}>D .
$$
This contradiction also handles $D=0$. The final mass is at most
$R+1/n$ whenever any addition occurred. Old vertices retain
degree above $mr$ and all additions retain degree above $\eta$,
giving the asserted relative minimum degrees. No degree of the
full graph substitutes for a degree at its specified stage.

## Transfer and limits

For sequences of normalized prefix scores with liminf at least
$B_*$, [CORE](../contacts/CORE.md) and its low-density argument
imply the theorem's hypotheses eventually for every initial
$4/11$ peeling. The same holds for actual **full free graphs**
of Betti sequences reaching that liminf, uniformly over coefficient
fields by CORE §5. For either sequence, a subsequence with $h$
tending to a value at most $.1997$ is excluded by the demotion
argument, so the $O(1/n)$ correction in the hypothesis is harmless.
For $V_W\ge B_*$, apply the result to realizing finite prefixes
and retain initial and enlarged side labels as vertex marks on a
common atomless extension, as in CORE §4. Stars with retained
leaves pass the closed limiting minimum-degree inequalities.
The restored vertices need not be interchangeable in the original
edge filtration. The argument changes no edge order.

## The staged version

Apply the identical admission rule to the terminal graph from
[the decreasing cutoff](CORE_OPTIMIZATION.md). Suppose the underlying
order has $n\ge10^6$, the terminal graph is bipartite and
$h-4/(11n)\ge.1997$. The target is now $R=.6175$ with
$\beta=.276$. When $r<R$ the final deletion cutoff is $m=10/29$.
In the formulas above set $\rho=.55433^2$, $k=1-2m$,
$L=1/2+2m$ and retain $\epsilon=10^{-6}$.
In (1) define $\xi_v$ by the actual stage's cap minus the
remaining degree. The sum of caps is at most
$L_{\rm peel}(.7462)+m(.7462^2-r^2)/2+4/(11n)$ where
$L_{\rm peel}$ is the integral in the staged proof. Consequently
the left side of (1) is still at most
$k(r^2-\rho)/4-\delta^2$, by rounding the staged square **down**.
In the final contradiction all actual caps are at least $m(r+s_v)$.
These are the only two places that use the previous thresholds.

With $\eta_0=.17069$ as the strict lower bound for $\eta$, use
$A=.039,.032$ in the two rows of (3) respectively. The second
part of [extension.py](extension.py) checks the same inequalities
with $.6175$ on the right, the available outside mass and
$\eta_0>.276(R+10^{-6})$. Thus the result holds also for this
larger anchored extension. This conclusion applies eventually to
both kinds of sequences in the staged theorem and, with the same
closed limiting convention, to the retained labels on an extension.
