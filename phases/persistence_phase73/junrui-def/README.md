# LXXIII-D/E/F · Shared graph states and vanishing exceptional mass

See [D: exact losses and the conditional comparison](loss.md) for the
small-mass analysis. Sections E and F below prove finite graph bounds.

## Replay

Run `python -B joint.py` then `python -B verify.py` here with Python 3.10+
and assertions enabled. Concatenated stdout is [verification.log](verification.log).
The first script includes a star-only batch and a full six-vertex suffix.
The second checks mask expectations against permutations, compares paired
orders using direct adjacency intersections, and enumerates all labeled
triangle-free prefixes on 3 through 5 vertices with one minimum-exception
partition per prefix. Every supergraph is audited. The exact suffix
recurrence uses the same live function, independently checked against
adjacency in the audit. The last two columns count layer-upper improvements
over the mask bound and width improvements after intersecting intervals.
These checks do not verify the imported analytic theorem.

The objective here is designated-prefix lifetime. All finite results below are
field-free combinatorics. They do not identify the Betti optimum. Compare
[LIX](../../../lean/FlagPersistenceLean-LIX/README-LIX.md),
[the earlier F window bound](https://github.com/qsc032376-hash/flag-persistence-research/blob/017a662ae941bdf89c055f0f36311e29c5ff296d/phases/persistence_phase73/lxxiii-f/theorems/window-envelope.md)
and [the local D estimate](https://github.com/qsc032376-hash/flag-persistence-research/blob/aec5e01bccff6ddbf3b1702692e983e3e957d0de/phases/persistence_phase73/lxxiii-d/README.md).
Only the explicitly conditional local comparison below uses the latter.

## E. A joint finite budget

Fix a triangle-free marked prefix $H$ on $n$ labeled vertices. Partition the
vertices into $A,B,E$, with $A,B$ each independent in $H$, of masses $a,b,e$
(count divided by $n$). Let $m=|H|$, $N=\binom n2$, and $m_E$ count marked
edges meeting $E$ once or twice, each counted once. Let $D$ be the number
of missing $A,B$ pairs divided by $n^2$. Put $d_v=\deg_H(v)$ and
$f_v=d_v/n$. Then

$$
h=m/n^2=ab-D+h_E,\quad h_E=m_E/n^2\le e(1-e)+e^2/2-e/(2n),
$$
$$
Q=n^{-1}\sum_v f_v^2,\quad V=Q-4h^2,\quad
\sigma=h-Q,\qquad V+\sigma=h(1-4h).
$$

At graph $J\supseteq H$ let $R(J)$ consist of originals with no common
neighbor in $J$, and $L(J)=|R(J)|$. Score $m(m+1)/2$ plus $L$ after each
suffix insertion. Write $t_v=\deg_J(v)-d_v$, $c_{uv}=n-d_u-d_v$.
Disjoint prefix neighborhoods along each original give $c_{uv}\ge0$.
Summing $c_{uv}$ counts each triple inducing one original exactly once,
giving $n^3\sigma$. At each state the following equality keeps the slack
on dead edges distinct from available live capacity.

$$
n^3\sigma =
\sum_{uv\in R(J)}(t_u+t_v)
+\sum_{uv\in R(J)}(n-\deg_J u-\deg_J v)
+\sum_{uv\in H\setminus R(J)}c_{uv}.
$$

All terms are nonnegative by disjointness for surviving originals.
For each witness $w$ let $P_w=H[N_J(w)]$ denote its covered edge set.
Use $H\setminus R(J)=\bigcup_w P_w$. Summing cover sizes would count some
deaths repeatedly. For every vertex set $W$ we also have

$$
|W\cap N_J(w)|\le\alpha(R(J)[W]),\qquad
|W\cap N_J(w)|\le \alpha(H[W])+ |P_w[W]|.
$$

The first follows by independence. For the second remove at most one vertex
per covered edge inside $W$ to obtain an independent set.

**Disproved relaxation.** Take two disjoint pentagons and an isolated
vertex $w$, labels ABABE ABABE E in cyclic order. There are ten core holes
and four exceptional originals. Allow ten star insertions at $w$.
At layer five the fractional star vector $x_i=1/2$ satisfies
$\sum x_i=5$, all $x_i+x_j\le1$ along originals, and the live incidence
budget $10\le70$ with all ten originals declared live. Even the per-edge
disjointness capacities hold. Yet $\alpha(H[V\setminus\{w\}])=4$, so at
most nine survive. The exact joint layer bound over the batch is 69,
attained, against 90 for the individual mask upper bound.

**Closure at fixed size.** For each allowed prefix use the subset DAG
$J\to J+f$ with one absent edge $f$ per step. Store the preceding quantities
as functions of the same labeled graph and prefix. With variable prefixes
branch at a common source and join at a common sink. Use one unit of
nonnegative flow. Every path is a realization and every realization has
a path. Subtract the minimum positive flow on a positive source-sink path
repeatedly to decompose any flow into paths. Thus linear projections of
precomputed state and arc statistics give exactly their joint convex hull.
Precompute nonlinear statistics before averaging. For deterministic
constraints retain only allowed paths (augment states with accumulated
integer counters when needed). Intersecting the projected hull with
constraints on averages need not enforce them pathwise. This excludes the
star pseudo-solution and gives a finite realization test. It leaves open
a small system of aggregate inequalities with the same power.

## F. Arbitrary interleavings

Fix any batch $B'$ of $k>0$ absent edges from $J$ to $J'=J\cup B'$.
Let $\Delta L=L(J)-L(J')$. For each dying original $uv$ take **all**
common neighbors in $J'$ and intersect each pair of witness edges with
$B'$. The resulting masks are disjoint for this original, with $s$ singletons
and $p$ pairs. A uniform order earns this original expected reward

$$
\mu(k,s,p)=\sum_{i=1}^k
\frac{[z^i](1+z)^{k-s-2p}(1+2z)^p}{\binom ki}.
$$

Indeed a safe subset excludes each singleton and takes at most one edge of
each pair. No independence across originals is needed. Set

$$
l=kL(J')+\sum_{\rm dying}\mu,\qquad
u=\sum_{i=1}^k\max_{S\subseteq B',\,|S|=i}L(J\cup S).
$$

The optimal batch reward lies in $[l,u]$ by averaging and by relaxing
nesting of the maximizing subsets. The lower bound is attainable **or
exceeded** by fixing successive choices with at least the conditional mean.
It includes the mandatory first credit when $s=0$. Any surviving original
requires $s+p$ distinct omissions, so $u\le kL(J)-\sum_{\rm dying}(s+p)$.
The final layer is exact, giving $u-l\le(k-1)\Delta L$.

### A total-score bound localized to exceptional originals

Write $L=C+X$ for surviving core and exceptional originals. On subsets
$S\subseteq B'$ start $P(\varnothing)=(0,0)$ and compute

$$
P(S)=(C(J\cup S),X(J\cup S))+
\max_{f\in S}^{\rm lex}P(S\setminus\{f\}).
$$

If $P(B')=(c,x)$ then a second interval for the **total** optimum is

$$
\left[c+x,\ c+\sum_{i=1}^k\max_{|S|=i,\,S\subseteq B'}X(J\cup S)\right].
$$

Induction gives a feasible order maximizing core reward first. No order
can beat $c$ on the core, and the chosen order earns at least $X(J')$
on every layer with equality on the last. Hence the width is at most
$(k-1)(X(J)-X(J'))$. Intersect both intervals per arc.

Run maximum-path DPs for the lower and upper endpoints over all batches
of prescribed successive sizes at most $K$. Boundary states are exact
graphs. Orders realizing at least the lower endpoints concatenate because
later rewards depend only on the graph. Evaluate the lower DP along an
upper-optimal path and telescope. Including the common prefix offset gives

$$
L_H\le Q^*(H)\le U_H,\qquad U_H-L_H\le(K-1)m_E.
$$

For $T$ balanced windows, $K=\lceil(N-m)/T\rceil$ (skip empty windows),
the normalized width is at most

$$
\frac{m_E(N-m)}{Tn^4}\le\min\{e/(2T),1/(16T)\}.
$$

An empty suffix is exact. Maximizing across prefixes uses the largest
applicable width. Singleton windows or $m_E=0$ are exact. The focused
recurrence is exponential and can cost as much as solving the whole
problem exactly. The layer-only version avoids the inner path optimization
and retains the earlier $1/(16T)$ guarantee. Only boundary realizability
is imposed by the upper DP. Layer maxima need not form a single path.

Round normalized lower arc weights down and upper ones up to multiples
of $1/S_0$, keeping the prefix exact. Each path has at most $T$ arcs,
so the width increases by at most $2T/S_0$. No graph or witness is rounded.
For $e>0$ and $d\ge1$, taking $T e^{d-1}\to\infty$ and
$S_0 e^d/T\to\infty$ makes the total numerical uncertainty $o(e^d)$.
This is a finite graph estimate. An additional continuum transfer error
of order $1/n$, if used, requires $ne^d\to\infty$ for that comparison.
