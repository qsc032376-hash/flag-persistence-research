# Maximal total persistence — Phase II

Beers & Botnan, *Extremal Betti Numbers and Persistence in Flag Complexes*, SoCG 2025, Conjecture 34 and Theorem 31. DOI: 10.4230/LIPIcs.SoCG.2025.14.

## Reproduction

```
g++ -O3 -std=c++17 quotient.cpp -o quotient
./quotient 4 9 > results.csv 2> layers.csv
g++ -O3 -std=c++17 crosscheck_gf3.cpp -o crosscheck_gf3
./crosscheck_gf3 4 9 > crosscheck_gf3.csv 2> crosscheck_gf3_layers.csv
diff results.csv crosscheck_gf3.csv
diff layers.csv crosscheck_gf3_layers.csv
```

The primary computation uses GF(2); the cross-check uses GF(3), oriented triangle boundaries and canonicalization of the complement. Both share the same individualization/refinement and DP framework; this is not a fully independent implementation. Phase I's labeled DP agrees for n=4..7. Layer logs have columns n,edge_count,number_of_isomorphism_classes,max_prefix_all,max_prefix_hit,max_prefix_avoid; -1000000 is an unreachable sentinel, not a numerical optimum. All CSV final maxima are identical between the two fields. No n=10 full calculation has been performed. No formal proof assistant has certified the code. The finite verification is not a general theorem.

## Correctness argument

Canonicalization starts from one vertex color and repeatedly refines each color by its vector of neighbor counts into ordered colors. A nonsingleton color is selected deterministically, individualization branches over its vertices, and the lexicographically minimum resulting adjacency bitmask is used. Branches for two vertices with identical adjacency outside the pair can be merged because their transposition is an automorphism preserving all colors. Refinement and branching are equivariant under isomorphism; every leaf represents the same graph under a relabeling. Therefore canonical keys coincide iff graphs are isomorphic. The complement variant applies the same argument to complements.

Start with the empty graph. From every representative of each edge-count layer, add each missing edge and canonicalize the result. Any graph can be reduced to the empty graph one edge at a time; by induction and equivariance all isomorphism classes are visited. Conversely, each transition is realized by adding one edge to some representative, and an isomorphism transports any prefix to the needed representative. Thus dynamic programming on this quotient preserves the optimum. Each state holds three maxima: all paths, paths visiting a balanced Turan graph, and paths avoiding all graphs isomorphic to the balanced Turan graph. At the canonical Turan state the hit maximum is assigned the unrestricted maximum and avoidance is made unreachable. Each visited state contributes its first Betti number once. Betti numbers are computed by m-n+c-rank(boundary_2), with the appropriate field and signs. Full-graph maxima give M, H, N respectively.

## Working conjecture

Let H_n be the optimum through a balanced complete bipartite graph and N_n the optimum avoiding every such graph. For n>=4, conjecture H_n-N_n=floor(n/2)-1. Verified computationally for n=4..9 over GF(2) and GF(3). This is a candidate research statement, not a claim of novelty or a general proof.

## Proven local swap lemma (all fields)

Let T=K_{a,b}, 2<=a<=b. Let f be an internal edge in the b-part and e a cross edge. Consider an adjacent pair of additions ... T-e, T, T+f ... and interchange e and f. Only the middle graph changes, to T-e+f. Both middle graphs are connected because deleting a single edge from K_{a,b} leaves it connected. The new middle graph contains precisely a-1 triangles if e meets f and a triangles otherwise. These triangle boundaries are independent over every field: each triangle has a cross edge belonging to no other triangle. Both middle graphs have ab edges, so the difference in beta_1 equals the number of triangles. In particular if e meets f, swapping loses exactly a-1 total persistence. Conversely any avoiding chain with this local configuration can be improved by repairing that pair, gaining at least a-1.

By the constrained optimal construction in Theorem 31 (with the larger part first for odd n; parts exchangeable for even n), there exists an optimal through-T chain whose first internal edge f lies in the larger part. Relabel the prefix through T using a partition-preserving automorphism so its last cross edge meets f, without altering any prefix objective. Swapping these two consecutive edges gives an avoiding filtration: only the step with ab edges could be a balanced Turan graph, and that step now has triangles (a-1>=1). Thus N_n >= H_n-(a-1), i.e. H_n-N_n <= floor(n/2)-1. This uses the paper's established constrained optimum; no general lower bound is proved. The local lemma does not imply that every optimal avoiding chain admits this repair. That is the remaining obstacle. Originality of the lemma has not been established.
