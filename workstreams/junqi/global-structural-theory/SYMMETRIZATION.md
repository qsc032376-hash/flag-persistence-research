# Cloning on an independent set with a recorded edge order

Ordinary endpoint cloning can decrease the optimum in both directions, already for the two endpoints of $P_4$. The [finite and asymptotic counterexamples](../../../phases/persistence_phase88/README.md) apply even after reoptimizing the suffix. Here we give a different operation. It preserves exterior weights and timing, moves mass among independent vertex types, and reschedules the events internal to that independent set. On a prescribed finite clock there is an exact criterion for support elimination. With an explicitly bounded loss it applies to **every independent set**, even when all its types have different original neighborhoods. It does not force the final support to be a biclique.

## 1. Finite clocks and feasible certificates

Use positive probability weights $w_i$ summing to one on finitely many types. The original graph $H$ on the types is triangle-free and loopless. Ordering a blow-up means that all originals precede the suffix. A certificate with $k\ge1$ suffix batches gives each unordered type pair, including repeated types, a symmetric birth label $b_{ij}$, zero exactly on $H$ and otherwise in $\{1,\ldots,k\}$. Each original $ij$ has a last credited batch $s_{ij}\in\{0,\ldots,k-1\}$. Require, for every original and every type $z$, including $i,j$,
$$
 \max(b_{iz},b_{jz})>s_{ij}.                                      \tag{1}
$$
Write $L_0=\tau=\sum_{ij\in H}^{\rm ord}w_iw_j$, $L_t=\sum_{ij\in H,\ s_{ij}\ge t}^{\rm ord}w_iw_j$ for $t\ge1$, and $E_t=\sum_{b_{ij}=t}^{\rm ord}w_iw_j$. The ordered sums include both orientations of distinct types; a diagonal pair has weight $w_i^2$. Thus $L_k=0$. The certified normalized lifetime is
$$
 P=\tfrac14\big[\tau^2/2+\sum_{t=1}^k L_t E_t\big].              \tag{2}
$$
This is a lower construction, including at irrational weights by rounding the vertex multiplicities. In a finite blow-up every credited original is still live at the end of its credited batches by (1). Completing each batch in any order gives the suffix reward in (2) or more. The factor $1/4$ converts two ordered-pair masses to two undirected edge counts. The prefix gives $\tau^2/8$ in the limit.

Conversely on $n$ vertices with $h$ original edges, put each vertex in its own type with weight $1/n$. Divide an actual suffix into $k$ consecutive batches, each of length at most $\lceil\binom n2/k\rceil$, and put the new within-type pairs in the last batch. Credit each original through the last complete batch before its death, at most $k-1$. A repeated-type witness cannot occur in a credited batch. Coarsening loses at most one batch of slots per original, and the prefix differs from its quadratic limit by $h/(2n^4)$. Thus for $n\ge3$, using $h\le n^2/4$,
$$
 P\ge Q_H(\pi)/n^4-1/(8k)-3/(8n^2).                              \tag{3}
$$
Empty trailing batches cause no difficulty: after completing the original full graph every original has already died.

## 2. Exact retiming and the curvature of independent-set cloning

Fix an independent set $I$ of types. Hold all births having an endpoint outside $I$ fixed, and hold the old credit tags fixed. Put
$$
 m_x=1+\max(\{s_{xz}:xz\in H\}\cup\{0\})\quad(x\in I).
$$
For $x,y\in I$, define $\theta_{xy}$ to be one plus the largest of zero and the members of
$$
 \{s_{xz}:xz\in H,\ b_{yz}\le s_{xz}\}
 \ \cup\ \{s_{yz}:yz\in H,\ b_{xz}\le s_{yz}\}.                 \tag{4}
$$
Then $\theta_{xx}=m_x$ and $\theta_{xy}\le\max(m_x,m_y)$. Replacing **all** births within $I$ by $\theta_{xy}$ is feasible and weakly improves (2). Indeed a triangle involving an original edge uses at most one edge inside $I$. An original $xz$ imposes a constraint on $xy$ precisely when $yz$ is already present by $s_{xz}$. This gives exactly (4), also in the repeated-type case. The assignments decouple, and moving an event earlier weakly increases its score because $L_t$ is nonincreasing.

Consider reweighting $I$, with all exterior weights fixed. On this set $\tau,L_1,\ldots,L_{k-1}$ are affine functions of the new weights: no original has both endpoints in $I$. Impose the linear equalities preserving those quantities and $\sum_{x\in I} w_x$. Write $r$ for their rank on the columns of $I$, so $r\le k+1$. Every nonnegative solution is realizable as a clone weighting, with zero types deleted. After retiming, on this polytope
$$
 4P=\mathrm{constant}+\mathrm{linear}(w_I)+w_I^\top M w_I,
 \qquad M_{xy}=L_{\theta_{xy}}=\min(d_x,d_y)+e_{xy},\qquad
 d_x=L_{m_x},\quad e_{xy}\ge0,\quad e_{xx}=0.                     \tag{5}
$$
Here $d_x$ is an event reward, not a vertex degree. The linear term comes from events meeting $I$ once. The kernel $\min(d_x,d_y)$ is positive semidefinite, since its quadratic form at $v$ is $\int_0^1(\sum_{d_x\ge a}v_x)^2\,da$. The nonnegative off-diagonal bonus $e_{xy}$ measures precisely the benefit of inserting $xy$ while an endpoint still has protected originals. Its quadratic form on signed mass transfers can be negative.

**Theorem 1 (lossless support elimination).** If $J\subseteq I$ has $e_{xy}=0$ for all its pairs, the weights in $J$ can be replaced by at most $r_J$ positive weights on the same set without lowering (2). Here $r_J$ is the rank of the moment columns restricted to $J$. Every other weight stays fixed. More generally if $e_{xy}\le\eta$ on $J^2$, the loss is at most $\eta(\sum_Jw_x)^2/4$.

*Proof.* On the slice for $J$, retain all terms in (5) except the bonus quadratic form internal to $J$. The remaining function is convex in $w_J$, including its cross terms with fixed exterior weights. It has a maximum at a vertex of the compact moment polytope. No such vertex has more than $r_J$ positive coordinates, since a nonzero linear dependence would give a feasible line through it in the relative interior of its support. The dropped term was at most $\eta(\sum_Jw_x)^2$ and is nonnegative at the chosen vertex. Divide by four. ∎

For a single moment-neutral pair $x,y$ (their moment columns coincide), the curvature test on the line transferring their total mass is exact. The coefficient of the squared transfer in $4P$ is $|d_x-d_y|-2e_{xy}$. If this is nonnegative, one whole-class cloning direction preserves or raises the certificate. The test concerns a feasible certificate; to infer something about a maximizing order its certified value must reach that optimum, or approximate it with a controlled error such as (3).

For a simple strict gain on distinct neighborhoods, take five equal-weight types on $x-a-b-c-y$. Give all originals credit through batch 1, put $ay$ in batch 1, and all other missing pairs in batch 2. The sole early addition closes no triangle. For $I=\{x,y\}$ the two live-moment columns coincide, and (4) puts $xx,yy,xy$ in batch 2. The value (2) is $12/625$. Moving the entire $x$ mass to $y$ preserves $\tau$ and doubles the early event mass, giving $16/625$. These are certified schedule values. The comparison does not evaluate the unrestricted optimum of the original five-vertex template.

## 3. Counting last witnesses gives polynomial support bounds

For shortened tags put $A_x=\{z:xz\in H,\ s_{xz}=m_x-1\}$ whenever $m_x>1$. These are the neighbors credited at the last nonzero batch of $x$. For a fixed type $z$, the set $J_z=\{x:z\in A_x\}$ is independent, since all its members are original neighbors of $z$. If only a subset is being compressed, intersect $J_z$ with that subset. Retiming inside $J_z$ makes it a zero-bonus set in (5). In fact for any $x,y\in J_z$ with $m_x\ge m_y$, the witness $xz$ has $s_{xz}=m_x-1$ and $b_{yz}=0$. Formula (4) gives $\theta_{xy}=m_x$. This holds across different retirement times and for every choice of suffix births outside $J_z$. It is the counting observation behind both results below.

**Theorem 2 (compression with a fixed exterior).** For any $k$-batch certificate, any independent set $I$ of mass $s>0$, and $\delta>0$, there is a new certificate supported on at most
$$
  2+\lfloor(k+1)(1-s)/\delta\rfloor                              \tag{6}
$$
of the original types of $I$, with loss at most $s\delta/2$. It keeps every exterior weight, every exterior or crossing birth of a surviving type, the total mass of $I$, and the total original density. The original relations on surviving types stay fixed.

*Proof.* For $x\in I$ let $D_x(j)=\sum_{z:xz\in H,\,s_{xz}\ge j}w_z$ for $1\le j\le k-1$. The neighbors lie outside $I$. Once $D_x(j)<\delta$, stop crediting originals at $x$ starting in batch $j$. Since the live sets are nested, the ordered live mass lost in any batch is at most $2s\delta$. The prefix is unchanged and $\sum_{t\ge1} E_t\le1$, giving score loss at most $s\delta/2$. Use the shortened tags for all $m_x,A_x$. Every type with $m_x>1$ now has $w(A_x)\ge\delta$.

Retime all of $I$. Choose a moment-preserving maximizer with minimum support on the resulting slice in (5). Throughout we may retain the original list of types, allowing zero weights and enforcing (1) even there. Theorem 1 gives at most $k+1$ positive types in each $J_z\cap I$. Counting their incidences against the exterior weights gives
$$
 \delta\,\#\{x\in I:w_x^{\rm new}>0,\ m_x>1\}
 \le \sum_{z\notin I}w_z\,\#\{x\in J_z\cap I:w_x^{\rm new}>0\}
 \le (k+1)(1-s).
$$
All types of $I$ with $m_x=1$ form another zero-bonus set. Only their total-mass and original-density rows can be nonzero in the moment matrix, so at most two survive by Theorem 1. Discard the zero-weight types to obtain (6). ∎

**Theorem 3 (global compression by neighborhood transfers).** For arbitrary triangle-free original type graphs, any $k$-batch certificate and $\delta>0$ admit a schedule on at most
$$
        5+\lfloor(k+1)/\delta\rfloor                              \tag{7}
$$
of the original types, of the same original density and score at least $P-\delta/2$. Each mass transfer is within an independent set. The final original graph is induced on surviving types.

*Proof.* Write $w^0$ for the initial weights. For each batch $1\le j<k$, take the weighted $\delta$-core of the graph of originals with $s_{xy}\ge j$. Here the core is obtained by repeatedly deleting a vertex whose current neighbor mass under $w^0$ is less than $\delta$. Its induced edge set is unique: a vertex of any induced subgraph of minimum neighbor mass at least $\delta$ survives every deletion, and the final remaining graph satisfies that minimum. The cores are nested as $j$ increases by the same maximality argument. At each fixed $j$ the lost oriented mass is at most $2\delta$, since removing $x$ costs at most $2w^0_x\delta$ and each vertex is removed at most once. Shorten tags so that precisely the core edges remain credited at $j$. This preserves (1), costs at most $\delta/2$ in (2), and gives every $x$ with $m_x>1$ a last-witness set of initial mass $w^0(A_x)\ge\delta$. The original graph and original density are intact.

Keep all types, including those whose weights subsequently fall to zero, as constraints. For each $z$, if more than $k+1$ positive types belong to $J_z$, retime inside its positive types and apply Theorem 1 there. No score is lost and at least one positive type disappears. No zero type is ever reintroduced. Last-witness sets depend only on the old relation and shortened tags, so they do not change as births are locally retimed. In particular the bound on positive members of a previously processed $J_z$ persists. Also, among the positive vertices with $m_x=1$, any independent triple can be reduced to at most two as in Theorem 2. Do so until no independent triple remains. At most five such vertices remain: in a triangle-free graph on six vertices, three neighbors of any vertex form an independent triple, and if that vertex has three nonneighbors, among these nonneighbors some pair is nonadjacent and gives an independent triple with the vertex. Every vertex has either three neighbors or three nonneighbors among the other five.

For the final positive support $S$ integrate the witness incidence bound against the **initial** weights:
$$
 \delta\,\#\{x\in S:m_x>1\}
 \le  \sum_{x\in S:m_x>1}w^0(A_x)
 =\sum_z w^0_z|J_z\cap S|\le k+1.
$$
This uses the old witness sets even when some of their members now have zero weight. Keeping (1) on the initial type list through the eliminations makes every step valid. Finally delete zero types. The original density and all shortened live moments were preserved by each transfer. ∎

**Exact sparsity without truncation.** On any finite $k$-batch input skip the core step and run the mass eliminations in the proof of Theorem 3 on the original tags. After each pass discard all zero types, recompute retirements on the surviving graph, and repeat if the next pass eliminates a type. Termination follows from strict support decrease on every nonfinal pass. In particular a type whose last witnesses all had zero final weight is reclassified on the next pass. The operations make no score loss and preserve every $L_t$ exactly. At most $k+1$ final positive types have a prescribed $z$ as a last witness, for every $z$. In particular the final positive graph of originals still credited at batch $k-1$ has maximum degree at most $k+1$ for $k\ge2$: every such edge has last credit $k-1$ for both its endpoints. Consequently if the terminal live mass is $L_{k-1}=\ell>0$ then one surviving type has weight at least $\ell/(k+1)$, by summing weighted degrees on this bounded-degree graph. The number of positive vertices that retire before the first suffix batch is at most five. The approximate part of Theorem 3 is the uniform bound on the *total* number of active types.

In particular let $C_*$ be the unrestricted normalized lifetime maximum in the limit. For any fixed $k,\delta$ there are schedules of the form (7) approximating $C_*$ from below within $1/(8k)+\delta/2$ (take optimal finite orders in (3) and use compactness of the finite list of discrete schedules with weight simplices). Choosing $k=\lceil1/(4\epsilon)\rceil$ and $\delta=\epsilon$ gives error at most $\epsilon$ with $O(\epsilon^{-2})$ types. The earlier four-vertex [sampling hierarchy](../../../phases/persistence_phase8/README.md) gives a smaller unrestricted approximation size. The result here describes a sequence of score-controlled local transformations, with the original density preserved and no vertex types introduced. For objectives linear in marked pair frequencies the [rank-only symmetrization](ORDERED_GRAPHON_THEORY.md) gives a different exact reduction.

## 4. An exact variation test on an unbinned extremizer

In the [ordered graph-limit representation](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md), use a fixed feasible success indicator $K$ on four independent vertices, with any independent pair marks integrated out. It records that the first edge is an original credited at the second edge's event. The normalized construction is $\int K\,d\mu^4/4$. For a bounded, mean-zero perturbation $d\nu=g\,d\mu$ supported in an independent set $I$, and small positive and negative $t$, keeping the marks and reparametrizing the clock by its birth quantiles realizes at least
$$
 p(t)=\tfrac14\int K\,d(\mu+t\nu)^4 .
$$
Equivalence to $\mu$ preserves feasibility and the null tie set of independent events. At the endpoints of the positivity interval the same lower inequality follows by one-sided limits or by absolute continuity and rank sampling. The degree-four term **vanishes exactly**, since if all four vertices lie in $I$, the first edge cannot be original. At an unrestricted maximizing decoration with saturated scores, $p(0)=C_*$, so $p'(0)=0$ and $p''(0)\le0$. If $p''(0)=0$, the cubic coefficient must also vanish (both signs are feasible). The entire line segment is flat and its normalized endpoints achieve $C_*$. In particular a piecewise constant direction on finitely many positive-mass classes that has zero curvature and zero mean can eliminate a whole class. If a true extremizer has minimal support among the reweights of a finite independent partition into types, its projected Hessian is strictly negative on every nonzero supported transfer among those types. This statement allows arbitrary other vertex types and arbitrary suffix orders. It strengthens the quadratic necessary sign condition by specifying the *global* consequence of a null direction.

A proof that such a direction always exists for a nonbiclique support is missing. At finite resolution (5) identifies one obstruction: an early permissible event between two vertices still incident to different credited edges. Theorems 2–3 limit how many surviving types can share last witnesses. Distinct witness sets can still support multiple types. No comparison of the two unrestricted endpoint optima follows from a frozen polynomial alone. [Prior finite variations](../../../phases/persistence_phase87/README.md) · [Restricted local maximum example](../../../phases/persistence_phase93/README.md)

Run `python3 verify_symmetrization.py` in this directory for rational small-schedule checks. The [recorded output](symmetrization_checks.json) includes independently enumerated earliest feasible births, feasible elimination endpoints and the five-type example. The general claims use the proofs above.
