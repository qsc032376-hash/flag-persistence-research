# Normal Betti orders at a prescribed free-graph limit

**Theorem (fixed free-graph envelope).** Let $W$ be any triangle-free graphon, including fractional kernels and disconnected limits. Write $\delta_\square$ for cut distance and $V_W$ for the maximum of $\mathbb E[p(d-b)]/4$ over marked laws with prefix equivalent to $W$. Here $p$ indicates a designated original, $b$ is uniform birth time and $d$ a conservative death tag. By [marked compactness and sampling, Theorem 1](asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md), $V_W$ is also the maximum subsequential limit of $Q_H(\pi)/n^4$ over finite triangle-free designated prefixes tending to $W$, allowing arbitrary completions. We use only Theorem 1, without a deterministic-order reduction or a local rigidity hypothesis.

In any full order $\pi$ of $K_n$, let $H_f$ consist of the edges creating no triangle on insertion. A **normal** order puts all of them first. Let $P_{\mathbb F}$ be the sum of first Betti numbers of the flag complexes after the insertions, and for a normal order write $Q=Q_{H_f}$ for its free-edge lifetimes, counting birth but excluding the first triangle event. For every sequence of orders with $\delta_\square(H_f,W)\to0$,
$$
 \limsup_{n\to\infty}\sup_{\mathbb F}P_{\mathbb F}(\pi)/n^4\le V_W .
$$
There exists **one sequence of normal orders**, defined at every sufficiently large size and independent of the field, with $\delta_\square(H_f,W)\to0$ and
$$
 Q/n^4\longrightarrow V_W,\qquad
 \sup_{\mathbb F}\big|P_{\mathbb F}/n^4-V_W\big|\longrightarrow0 .
$$
Thus optimizing Betti persistence at fixed limiting free graph gives exactly $V_W$, even if restricted to normal orders. The approximating graphs can be chosen along with the orders. There is no assertion of equality on each order, for each finite prescribed graph, or along every given approximating family.

## Upper comparison

Stable sorting preserves $H_f$ and never decreases $P_{\mathbb F}$. On the resulting normal order apply the partition rank inequality to a balanced partition into $\lceil\sqrt n\rceil$ parts. Its independent representative expansion $J$ satisfies
$$
 P_{\mathbb F}/n^4\le \mathbb E Q^*(J)/n^4+O(n^{-1/2}).
$$
The error and expectation are independent of the field. Here is a direct cut-limit check even with a fixed partition. For a fixed induced pattern on $r$ labels, draw $r$ uniform vertices with replacement in $J$. Their parts collide with probability at most $\binom r2\max_i s_i/n$, for part sizes $s_i$. On distinct parts the uniform representatives have exactly the conditional law of the corresponding vertices in $H_f$. For the second moment use two draws of $r$ vertices and exclude collisions among all $2r$ parts. Both moment errors vanish, so every pattern density tends in probability to that of $W$. Compactness and determination by induced densities give $\delta_\square(J,W)\to0$ in probability. If the expected normalized optimum had a persistent excess over $V_W$, boundedness by $1/4$ would yield a deterministic subsequence with that cut limit and positive excess, contradicting Theorem 1. The proof uses no pointwise Betti upper by the reward on the same order. [Sorting and finite partition proof](TRANSFER.md) · [Inversion refinement](BETTI_BRIDGE.md)

## Lower comparison by adding auxiliary witnesses

For $k\ge4$ and $m\ge1$, take any $k$-vertex template $H$ with $h$ triangle-free designated edges and an arbitrary order $\pi$ through that prefix. Put $L=k+\binom{k}{2}-h$. Give each label $i$ an independent class $C_i$ of at least $m$ ordinary clones. Add $L$ mutually nonadjacent auxiliary vertices in the prefix.

1. For each $i$ introduce one auxiliary vertex adjacent to all of $C_i$ and no other ordinary class. For each missing template pair $ij$, introduce a separate one adjacent exactly to $C_i\cup C_j$.
2. The other prefix edges are precisely the complete cross blocks $C_i\times C_j$ for $ij\in H$. Insert them in template order, then the auxiliary incidences. All are free. Every auxiliary neighborhood is independent in the ordinary prefix. A triangle of ordinary vertices would project to a triangle in $H$.
3. Replay the template suffix in consecutive complete blocks in the given order. Each such insertion is triangle-creating via its designated auxiliary. Then fill the ordinary within-class pairs, which also have auxiliary witnesses. The ordinary graph is now complete.
4. Add each remaining ordinary-to-auxiliary pair. The auxiliary has an existing ordinary neighbor, hence a common neighbor with the ordinary endpoint. Finally add all pairs of auxiliaries using any ordinary witness. The full order is normal, even when the template was empty or disconnected.

Throughout step 3 each auxiliary has a fixed neighborhood containing no pair of labels forming an ordinary original. It can never witness the death of such an original during the replay. Up through the last cross-class template event block, before the first within-class edge, any ordinary triangle must use three distinct labels and project to a triangle present by the end of that event in the base order. Each original still alive after a **later** base event therefore supplies at least $m^4$ copy credits against that event, even if the two template edges share a vertex. An original's own birth block supplies at least $m^2(m^2+1)/2$ credits since the prefix is triangle-free. For $n$ total vertices this proves
$$
 Q_{\rm new}\ge m^4 Q_H(\pi)-\frac h2(m^4-m^2),\qquad
 P_{\mathbb F,\rm new}\ge Q_{\rm new}-(n-1)\binom n2 .
$$
The second inequality uses the incidence-rank correction over the given field. Auxiliary credits are nonnegative. Although an auxiliary vertex has small mass, its two ordinary incidences enforce a finite triangle at insertion. Their effect on the particular old originals is excluded by the neighborhood choice.

## Passing to the limit

Take finite template orders of sizes $k_j\to\infty$ realizing $V_W$ with prefixes converging to $W$ as supplied by [marked compactness and sampling, Theorem 1](asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md). For each large $n$ take the largest $j$ with $k_j^3\le n$, using a strictly increasing size subsequence. Divide $n-L$ ordinary vertices as equally as possible among the $k=k_j$ classes, so $m=\lfloor(n-L)/k\rfloor$ and $km/n\to1$. The augmented free graph and the equal-block template graphon can be coupled to agree on a square of side $km/n$, by aligning $m$ clones of each label with the corresponding equal block. The cut distance to the template is at most $1-(km/n)^2$. The unordered disagreement mass under this coupling is at most $1-km/n$, tending to zero. In particular the new free graphs still converge to $W$ in cut distance.

Divide the two lower bounds by $n^4$. The birth correction costs at most $h/(2k^4)$ and the homological correction at most $1/(2n)$. Both tend to zero. The upper comparison for Betti and the defining envelope for reward imply the stated simultaneous limits. The construction is field-independent. It establishes a two-way passage at a prescribed *limit* of the free graph without forcing any one original chronology to attain the envelope.

**Neighborhood formulation.** Let $M_{n,\mathbb F}(W,r)$ be the best normalized Betti sum subject to $\delta_\square(H_f,W)<r$. For every fixed $r>0$ this set is eventually nonempty. The same optimum results on restricting to normal orders by sorting. Then
$$
 \lim_{r\downarrow0}\liminf_n\inf_{\mathbb F} M_{n,\mathbb F}(W,r)
 =\lim_{r\downarrow0}\limsup_n\sup_{\mathbb F} M_{n,\mathbb F}(W,r)=V_W .
$$
The construction gives the lower bound simultaneously for every field. An upper violation would select $r_j\downarrow0$, strictly increasing sizes, fields and orders with fixed positive excess, contrary to the upper comparison along this subsequence. The order of limits does not prescribe an arbitrary shrinking rate.

## What happens to actual death marks?

The score proof above needs only the original credits that survive the template replay. In fact one can realize a whole prescribed marked law by actual normal orders if every original tag is at least the prefix threshold $\tau$. This condition is necessary since no triangle precedes the end of the free prefix. It holds at a maximizing law: raising all earlier original tags to $\tau$ is feasible because every triangle contains a suffix edge, and increases the objective strictly if the change has positive mass.

Sample a $k$-vertex template from this law. With probability one all triple constraints hold and no birth equals $\tau$. Sort by birth, breaking ties arbitrarily. Use the same lift with one additional helper for each original $ij$, oriented once as $(i,j)$. Thus $L'=L+h=k+\binom k2$ and we equalize the $n-L'$ ordinary vertices among the $k$ classes, taking $k\to\infty$ and $k^3\le n$. Join it just to $C_i$ in the prefix. At the sampled death time of $ij$, after the entire prefix and before any suffix block tied at that time, join it to $C_j$. Each new incidence creates a triangle via $C_i$. The helper now forces every copy of $ij$ into a triangle and can witness no other ordinary cross block. Do this even for deaths at $\tau$ or at 1, before within-class events. No copy dies sooner. An earlier ordinary witness would project to a triple with all three sampled births strictly below the tag, and the other helpers cannot be witnesses. A suffix pair is already triangular at birth. The completion remains normal.

For precision, the empirical distribution function of the $\binom k2$ sampled births converges uniformly to the identity in probability. At each fixed grid point the variance is $O(1/k)$ by independent disjoint pairs, and monotonicity fills the grid gaps. The same holds for strict sublevel counts, hence the largest tie block has vanishing relative size. The empirical marked induced laws on each fixed number of distinct labels converge weakly in probability, by the same overlap bound on bounded continuous tests. Use a countable convergence-determining family and diagonal selection. With $k^3\le n$, the extra helpers still number $O(k^2)$, the total fraction of events involving them or a within-class pair is $O(k^2/n+1/k)$, and every cross block has relative size $(1+o(1))/\binom k2$ uniformly. Thus all ordinary distinct-label birth and death ranks in units of $\binom n2$ differ from the sampled marks by $o(1)$ uniformly, also for deaths at a tied coordinate. Fixed vertex samples avoid helpers and repeated labels with probability tending to one. Conditional on avoidance, their label law differs from uniform distinct labels by $o(1)$ in total variation by equalized class sizes. This proves convergence of the actual marked pattern laws. It explains why a zero-mass family of witnesses can matter at a fixed limit. It is unnecessary to infer absence of triangles from cut convergence.

## Finite tests

Run `python3 -BS verify_betti_bridge.py` in this directory. The [replay](betti_bridge_replay.log) covers 720 stable sorts, 2,880 order and prefix choices with two clones each, and barcode reductions over GF(2) and GF(3) on one lift per labeled prefix. It also tests a positive inversion bound and an unequal-clone lift with a positive Betti lower bound. The marked-helper test checks 36,576 lifts with strict and paired-tied suffix times, including each ordinary original copy's actual first witness. The convergence proof and the all-fields comparison are analytical.
