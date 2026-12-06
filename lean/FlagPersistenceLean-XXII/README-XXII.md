# Lean-XXII — Exact biclique plateau capacity

Scope: protected-edge plateau capacity (XX), prefix-only objective.

Let G be a simple graph on n vertices, L=K_{a,b} (a,b>=1) on disjoint A,B, every edge of L alive (no triangle of G contains it), and m=binom(n,2)-|E(G)|. For w outside A union B define c_w=a if w already has a G-neighbor in A, b if it already has a G-neighbor in B, and max(a,b) otherwise. The first two cases cannot coexist because all cross edges are protected.

Theorem:
 T_max(G,L)=m-binom(a,2)-binom(b,2)-sum_{w outside A union B}(a+b-c_w).

Proof: every internal A edge would create a triangle with two protected cross edges via any vertex of B; likewise internal B edges. All cross edges are already present. Each outside vertex can have neighbors in at most one of A,B, and its existing incidences force that side if nonempty. Therefore at most c_w of its a+b possible incidences can be present in a safe completion. This upper bound is attained simultaneously: fill the forced side, or a larger side if neither is forced, independently for each outside vertex. Fill all edges between outside vertices. Every triangle containing a protected edge would require either a same-side internal edge or an outside vertex adjacent to both sides, neither of which occurs. The final number of missing edges equals the displayed penalty. Since every intermediate graph is a subgraph of the safe completion, every insertion order of its new edges is safe. This proves exactness.

If G=L plus isolates, T_max=m-binom(a,2)-binom(b,2)-(n-a-b)min(a,b). For general G the same expression is an upper bound. For a=1 or b=1 the exact formula specializes to XXI's star formula (including the case a=b=1).

Corollary: If a protected set S contains a K_{a,b} as a subgraph (not necessarily a component), then its plateau capacity is bounded above by the displayed exact expression for that biclique alone, since protecting more edges cannot enlarge the feasible sets. Consequently, if every k-edge subset of L contains such a biclique, the corresponding H_k obeys this bound with the worst forced-side configuration. Such a biclique-existence assertion must be proved separately; no density-to-biclique claim is made here.

Finite checks: deterministic seeded generation on n=5,6,7; 360 biclique states. Every possible missing-edge subset was independently enumerated and checked for triangles involving L. All exact formula comparisons passed. Across this experiment and the 180 C5 states in XXIII, 1,796,224 subsets were enumerated. These are sampled states, not exhaustive for n=5..7. No Lean kernel verification. No new global extremal bound or general repartitioning theorem.
