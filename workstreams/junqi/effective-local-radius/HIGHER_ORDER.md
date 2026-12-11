# Uniform higher-order bounds in the four-endpoint polynomial

**PROVED — ANALYTICAL, all orders.** Normalize ordinary mass to one and give the exceptional population conditional probability measure $\nu$. With exceptional mass $t$ in ordinary units the disjoint-edge score is exactly
$$
                  V=P_0+tJ+t^2P_2+t^3P_3+t^4P_4 .
$$
For every triangle-free designated prefix with actual external witnesses retained,
$$
 \boxed{P_3\le13/48,\qquad
 P_4\le\min\{C_*,(17\sqrt{17}-25)/768\}<.045356.}                  \tag{T}
$$
All coefficients are nonnegative. The numerical upper at the right uses the previously certified unrestricted asymptotic upper on $C_*$. The four-label inequality alone gives $P_4<.05873$. Thus the looser $P_3\le1/3$, $P_4\le3/32$ used in a remainder are also valid. In finite orders the four-distinct-endpoint credits differ from the full score by at most $2/n$ in whole units. [Inherited unrestricted upper](../second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md)

## Four-label credits

Fix four independently sampled distinct vertices with their three perfect matchings. For each matching the earlier pair may earn on the later one only if it is original and survives strictly past that birth. There is at most one credit per matching. Restricting attention to these four vertices and forgetting outside witnesses can only increase the available credits. Write $H$ for their induced original graph, $e_m(H)$ for the number of matchings containing an original pair, and $W(H)$ for the maximum total number of matching credits on the four labels over all legitimate orders with this prefix. Then
$$
 W(H)=e_m(H)-2\mathbf 1_{H=K_{1,3}},\qquad 0\le W(H)\le2.         \tag{1}
$$
To cover all three matchings requires originals from three different matchings. Choosing one from each gives three pairwise-intersecting edges. They form a triangle or a claw. A triangle is excluded; in the claw every other pair is a leaf-leaf edge and cannot be original. The first leaf-leaf event destroys the two incident center-leaf originals. Only the remaining center-leaf original can earn the one matching credit at that first event, and each later matching would need one of the two dead originals. Thus the claw has maximum one. Outside the claw the bound $e_m(H)$ itself can be attained on this tuple. For two adjacent originals $01,02$ insert $23,13$ next, forming no triangle. For the path $01,12,23$ the opposite outer edges earn one prefix credit and inserting $03$ first gives the other. In the four-cycle the two eligible matchings earn in the original prefix. Fewer than two eligible matchings give the empty, single-edge or disjoint-edge cases, attaining zero or one directly.

For $j$ exceptional endpoints, the normalized contribution is the expected matching-credit count for a typed sample divided by $j!(4-j)!$. Indeed each unordered set of four typed labels is represented $j!(4-j)!$ times by sampling within types, and the count includes all three matchings with their unique possible temporal orientation. Formula (1) thus also gives the coarse $J\le1/3$, $P_2\le1/2$. Disjoint labeled pairs have independent sampled endpoints under the fixed marked law. Edges in a triangle need no additional independence hypothesis.

## One ordinary vertex and three exceptions

Fix the sampled ordinary vertex $c$. In the exceptional conditional measure let $X$ consist of its original neighbors and put $p=\nu(X)$. With random binary incidences lift the star marks to independent unary marks conditional on $c$ and on the sampled exceptional types. This gives independent exceptional samples for the counts below. The set $X$ has no internal originals by triangle-freeness. Write $Y$ for its complement and condition on the number $k$ of the three exceptional samples in $X$.

| $k$ | Upper on the conditional mean of $W$ | Four-label count |
| ---: | ---: | --- |
| 3 | $1$ | The original graph is the claw centered at $c$. |
| 2 | $2$ | Use (1). |
| 1 | $3/2$ | For the sampled $x\in X$, $W=1$ unless exactly one of the two $Y$ samples is adjacent to $x$, when $W=2$. |
| 0 | $3/2$ | The isolated $c$ leaves a triangle-free three-vertex graph. Here $W$ equals its edge count. |

For $k=1$, if the probability of being an original neighbor of $x$ on $Y$ is $u$, the exceptional event in the table has probability $2u(1-u)\le1/2$. This applies whether or not the two $Y$ vertices themselves are adjacent. For $k=0$, write $j_Y$ for the edge probability on $Y$. It satisfies $j_Y\le1/2$: in any triangle-free graphon the normalized endpoint degrees of an original edge sum to at most one, so $2\int d^2\le\int d=j_Y$; Jensen then gives $j_Y\le1/2$. The same argument follows by Mantel and sampling. Values of $k$ with zero probability need no conditional distribution.

Averaging the table gives
$$
 6P_3\le\mathbb E_c\,[3/2+3p^2/2-2p^3]\le13/8.
$$
The last polynomial peaks at $p=1/2$. This gives (T). The bound $13/48$ is sharp for the relaxation in which each four-tuple may choose its own order. To see this, for one fixed ordinary type take an exceptional class $X$ of mass $1/2$ and split $Y$ into two classes of mass $1/4$. The only original bonds are $c$–$X$, $X$–$Y_1$, and $Y_1$–$Y_2$, all complete. Every line of the table is then an equality. This construction certifies the relaxation, not the existence of one order simultaneously attaining all tuple maxima; the sharp unrestricted chronological value of $P_3$ is not identified here.

## Four exceptional vertices

Let $d(z)$ be the original degree within the conditional exceptional space and $j=\mathbb E d$. Each of the three matchings contains an original with probability $2j-j^2$. For any one of its four possible centers, the event of being adjacent to all other three has probability $\mathbb E d^3$ and forces an induced claw. The four center events are disjoint. Formula (1) therefore gives
$$
 24P_4\le6j-3j^2-8\mathbb E d^3\le6j-3j^2-8j^3 .
$$
The maximum over $0\le j\le1/2$ occurs at $(\sqrt{17}-1)/8$ and gives the radical in (T). This is again the sharp four-tuple relaxation. For every $j$ in this interval one may take a balanced bipartite exceptional graphon with cross-edge probability $2j$; its degree is $j$ almost everywhere and Jensen is an equality. An equally regular binary realization uses a strip of normalized cyclic width $2j$ across the two sides.

For the actual $P_4$, project all event times and original labels onto the exceptional vertices, sorting by the inherited birth ordering and recomputing deaths. Removing ordinary witnesses only restores credits. Hence $P_4\le C_*$. The unrestricted supremum of this coefficient over triangle-free prefixes and arbitrary orders is precisely $C_*$. Embed any exceptional-only order by keeping its designated original graph, using ordinary originals on a disjoint component, and postponing all ordinary–exceptional contacts until after the exceptional order. This reproduces every $P_4$ credit. Here the optimizing quantity is $P_4$ alone. The assertion supplies no maximizing chronology for the joint score. The sign and degree of the complete-biclique reference Taylor remainder are separate from these actual coefficients. [Augmented-mass formula](SPLIT_CURVATURE.md)

**Independent exact replay.** Run `python3 -BS workstreams/junqi/effective-local-radius/verify_higher_order.py` from the repository root. It computes each edge's death from all four triangle times for every permutation of the six edges and every triangle-free prefix cutoff. It independently recovers the maximum for all 41 labeled original masks, checks the attaining rooted relaxation, and evaluates the four-root regular graphon at five rational densities. The analytic arguments handle all measures and orders. [Verifier](verify_higher_order.py) · [Replay](higher_order_replay.log)
