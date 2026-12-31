# H50 · An incomplete core with a linear exterior budget

## Theorem

Take an asymptotic triangle-free designated prefix with a partition
$A,B,E$ of whole masses
$$
 u\in[.432,.433],\quad b\in[.567,.568],\quad 0<e=1-u-b\le10^{-9}.
$$
In the retained core $A,B$ assume relative cross omissions on
**both** sides at most $\epsilon=10^{-5}$. Write $z=ub$,
$D$ for unordered core cross omissions and $H=z-D$ for the core
original mass. The caps imply no internal originals in the core.
For a.e. exterior vertex require original degrees into $A,B$
at most $.20,.05$ respectively, in whole units. Write $P_B$
for originals between $E,B$, $I$ within $E$ and $P$ for all
originals touching $E$. No further incidence or independence
assumption is made.

Then with $F$ the [complete profile](../../BIPARTITE_OPTIMUM.md),
$$
\begin{split}
 V_W\le F(u)&-D^2/2-D(ue-P)-.0928e^2-.001P_B\\
             &+.256I+eP+P^2/2 .                               \tag{1}
\end{split}
$$
In particular the following are **CLOSED-ALL**.

* For $P\le.025e$ the loss from $F(u)$ is at least
  $D^2/2+.407De+.003e^2+.001P_B$, using $I\le e^2/4$.
* For $I=0$, $P\le.05e$ it is at least
  $D^2/2+.382De+.041e^2+.001P_B$.

The caps bound relative omissions pointwise, not by $e$.
No ordering of $D$ and $e$ is assumed. In particular the core
can have fixed positive omission mass as $e$ decreases.
This extends the [R9 alternative completion](../round-9/COMPLETION9.md)
in a new direction. At $D=0$ the R9 constants on its stated
domain are slightly stronger. At $e=0$ use [R8](../round-8/HOLES8.md).

## One rank and its internal activation comparator

First work on a binary presentation. Use unordered mass throughout.
Fix any feasible ranks and prices $r,p$ from
[R6 (1)–(2)](../round-6/DEATH_RANK_DUAL.md). Original rank has
uniform mass on $[0,H+P]$ and $p=0$ on originals. Every witness
of $ij$ original has $\max(p_{ik},p_{jk})\ge r_{ij}$ a.e.
The guaranteed score is
$q=(H+P)^2/2+\int_{\rm suffix}(H+P-p)$.
Apply the continuous monotone map
$\chi(l)=|\{g\text{ core original}:r_g\le l\}|$ to all these
inequalities. Write $v_g=\chi(r_g)$, $p'_f=\chi(p_f)$.
Core original ranks are uniform on $[0,H]$. Thus at compressed
price $t$, the live core graph $\{v_g>t\}$ has mass $H-t$.
For this comparison install pairs with price at most $t$,
including all originals. No live edge has a common installed
neighbor. This follows for all thresholds simultaneously off the
null set of violating triples. The same upper bounds apply to a
partial installation at a price tie.

Sort **core internal** events $AA,BB$ by $p'$ with diffuse
ties. Parameterize by internal event mass $S$ and let $x,y$
be the relative radii of installed internal sets, of masses
$u^2 x^2/2,b^2 y^2/2$. They give a continuous monotone path
from $(0,0)$ to $(1,1)$. Write $S_0=(u^2+b^2)/2$.
In this path put
$$
 w=z(x+y-xy),\quad T(S)=D+p'(S),\quad
 Z_\pm=\int_0^{S_0}(\pm(T(S)-w(S)))_+\,dS,\quad
 \mathcal F=\int_{\rm core\ holes}p'_f\,df .
$$
Here $Z_+$ measures delay and $Z_-$ measures apparent advance
against the first-endpoint activation curve. The *actual*
guaranteed core credit per internal event is $z-T(S)$.
No endpoint union is replaced by a clique in the actual history.

Use a comparison complete split $A$ versus $B\cup E$, with
$E$ activated first and then the core in the radius path order.
Let $J\ge0$ be its shortfall from $F(u)$ and $K_B=\int w b\,dy$.
This path is a legitimate monotone activation curve, even if
both radii vary, by the [pooled identity](../contacts/CONTACT.md)
or staircase approximation. With
$$
 K_l=\int_{A\cup B}p'_{li}\,di,\quad C_{EE}=\int_{EE}p',\qquad
 R_g=|\{f\text{ suffix}:p_f<r_g\}|
$$
for exterior vertices $l$ and exterior originals $g$, respectively,
exact expansion gives
$$
\begin{split}
 q={}&F(u)-J-u^2e^2/2-ue^3/6
       -D^2/2-D[e(u+b)+e^2/2] \\
     &-\mathcal F-Z_++Z_- - C_{EE}
       +\int_E(K_B-K_l)+P^2/2+\int_{\rm ext.orig.}R_g .       \tag{2}
\end{split}
$$
Indeed in the prefix separate $H^2/2+HP+P^2/2$. Adding
provisional core credit $HD$ for fills gives $z^2/2-D^2/2$
from $H^2/2+HD$, corrected by $-\mathcal F$. The term $HP$
and provisional credit at exterior suffix events total
$H[e(u+b)+e^2/2]$. Compare with the full prefix $(z+ue)^2/2$,
$EB$ events of credit $z-w$, $EE$ events totaling
$ze^2/2+ue^3/6$ and internal events of credit $z-w$.
This gives (2). The strict receipts $R_g$ use the original
uncompressed clocks, including exterior interactions hidden
by compression.

At threshold $t$ after all ties, almost every active row
(one with positive installed internal degree) has live column
degree at most $\epsilon b$ since each internal neighbor misses
every live column. The analogous statement holds on $B$.
The active fractions dominate the radii by capacity. Hence
$t\ge (1-2\epsilon)z\max(x,y)$, since the initial degrees
were at least $(1-\epsilon)$ times the opposite mass. Thus
the internal event mass through $t$ is at most
$S_0[t/((1-2\epsilon)z)]^2$. Separate the receipts in (2):
$$
 \int R_g\le (e+D)P+.256I+\int_E R_l^*,
 \qquad R_l^*=.256\int_{N_l}(v_{li}/z)^2\,di.               \tag{3}
$$
Here $N_l$ consists of the original neighbors in the core.
Events with an exterior label or a core fill account for the
first term. Internal core events against $EE$ originals use
$S_0<.256$. Against each spoke they have $p'\le v_{li}$,
so use $S_0/(1-2\epsilon)^2<.256$.

## Two charges on the same history

[The clock proof](CLOCK10.md) gives two alternatives.

* If the internal curve has a point with one residual fraction
  below $.001$ and the other above $.16$, then
  $J>2\cdot10^{-6}$ and $Z_-\le.13\epsilon$.
* Otherwise $Z_-\le.55\mathcal F$.

If $J+Z_+\le ez$ we must be in the second alternative and
[the weighted contact proof](SPOKES10.md) gives
$$
 \int_E(K_B-K_l+R_l^*)+.001P_B
 \le ebD+.8(J+Z_+)+.2\mathcal F+(.0004+8e)e^2.              \tag{4}
$$

For $J+Z_+>ez$ the same left side is at most
$e[bz+.20\cdot.256+.001\cdot.05]<.89ez$.
A root meeting both sides has each degree at most the opposite
vertices' omission cap by triangle-freeness, so its total
degree is also below $.20$. This crude charge uses at most
$.89(J+Z_+)$ in the second alternative. In the first,
$.13\epsilon+.89ez<.9J$ absorbs it **and** $Z_-$.
Consequently, in all cases, (2)–(4) give the right side of
(1) with the extra deductions
$$
                -.1(J+Z_+)-.2\mathcal F-C_{EE}.              \tag{5}
$$
Indeed $u^2/2-.0004-8e>.0928$. The padded part of the contact
integral costs at most $ebD$. Combining it with the negative
$-D[e(u+b)+e^2/2]$ and the $DP$ in (3) leaves
$-D(ue-P)-De^2/2$. This sign is useful at every ratio $D/e$.
The only shared fill charge is the sum of the $.55$ and $.2$
allowances. Taking the rank supremum proves (1).

## Full Hall loss retained

If all exterior originals are spokes into $B$, use the original
proper completion $(A\cup E)\mid B$ of aspect $a=u+e$ with total
holes $D_{\rm all}=D+eb-P$. For each rank $r$, using the original
endpoint order for $Q_r^+$, [R9 (2)](../round-9/HALL9.md)
(the identity from R6, valid on any proper cut) now yields
$$
 F(a)-Q_r^++H_r+L_r+D_{\rm all}^2/2-\delta(r)
 \ge F(a)-F(u)+D^2/2+.382De+.041e^2+.001P .
$$
To see this take the price supremum at that rank after dropping
(5). The $J$ in (5) belongs to a **different** cut and can
depend on the prices. No positive fraction of the original
order loss has been discarded. In particular at $D=0$ this
remains consistent with the [connected counterexample](../round-8/HOLES8_BOUNDARY.md).

## Limit convention and boundaries

For clarity, (1) extends to weighted graphons, while the fixed
rank statement is binary. All estimates in the binary proof
hold also with $\epsilon$ increased to $.00001001$ as checked in
[the scalar reader](completion10.py). Sample the marked law,
including the cut, as in [R9 lifting](../round-9/LIFT9.md).
The three part masses and all named edge masses converge. After
normalizing sampled vertex weights within their parts to the
desired masses, every sampled degree into each part differs from
its conditional mean by $o(1)$ uniformly with high probability
by conditional Hoeffding and a union bound. The enlarged caps
therefore hold in the core. Delete excess spokes to reach the
two exact exterior caps, per side, with overshoot bounded per
vertex by the largest sampled part weight. Total discarded mass
is $o(1)$. The block lift preserves the disjoint comparison lower
bound up to $o(1)$ and demotion costs at most half the discarded
mass. Thus (1) follows by passing to the limit and imposing the
extra $P$ bounds only at the end. The finite step-kernel upper
has the post-insertion correction of R9 lifting (1).

For an explicit nonempty family take $u=.4325$,
$b=1-u-e$, and omit a cyclic band of fraction $10^{-5}$ of
each core row and column by relative coordinates modulo one.
Join every exterior vertex to the same $.05$ mass of columns
and take no exterior internal originals. This has $P=.05e$
and $D=10^{-5}z$, with no regularity needed on the overlap of
the spokes with the omissions. A much larger single row
omission need not be covered even at the same $D$. The proof
uses the cap at active vertices and in the opposite-side
deadline constraints. It does not cover general concentrated
holes, arbitrary split ratios, or fixed-prefix Betti extensions.
