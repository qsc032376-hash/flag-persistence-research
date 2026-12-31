# H38 · Ordering deaths by the events they force

## 1. Exactness at every joint minimizer

Use the [Round VI rank theorem](../round-6/DEATH_RANK_DUAL.md) for
a binary triangle-free designation $W$ of unordered mass $h>0$.
The suffix set $E$ has mass $S=1/2-h$. Work on standard atomless
spaces with common pullbacks allowed. Original ranks $r$ push
original mass to Lebesgue measure on $[0,h]$. Prices $p$ in $[0,h]$
are zero on originals. Require
$$
           r_{ij}\le\max(p_{ik},p_{jk})\qquad(ij\in W)        \tag{1}
$$
almost everywhere on triples. Joint optimality means minimum
$\int_E p$ over both variables at this fixed prefix. The score
guarantee is $h^2/2+hS-\int_E p$.

**Rigidity.** At any joint optimum the price law $\beta$ has full
support on $[0,h]$ and no atom except possibly at zero. Write
$B(x)=\beta([0,x))$. Sort by price with private tie breakers. For
suffix birth time $b_e$ in suffix mass units, maximal original
death tag $D_g$ and cumulative death mass $d(t)=|\{g:D_g\le t\}|$,
almost everywhere
$$
 D_g=B(r_g),\qquad r_g=d(D_g),\qquad p_e=d(b_e),\qquad
 r_{ij}=\operatorname{ess\,inf}_k\max(p_{ik},p_{jk}).         \tag{2}
$$
Indeed $D_g\ge B(r_g)$ by (1). The integral of the right side is
exactly $hS-\int_E p$ by Fubini. A strict excess on positive mass
would beat the optimum. The [window theorem](../round-5/ZERO_DEFECT.md)
makes the attaining death law atomless, so $B$ has no constant
interval. An atom of $\beta$ at positive price would leave a
positive interval with no deaths after some deaths had occurred,
impossible by the adjacent-window theorem there, even for a final
plateau. Inversion now gives the middle claims, including a possible
free initial interval. Strict excess in the last formula would allow
survival over the intervening positive price mass. At unrestricted
attainment the initial plateau too is excluded there.

Conversely, almost everywhere on events
$$
 p_{ik}=\operatorname{ess\,sup}
 \{r_g:\ g\text{ opposite }ik\text{ in a triangle and }
                     p_{\rm other}<r_g\}.                     \tag{3}
$$
Use both possible original legs and the third label, with zero
default. If there is positive slack, clip a positive set of prices
to a common rational strictly between the bounds. Restrict the
selection to pairs between disjoint independent classes by the
[countable coloring](../round-6/COUNTEREXAMPLES.md) and dyadic
splitting. No constraint can use two clipped legs, since the
opposite endpoints would lie in one independent class. Thus (1)
still holds and cost drops. This proves (3) even for a price
minimizer at a fixed trial rank.

## 2. Secondary reconstruction is attained

Write $T_i=\operatorname{ess\,sup}_{ij\in W}r_{ij}$ with empty
supremum zero, and $t_{ij}=\max(T_i,T_j)$. There exists a joint
optimum minimizing $\Gamma=\int_E(t-p)$ among joint optima. Among
these there exists one maximizing the ranked comparator $Q_{\rm v}$
over uniform vertex ranks consistent with $T$, allowing measurable
orders of ties on extensions. Thus among minimum-advance solutions
one can also **maximize** $L_r^{\rm all}$ since
$V_W=Q_{\rm v}-L_r^{\rm all}+\Gamma$. We do not interchange the
two optimizations.

Use the [marked representation inputs](../round-6/PROOF_DEPENDENCIES.md).
Store the binary flag and pair marks $r,p$, vertex upper bounds
$T\in[0,h]$ and uniform vertex ranks $v$. Set unused marks to zero.
Impose (1), $r_{ij}\le\min(T_i,T_j)$ on originals and
$(v_i-v_j)(T_i-T_j)\ge0$ on pairs. These restrictions, the marginals
and the optimal integral price are closed in the compact space of
dissociated exchangeable laws. Keep $W$ by fixing all original
sample laws. Minimize the continuous functional $\int_E(t-p)$ there
and then maximize $Q_{\rm v}$, continuous because the independent
vertex ranks have no ties.

In an exchangeable representation the pair coins are independent
given the vertices. By binary graphon identification the flags
are deterministic on a common extension. The closed constraint (1)
holds on each product of conditional supports for almost every
triple. Replace each event price by its conditional infimum.
Keep original ranks random for now. Sorting still guarantees the
strict successes tested against these ranks by finite sampling,
since all forbidden triples remain null. Hence integral price
cannot have decreased. Prices were already conditionally deterministic.
The proof of (2) applies with random ranks. The actual deterministic
death tag dominates $B(r_g)$ even with the rank coin, and equality
of integrals forces equality almost surely. Full support makes
$B$ injective. Thus ranks too are conditionally deterministic.
This avoids assuming an arbitrary pair coin can be encoded by
independent vertex labels.

If the stored bound $T$ exceeded the true last rank on positive
mass, a positive set would have bounds above some rational level
and true horizons below it. Its within-set suffix mass is positive
by Mantel. Replacing $T$ by true values would strictly decrease the
first functional, after reranking vertices if necessary. Hence the
compact optimum uses genuine horizons. The formula for $\Gamma$
follows from the slot theorem and (3).

## 3. Exact exchanges and a continuous decomposition

For each triple of (1) assign its obligation to a suffix leg with
$p_e\ge r_g$. Use any measurable choice invariant under swapping
the original endpoints. Write $\xi$ for the resulting incidence
measure (unordered original times third label). Its marginals are
absolutely continuous by Fubini. It can be singular on the product.

For $Y\subset W$ let $N(Y)$ be the positive-density support of the
event marginal from $Y$ and $d_0(Y)=|N(Y)|$. This coverage function
is monotone, submodular and continuous under increasing unions.
Neighborhoods preserve countable unions and the neighborhood of
an intersection lies in the intersection. Given any rearranged
ranking, set each price to the essential supremum of assigned
ranks, zero by default. This is feasible by disintegration. For
the initial optimum it recovers $p$, since prices can only fall.
Consequently
$$
 S_x=\{g:h-r_g<x\},\quad
 b(x)=d_0(S_x)=\beta((h-x,h]),\qquad
                 \int_E p=\int_0^h b(x)\,dx .                \tag{4}
$$
Here $b(x)$ denotes a coverage curve. The chain runs in
**decreasing** death rank. The same area formula holds for
rearranged chains after recomputing assigned prices. Thus the
old chain minimizes area for **every** compatible assignment,
with the same continuous curve $b$ by (2) and the open left
endpoint in (4).

Work in any window of length $m$ preceded by $P$ on this chain.
Use the ground set of originals in the window and
$$
 d_1(Y)=d_0(P\cup Y)-d_0(P),\qquad b_P(x)=d_1(S_x^P),
 \qquad 0\le x\le m,
$$
where $S_x^P$ is its initial segment of length $x$. Only the
events already counted by $P$ are subtracted. All assignments,
including those to later windows, are kept. For the whole chain
take $P=\varnothing,m=h$.

For $\lambda\ge0$ minimize $f(Y)=d_1(Y)-\lambda|Y|$.
A minimizer exists modulo null sets. Choose sets with errors
$\le2^{-j}$. Each finite tail union has error at most the sum
of errors by submodularity. Pass to infinite tail unions by
continuity from below and to their decreasing intersection by
monotonicity of $d_1$ and continuity of mass. The error is zero.
Unions and intersections of exact minimizers then give largest
and smallest ones by approaching the extremal masses.

**Exchange theorem.** Stably moving any minimizing $Y$ to the
front of this window in decreasing-rank order, then recomputing
prices, preserves the optimal score. The smallest and largest
minimizers are already initial segments of the old order. Hence
$$
 \boxed{\min_Y[d_1(Y)-\lambda |Y|]
       =\min_{0\le x\le m}[b_P(x)-\lambda x].}                \tag{5}
$$
The minimum on the left is independent of the compatible assignment.

**Proof.** Let $a,z$ be the accumulated masses of $Y$ and its
complement along the old chain, ending at $y=|Y|$ and $m-y$.
The restricted prefixes $A_a,B_z$ come from quantiles of the
atomless rank. The path is absolutely continuous, $a+z=x$.
Put $u(a)=d_1(A_a)$ and $v(z)=d_1(Y\cup B_z)-d_1(Y)$.
Then $d_1(A_a\cup B_z)\ge u(a)+v(z)$ by submodularity.
The new path, first $Y$ then its complement, gives equality on
this surface. The old area minus the new one is at least
$$
 \begin{aligned}
 &\int v(z)\,da-\int [u(y)-u(a)]\,dz\\
 &=\int [v(z)-\lambda z]\,da+
   \int [f(A_a)-f(Y)]\,dz\ \ge0.                              \tag{6}
 \end{aligned}
$$
Use $\int z\,da=\int(y-a)\,dz$ and minimality for the two brackets.
Integration is against the continuous mass coordinates, so jumps
of coverage functions need no density assumption. Optimality forces
equality in (6) and in the integrated submodular bound. If $Y$
is smallest the second bracket is strictly positive whenever
$a<y$, forbidding complement mass there. For the largest the
first bracket is strictly positive when $z>0$, with the same
conclusion. This includes the empty and full choices. Either
positive integral in (6) on a trial order would certify an
improvement by that one exchange.

There is also a direct adjacent-block test without minimizing $f$.
For two consecutive blocks $A,B$ the exact old area in their
window is $\int d_1(A_a)\,da+\int d_1(A\cup B_z)\,dz$.
It cannot exceed $\int d_1(B_z)\,dz+\int d_1(B\cup A_a)\,da$.
Neither test resamples the graph inside a window.

### Reconstructing at neutral cost

The exchange theorem is a tool for changing the actual optimizer.
Put $j(Y)$ equal to the unordered suffix mass incident to at least
one vertex of positive degree in $Y$. Then $j(S_x)$ is the mass
of $t_e>h-x$, up to null sets, by Fubini. Hence
$$
 \Gamma=\int_0^h j(S_x)\,dx-\int_E p.                         \tag{7}
$$
For any exchange in (5) its change is exactly the area difference
for $j$, readily computed before finding any new chronology.
At a secondary minimizer of §2 every such change is nonnegative.
When zero, the change in $Q_{\rm v}$ cannot be positive at the
further optimum of §2, even after the best feasible tie ordering.
These claims use (2) for the new optimal pair. A new feasible
ranking alone would not guarantee that it is realized.

For example, take $\lambda$ such that the largest and smallest
minimizers differ by two exchangeable blocks, here meaning that
either block together with the smallest set is minimizing. On
their combined window set $j_1(Y)=j(P\cup Y)-j(P)$. If $A$
then $B$ are these two blocks in the original order, the change
in $\Gamma$ on switching them is
$$
 \int[j_1(B\cup A_a)-j_1(A_a)]\,da
 -
 \int[j_1(A\cup B_z)-j_1(B_z)]\,dz .
$$
A negative value gives a strictly smaller advance with no score
loss. This conditional rule does not guarantee such blocks exist.
In particular the [strict separation theorem](../round-6/COUNTEREXAMPLES.md)
forbids cleanup to zero on every incomplete positive-density
bipartite prefix.

## 4. A simultaneous capacity law

Let $\phi$ be the lower convex envelope of the continuous
nondecreasing $b_P$ on $[0,m]$, with slope $w=\phi'$ almost
everywhere. Choose a nondecreasing representative of this slope.
The envelope is nondecreasing and continuous through the endpoints.
Indeed its lower horizontal support is zero, and the endpoint values
are those of $b_P$ by taking chords or the closed convex hull of
its graph. Convexity and lower semicontinuity give continuity there.
Thus $w\ge0$ is integrable with integral $b_P(m)$. Write $x(g)$
for position in the window, measured from the late end.

**Simultaneous Hall theorem.** For every compatible assignment in
§3 and every measurable $Y$ in this window,
$$
           \int_Y w(x(g))\,dg\le d_1(Y).                       \tag{8}
$$
Equality holds on the full window. There are fractional matchings
of arbitrarily close to the full mass with the original marginal
dominated by $w\,dg$ and the event marginal by one on the window's
newly covered events. Matchings are densities on the assigned
incidences. They may depend on the assignment.

To prove (8), let $S(\lambda)$ be the largest minimizer of (5).
It is the prefix ending at the rightmost minimum of
$\phi(x)-\lambda x$. Indeed the extreme points of an exposed face
of the convex hull belong to the compact graph, and (5) identifies
the extremal masses. These prefixes are nested in $\lambda$ and
contain exactly the positions with $w\le\lambda$ up to null sets.
Use a finite mesh $0=\lambda_0<\cdots<\lambda_n$.
For successive prefixes $A\subset B$,
$$
 d_1(Y\cap B)-d_1(Y\cap A)
 \ge d_1(A\cup(Y\cap B))-d_1(A)
 \ge \lambda_{i-1}|Y\cap(B\setminus A)|.
$$
Use also the last prefix to the full set with coefficient
$\lambda_n$. Sum and take refining dyadic meshes of increasing
range. Monotone convergence gives (8). The matching statement
uses the [measurable cover proof](../round-6/DEATH_RANK_DUAL.md)
with these capacities, discarding the zero-density positions.
For clarity, a supply subset on the positive-density side sees
precisely the neighborhood used in (8), outside $N(P)$.
A cover omitting that subset has to pay the whole neighborhood.
Thus the least cover cost equals total weighted supply. Restricting
to $w>0$ gives absolute continuity of incidence marginals relative
to the capacities, as required by that proof. On letting the
matching error tend to zero both marginal deficits tend to zero
in total variation. Existence of an exactly saturating density
is unnecessary.

In fact, for a subset $X$ of the newly covered events define
$F(X)$ to be the originals in the window having a positive measure
of third labels for which **all eligible legs** lie in $X$.
Then
$$
                 |X|\le \int_{F(X)}w(x(g))\,dg.                \tag{9}
$$
Assign outside $X$ whenever possible, applying the rule on every
triple of the window. Earlier assignments stay fixed. In fact
$N(S_x)=\{p>h-x\}$ modulo null sets at each cut since every compatible
assignment recovers the same individual optimal prices. In particular
the new event set itself, its curve and the slopes stay fixed under
reassignment. Now (8) on the complementary originals
proves (9). If $X$ lies between two independent classes there can
be at most one leg in $X$ on such a triangle. Thus only strict
one-leg obstructions can supply it. This is stronger than noting
a positive measure of blockers for each individual price. It
prices the whole union, including at singular times of the
original death clock.

A useful numerical consequence at a **global** optimum is
$$
 w\le\frac{1-8C}{8C}\quad\text{on the full chain},\qquad
 |F(X)|\ge\frac{8C}{1-8C}|X|.                                \tag{10}
$$
Indeed the [anchored slope](../round-5/ZERO_DEFECT.md) gives
$B(u)\le u(1-8C)/(8C)$ by (2). Thus the line of the asserted
slope ending at $(h,S)$ lies below $b$, hence below $\phi$,
bounding the terminal left derivative. This does not treat the
anchored slope as an increment bound on every interval. For a
full-chain lower slope use $p_0=\operatorname{ess\,sup}f$.
Every unit of original mass has unit third-label mass, whereas
an event $ij$ can receive at most $f_i+f_j\le2p_0$ per unit
mass. Thus $b(x)\ge x/(2p_0)$ and $w\ge1/(2p_0)$ by the line
at zero. On a shorter window compute its own convex envelope.

See [the joint comparison](CAPACITY7.md) for the use of (8) with
the ranked loss. The [finite controls](rank7.py) verify the
ordering and capacity assertions with integer ranks. The analytical
proof above is independent of these tests.

## 5. A strict secondary change on a finite optimizer

On the path $0,1,\ldots,5$ let $g_i=\{i,i+1\}$, $0\le i<5$.
Use descending order $(1,0,2,3,4)$ of the original indices.
In lexicographic order of the ten nonedges, numbered from bit
zero, use the assigned neighborhood masks
$(85,209,657,660,708)$ respectively. Each is realized by one
choice of leg for each third label, as the reader checks. After
$g_1$, the two jobs $g_0,g_2$ in the next window each add one
different event. At $\lambda=1$ either singleton minimizes the
tilt. Exchange them to obtain $(1,2,0,3,4)$.

The price sum stays 27, independently optimal by installed-set
dynamic programming. The finite inclusive score is
$5\cdot6/2+5\cdot10-27=38$. The sum of event caps decreases
from 45 to 44. Thus the finite advance $\sum(t-p)$ falls from
18 to 17 at no cost. The reader verifies all orientations and
orders on 44 earlier small masks, and every permutation of
the displayed assignment on this path. It tests the finite
slope allocations, forced sets, adjacent switches and neutral
moves. Linear interpolation between consecutive integer coverage
values gives the discrete lower hull, the objective using the
right sums. Stable block exchange still uses (6) since the
two moving mass coordinates advance one at a time. This finite
example proves neither improvement on a particular graphon nor
the existence of a successful switch on every optimizer.
