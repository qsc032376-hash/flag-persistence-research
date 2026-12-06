# Lean-XX — Protected-edge plateau capacity and adaptive residual bounds

Scope: prefix-only lifetime objective. This is not the full persistence conjecture, nor a general repartitioning theorem.

## 1. Exact plateau capacity

Let G be any simple graph, and L a subset of E(G) such that no edge of L belongs to a triangle of G. Let P be the set of missing edges whose individual insertion into G does not create a triangle containing an edge of L. Define C with vertex set P, connecting two distinct candidate edges when they, together with an edge of L, form a triangle.

The maximum number of consecutive insertions preserving every edge of L equals alpha(C). Indeed a triangle containing an old protected edge has at most two missing edges. If it has one missing edge, that edge is forbidden individually. If it has two, their simultaneous presence is forbidden by C (unless one is already forbidden individually). No protected triangle has zero missing edges. Consequently a set S of missing edges preserves L exactly when S is an independent subset of P. Every ordering of such a set is safe by monotonicity. This proves both directions.

If L is bipartite, choose any proper two-coloring of its vertices, including isolated vertices. Color a candidate edge by whether its endpoints have the same or different colors. For a conflict, candidate edges are uw and vw with uv in L; u and v have opposite colors, so the candidate edge colors are opposite. Thus C is bipartite, and by Konig's theorem alpha(C)=|P|-nu(C). Constructing C and maximum matching takes polynomial time. For arbitrary L, every matching gives the upper bound alpha(C)<=|P|-|matching|, without a bipartite assumption.

## 2. Exact individual survival horizons, simultaneous upper bound

For k=1,...,|L| let
 H_k(G,L)=max_{S subset L, |S|=k} alpha(C(G,S)),
 using the candidate set specific to S. Then H_k is exactly the maximum possible number of consecutive future events after which at least k of the original protected edges still survive. Necessity: choose k surviving edges and apply section 1 to the set of inserted edges. Sufficiency: take a maximizing S and a maximum independent set, and insert its members first.

For any full future suffix, write l_t for the number of edges of L still alive after the t-th event. Since l_t is decreasing, the number of future event times with l_t>=k is at most H_k. Double-counting gives
 sum_{t>=1} l_t <= sum_{k=1}^{|L|} H_k(G,L).
This is an unconditional upper bound for the residual prefix-only reward. The individual horizons are exact, but their maximizing orders need not agree. Computing all horizons may still require exponentially many protected subsets; polynomial matching for a fixed bipartite S does not imply polynomial optimization over S.

For an arbitrary initial triangle-free prefix H and any reached state G with surviving original edges L, the total objective is bounded by the already accumulated score plus the above residual bound. In particular at G=H:
 Q*(H) <= h(h+1)/2 + sum_{k=1}^h H_k(H,H).
This applies to nonbipartite H too, although maximum independent set is then not necessarily easy. The bound can be used in branch-and-bound without making any assertion about which cut is optimal.

## 3. A cheap single-edge horizon

For protected edge uv, let b be the number of vertices w outside {u,v} for which exactly one of uw,vw is present in G, and c the number for which neither is present. The forbidden set consists of b edges. The conflict graph on the remaining candidates is a matching of c disjoint pairs, plus isolated vertices. Thus alpha(C(G,{uv}))=binom(n,2)-|E(G)|-b-c. Because uv is alive, both incident edges cannot be present for any w, so b+c=n-2. Every single alive edge therefore has exactly the same individual horizon:
 H_1(G,L)=binom(n,2)-|E(G)|-(n-2) for L nonempty.
The formula gives a simple universal residual upper bound |L| times that horizon; the multi-edge horizons improve it.

## 4. Actual finite validation
Enumerated all graphs G on 4 labeled vertices and all subsets L of triangle-free-in-G edges; sampled such states on 5 vertices using a deterministic generator. Checked 1,880 states and 91,353 possible insertion subsets; safe sets agreed exactly with the conflict independent-set predicate. In all 1,880 sampled states L was bipartite, and maximum matching independently agreed with the enumerated plateau maximum. This sample does not cover nonbipartite L; the general proof is above. The horizon sum theorem is a direct counting proof, not a claimed numerical tightening of the global bound. No Lean kernel check, no global structure result, no external novelty claim.

## 5. Next obstruction
This replaces one part of the repair estimate by exact residual capacity. To close the conjecture one still needs a sharp simultaneous horizon bound or a structural reduction controlling nonbipartite protected sets and cut changes. Optimizing a cut of L alone is not established to preserve the objective.
