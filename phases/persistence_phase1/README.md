# Maximal total persistence — Phase I

Target: Beers & Botnan, SoCG 2025, Conjecture 34, https://doi.org/10.4230/LIPIcs.SoCG.2025.14.

Field: GF(2). All graphs are labeled on vertices 0,...,n-1. Edges are indexed in lexicographic order (u,v), u<v. The integer bitmask indexes all graph states. The objective includes the initial and terminal graph, both with beta_1=0.

## Reproduce

```
g++ -O3 -std=c++17 verify.cpp -o verify
./verify 7 > results.csv
python3 crosscheck.py
```

The primary program computes beta_1 = m-n+c-rank(boundary_2) with disjoint-set connectivity and binary column elimination; then F(G)=beta_1(G)+max F(G-e). A separate suffix DP computes the constrained maximum through a fixed balanced complete bipartite graph; relabeling invariance makes this equal to the maximum through any balanced Turan graph. The avoid-all DP forbids every such labeled graph, not merely one representative. NA means no admissible filtration exists. The last CSV field encodes a global maximizing edge order, not necessarily a unique one.

The independent Python crosscheck uses graph traversal and row elimination, and verifies the three objective values for n<=6. n=7 is verified by the primary implementation only. Neither implementation is formally verified. Results are finite, not a general proof. The program is intentionally limited to n<=7; n=8 requires 2^28 labeled states. No claims about fields other than GF(2) are made by the numerical computations.

## Structural lemma (all fields)
If A,B are disjoint nonempty graphs and G=A*B is their graph join, X(G)=X(A)*X(B). The reduced homology join formula over a field yields beta_1(G)=(c(A)-1)(c(B)-1). Therefore after a balanced complete bipartite graph is reached, first Betti numbers depend only on connectivity of the two induced graphs. This identity is already known in the source (Proposition 5); it is not a novel result.

## Next
Use graph isomorphism or a certified canonical-state compression for n>=8, and investigate a general bound on the optimum that avoids all balanced Turan graphs. The strict gap observed for n=4,...,7 is evidence only.
