# XCIV, fourth continuation: exact clone-lifetime identities and constructive ascent

Scope. Q counts ordered pairs (e,f) for which e is an original triangle-free prefix edge, present and contained in no triangle immediately after event f. All prefix edges precede all remaining edges. Unlike the disjoint-pair objective D, this includes shared-endpoint and equal-edge pairs. No assertion about finite Betti persistence or the global asymptotic optimum is made.

## Exact deletion-and-duplication identity

Take nonadjacent vertices u,v. Delete v, restricting the order of every surviving edge and taking the induced prefix. In that restricted order let q be the score, R the number of successful ordered pairs with u in their union, S the number of successful pairs with u in both edges (including equal edges), d the prefix degree of u, and K the number of events (e,f) for which e is a live original edge immediately before f, is dead immediately after f, and both edges contain u. In particular e and f are different in K.

Replace u by r independent twins, including u itself. Every event ua is replaced by the r consecutive edges between the copies and a, in a fixed copy order. Insert all edges internal to the twin class at the end. The original prefix remains triangle-free, since triangles in the duplicated cross-class graph project to triangles of the base graph. At complete block boundaries an original edge is live exactly when its projection is live. During a block, an edge disjoint from u that dies because of that block dies at its first copy; if the dying edge and the insertion share u, each copy of the dying edge dies at the corresponding insertion of f. The latter assertion follows because the other endpoint of e and that of f are already adjacent, and no two twins are adjacent. If e contains u and f does not, the single event kills all copies simultaneously whenever it kills the base edge. These exhaust the possibilities.

For a successful base pair (e,f), the number of successful lifted pairs is 1 if neither edge contains u, r if exactly one does, r^2 if both contain u and are distinct, and r(r+1)/2 if e=f contains u. The last count comes from the triangular sum over the prefix block. A base pair counted in K contributes an additional r(r-1)/2, since the copies not yet killed survive at the earlier copy insertions. All other unsuccessful base pairs contribute zero. For a base graph with at least three vertices, by the end of all cross-class blocks every original edge is in a triangle; internal clone-class events contribute zero. The two-vertex base case with r=2 used for a nonadjacent clone in a three-vertex graph also has zero contribution at the appended internal edge. Consequently, for base size at least three (or the two-vertex, two-copy case),

    Q_r = q + (r-1)R + binom(r,2)(2S-d+K).

In particular for r=2 the score of the explicit clone u -> v is

    Q_clone = Q_{-v} + R + 2S - d + K.

Since S>=d (every prefix edge containing u contributes its equal-edge pair) and K>=0, the discrete second difference in r is 2S-d+K >= d. This is unnormalized convexity in one clone multiplicity, with all other vertices and the base order fixed. It is NOT convexity under fixed total mass, because the latter changes other weights and mixed terms.

## Direct criterion without recomputing the restricted graph

In the original order write A_u,A_v for the numbers of successful pairs whose supports include u but not v, or v but not u, respectively; B for the number including both. Write S_{u,not v} for successful pairs whose two edges contain u but neither contains v, and K_{u,not v} for the analogous shared-endpoint death events. Nonadjacency implies that the degree d_u is unchanged by deleting v. Deleting v cannot kill an originally surviving edge; it can restore additional pairs. Thus

    Q_clone >= Q + A_u-A_v-B + 2 S_{u,not v}-d_u + K_{u,not v}.

To justify the last term even when deletion resurrects a dying pair, note that an originally dying wedge either remains a dying wedge (yielding one successful clone pair), or becomes a successful wedge (yielding four successful clone pairs, not already counted by the old successes). Hence the lower bound does not double count. Add the two directed lower bounds and divide by two to obtain a sufficient nondecrease criterion:

    2(S_{u,not v}+S_{v,not u}) + K_{u,not v}+K_{v,not u} >= 2B+d_u+d_v.

Strict inequality implies strict improvement. This is a finite Q criterion, not the earlier four-distinct-vertex criterion. It is sufficient only. For fixed n and a supplied order the direct calculation or exact formula does not require optimizing the new graph.

## Finite constructive ascent

`exact.cpp` is the earlier full suffix-mask solver adapted to recover one maximizing order. `verify.py` uses an independent adjacency-bit simulation to score all such orders and all constructed clones. It enumerates the 88 connected triangle-free atlas graphs on 3--7 vertices, plus the 267 connected triangle-free graphs from the earlier exhaustive eight-vertex graph6 list (included here). It tests all nonadjacent unequal-neighborhood, degree-nondecreasing, connected clone directions, 6,266 directions total. There are 340 non-complete-bipartite graphs among these 355 graphs. With one deterministically selected optimum per graph, the direct inequality certifies strict ascent for 336 graphs; the exact deletion formula certifies strict ascent for 337 graphs, and equality for the remaining three. There are no strict failures of the best constructed direction. The sum of resurrected successful pairs after deletions across tested directions is 318. These results are in constructive.csv. `verify.py` also checks the exact formula and direct inequality on 4,386 seeded random clone directions, in 500 base filtrations.

`tie.py` relabels the three equality-only examples and recovers alternate optimal orders, finding strict ascent for two of them: EhUg 48->49, FlhWo 90->91. The third (GlhWtK) remains at 155 in 40 relabel attempts but increases its prefix from 15 to 16 edges. The witness records the relabeling, clone direction and optimal old suffix. `multi.py` tries every one of the 66 two-position suffix swaps in that constructed 16-edge-prefix graph. Swapping (3,7) with (3,6) raises its score from 155 to 156. The resulting suffix, with zero-based labels, is in verification.txt. Thus all 340 non-complete-bipartite graphs tested have a strictly improving explicit connected, degree-nondecreasing clone construction, allowing one additional swap in one case. The target is not separately globally optimized in this certification. Finding the initial optimal order is still exponential. This re-establishes the finite selective-ascent theorem constructively; it does not prove an unbounded-size theorem.

`multi.py` also checks the r-copy identity for r=1,...,5 on 400 seeded random base filtrations, totaling 2,000 tests and 72,420 insertion events. All assertions pass. The equality cases, alternate orders and final swap are reproducible using the files in this package.

## Reproduction

Python 3, NetworkX, C++17 compiler. Run:

    g++ -O3 -std=c++17 -shared -fPIC exact.cpp -o exact.so
    python verify.py
    python tie.py
    python multi.py

The previous exhaustive graph6 list is used as a fixed input, not regenerated here. The precise scope is the prefix-only Q objective, with unrestricted suffix permutations. The main remaining challenge is proving existence of a pair satisfying a sufficient ascent condition (or an improving repaired clone) for arbitrary n. The one-coordinate convexity identity cannot by itself handle mass transfers among several classes, and the known arbitrary-pair cloning obstruction from Phase 88 still applies. No global constant update, five-cycle coverage scan, external review or Lean verification is claimed.
