# Independent replay of the small-n maxima M_7, M_8, M_9 — Jiamin Gu

Research date: 2026-12-14. Author: Jiamin Gu.

## Scope and status

This workstream independently recomputes the three values tabulated in [Junrui's size/field RESULTS.md](https://github.com/qsc032376-hash/flag-persistence-research/blob/3d09cbf1ac649ecba9eea07f2de5de46e3f153dc/workstreams/junrui/RESULTS.md), section 3:

> n = 7..9: "Yes in archived computations; maxima 37,74,134 ... Phase I/II computations, not rerun here."

All three values are reproduced by the exact searches below, with no archived edge order, search program or score used. The computed maxima are **M_7 = 37, M_8 = 74, M_9 = 134**.

The work is finite (n <= 9) and does not address the unrestricted conjecture or any larger n. No Lean formalization was run, and no formal/kernel verification is claimed. The normal-form reduction and the field-independence statement are taken from Junrui's workstream; the reduction's correctness argument is reproduced below so that the n=9 search is self-contained.

## Definitions, field, and exact rank

For a complete edge order `pi = (e_1, ..., e_N)` on n labeled vertices, `N = C(n,2)`, let `G_i` be the graph with edge set `{e_1, ..., e_i}` and `X(G_i)` its clique complex. Put

`P(pi; F) = sum_{i=1}^N beta_1(X(G_i); F)`,   `M_n(F) = max_pi P(pi; F)`.

For a graph G on n vertices with m edges and c(G) connected components,

`beta_1(X(G); F) = m - rank(d_1) - rank(d_2) = m - n + c(G) - rank(d_2)`,

where `d_2` is the edge-triangle boundary matrix over F. The computations use exact modular Gaussian elimination over GF(2) (implemented with bit masks); there is no floating point, random search or heuristic.

Junrui's RESULTS.md, section 2, records the published small-torsion classification (Adamaszek, *Small flag complexes with torsion*): every graph on at most 10 vertices has torsion-free integral `H_1`, hence `beta_1` is the same over every coefficient field. Therefore `M_n(F) = M_n(Q)` for n <= 10, and it suffices to run the searches over GF(2). The independent witness verifier also recomputes every recorded profile over GF(3); it agrees at every stage.

## Results

Vertex labels are 0-based. An edge order is written left to right (earliest first). The "time" column is the recorded single-threaded search time of the primary run on this machine; timings are machine-dependent.

| n | M_n | one maximizing edge order | first spanning K_{p,n-p} | time |
|---:|---:|---|---|---:|
| 7 | 37 | 3-6, 3-5, 2-6, 2-5, 3-4, 2-4, 1-6, 1-5, 1-4, 0-6, 0-5, 0-4, 2-3, 1-3, 1-2, 5-6, 4-6, 4-5, 0-3, 0-2, 0-1 | yes, stage 12: K_{3,4}, parts {4,5,6} and {0,1,2,3} | 0.249 s |
| 8 | 74 | 3-7, 3-6, 2-7, 2-6, 3-5, 2-5, 1-7, 1-6, 1-5, 3-4, 2-4, 1-4, 0-7, 0-6, 0-5, 0-4, 6-7, 5-7, 5-6, 2-3, 1-3, 1-2, 4-7, 4-6, 4-5, 0-3, 0-2, 0-1 | yes, stage 16: K_{4,4}, parts {0,1,2,3} and {4,5,6,7} | 42.021 s |
| 9 | 134 | 4-8, 4-7, 3-8, 3-7, 4-6, 3-6, 2-8, 2-7, 2-6, 4-5, 3-5, 2-5, 1-8, 1-7, 1-6, 1-5, 0-8, 0-7, 0-6, 0-5, 3-4, 2-4, 2-3, 1-4, 1-3, 1-2, 7-8, 6-8, 6-7, 5-8, 5-7, 5-6, 0-4, 0-3, 0-2, 0-1 | yes, stage 20: K_{4,5}, parts {5,6,7,8} and {0,1,2,3,4} | 2.922 s |

For all three witnesses the displayed order visits a spanning complete bipartite graph for the first time exactly at the stage shown. The n=7 and n=8 witnesses are outputs of the labeled subset DP; the n=9 witness is the output of the normal-form class DP. The n=9 normal-form switch stage is 20, equal to the displayed K_{4,5} stage: its first 20 edges form the connected triangle-free graph K_{4,5}, and every later insertion creates a triangle. The corresponding switch stages in the cross-check logs are 12 for n=7 and 16 for n=8.

### Betti profiles

The following lists give `beta_1(G_i)` after the i-th insertion, i = 1, ..., N, for the edge orders in the table (the empty graph at i=0 has beta_1=0 and is not part of the sum).

n=7 (21 stages):

```
0, 0, 0, 1, 1, 2, 2, 3, 4, 4, 5, 6, 4, 2, 2, 1, 0, 0, 0, 0, 0
```

n=8 (28 stages):

```
0, 0, 0, 1, 1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 8, 9, 6, 3, 3, 2, 1, 1, 0, 0, 0, 0, 0, 0
```

n=9 (36 stages):

```
0, 0, 0, 1, 1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 8, 9, 9, 10, 11, 12, 9, 6, 6, 3, 3, 3, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0
```

The sums are 37, 74 and 134. Before the displayed complete-bipartite stage the graph is triangle-free, so `beta_1 = m - n + c(G)`; at stages 12, 16 and 20 the prefix sums are 28, 58 and 100, respectively.

## n = 7, 8: exhaustive labeled-subset DP

For a labeled graph G, let `dp(G)` be the maximum sum of beta_1 over all orderings of the edges of G, including the terminal stage G. Then

`dp(empty) = 0`,   `dp(G) = beta_1(G) + max_{e in E(G)} dp(G - e)`.

This recurrence is exact by induction on |E(G)|: the last edge of an ordering of G is some e, and conversely an optimal ordering of G-e can be extended by e. Enumerating all 2^{C(n,2)} labeled edge subsets gives M_n. The n=7 run enumerated 2,097,152 states (44,040,192 bit transitions) and the n=8 run enumerated 268,435,456 states (7,516,192,768 bit transitions). The recorded times were 0.249 s and 42.021 s. The programs also reconstruct an optimal order by following equalities in the recurrence backwards.

The quotient searches (full-class and normal-form) independently reproduce 37 and 74; see [crosscheck.txt](crosscheck.txt).

## n = 9: normal-form reduction and its correctness

Call an insertion **free** if it creates no triangle in the current graph, and **legal** if it completes at least one triangle.

**Normal-form lemma (from [Junrui's RESULTS.md](https://github.com/qsc032376-hash/flag-persistence-research/blob/3d09cbf1ac649ecba9eea07f2de5de46e3f153dc/workstreams/junrui/RESULTS.md), section 2).** Any edge order can be transformed, without decreasing P, into one in which all free insertions precede all legal insertions.

**Proof.** Suppose a legal insertion f is immediately followed by a free insertion e. Write the four successive graphs as `G -> G+f -> G+f+e`. The legal insertion f induces a surjection `H_1(G) -> H_1(G+f)` (a cycle using the new edge can be replaced by a cycle in G using a new triangle boundary). The free insertion e induces an injection `H_1(G) -> H_1(G+e)` (no new triangles are created). In the swapped sequence `G -> G+e -> G+e+f`, the edge e is still free in G (G has fewer edges than G+f) and f is still legal in G+e. Only the middle graph changes between the two sequences, and

`beta_1(G+e) >= beta_1(G) >= beta_1(G+f)`,

so the total persistence does not decrease. Repeatedly swapping inverted adjacent pairs (stable sorting) yields an order with a triangle-free prefix H followed only by legal insertions. Legal insertions cannot merge components, because their endpoints already have a common neighbor; hence, as the final graph K_n is connected, H itself is connected. QED.

Thus it is enough to search normal-form orders: a connected triangle-free prefix H followed by legal insertions. The n=9 DP implements exactly this restriction with two phases over isomorphism classes:

* Phase 0 starts at the empty graph and adds only free edges. Since H is triangle-free, every ordering of its edges is a valid phase-0 path; conversely every phase-0 path ends at a triangle-free graph.
* At every connected phase-0 state we may switch to phase 1 at the same graph, keeping the accumulated value.
* Phase 1 adds only legal edges; no further switches occur.

The DP value for a state includes the beta_1 of the newly reached graph. Every normal-form order is a path in this state graph, and every path is a normal-form order, so the terminal value at K_n is the maximum over normal-form orders, which by the lemma equals M_9. No normal-form order is excluded.

To make the finite state space small, states are merged by graph isomorphism. Isomorphic graphs have the same beta_1, and an isomorphism transports free/legal insertions and their children. The canonical key is computed by partition refinement and individualization (a deterministic minimum adjacency bit mask over the refinement tree). As a check on the quotient, the full-class run enumerates the known numbers of unlabeled graphs on 7, 8 and 9 vertices: 1044, 12346 and 274668. The n=9 normal-form run processed 261,597 state-phase entries and 4,083,157 candidate transitions in 2.922 s. An unrestricted full-class DP (no normal-form restriction) processed 274,668 graph classes and 4,944,024 transitions in 3.456 s and returned the same value 134 and the same witness, which independently guards against an overlooked normal form. (State counts include the phase-0 and phase-1 entries of a layer; the quotient is a standard finite DP compression, not a heuristic.)

## Reproduction

Run from the repository root with a C++17 compiler and Python 3.10+ (with assertions enabled; do not pass `-O` to Python).

```sh
g++ -O3 -std=c++17 workstreams/jiamin/replay.cpp -o /tmp/replay
/tmp/replay labeled 7 > workstreams/jiamin/log_n7.txt
/tmp/replay labeled 8 > workstreams/jiamin/log_n8.txt
/tmp/replay normal 9 > workstreams/jiamin/log_n9.txt
python3 workstreams/jiamin/verify.py
```

The recorded runs in this environment used MSVC 14.51.36231 with `/O2 /std:c++17 /EHsc` on Windows; the source uses only standard C++17 (plus guarded popcount/bit-scan helpers for MSVC and GCC/Clang). The logs in this directory are the outputs of the three primary commands above. Cross-checks were recorded with

```sh
/tmp/replay full 7
/tmp/replay normal 7
/tmp/replay full 8
/tmp/replay normal 8
/tmp/replay full 9
```

and saved in [crosscheck.txt](crosscheck.txt). Times printed by the programs are machine-dependent; values and profiles are deterministic.

[verify.py](verify.py) independently parses the logs and checks every recorded claim: that each order is a permutation of all edges, that every stage's beta_1 agrees with a direct matrix-rank computation over GF(2) and GF(3), that the reported first spanning complete-bipartite stage and its parts are correct, and that normal-form witnesses have a connected triangle-free prefix followed by triangle-creating insertions. To run it from any directory:

```sh
python3 workstreams/jiamin/verify.py
```

Recorded verifier summary:

```
log_n7.txt: n=7 mode=labeled M=37 states=2097152 time_ms=249 bipartite=(12, 3) OK
log_n8.txt: n=8 mode=labeled M=74 states=268435456 time_ms=42021 bipartite=(16, 4) OK
log_n9.txt: n=9 mode=normal M=134 states=261597 time_ms=2922 bipartite=(20, 4) OK
crosscheck#1: n=7 mode=full M=37 states=1044 time_ms=5 bipartite=(12, 3) OK
crosscheck#2: n=7 mode=normal M=37 states=901 time_ms=4 bipartite=(12, 3) OK
crosscheck#3: n=8 mode=full M=74 states=12346 time_ms=103 bipartite=(16, 4) OK
crosscheck#4: n=8 mode=normal M=74 states=11260 time_ms=80 bipartite=(16, 4) OK
crosscheck#5: n=9 mode=full M=134 states=274668 time_ms=3456 bipartite=(20, 4) OK
All witness and profile checks passed over GF(2) and GF(3).
```

## What was and was not verified

Reproduced exactly here: the values M_7=37, M_8=74, M_9=134; a maximizing edge order for each n; every stage's beta_1; and the fact that each displayed order visits a spanning complete bipartite graph (K_{3,4}, K_{4,4}, K_{4,5} at stages 12, 16, 20).

The maximality claims rest on the exhaustive DP recurrences and, for n=9, on the cited/proved normal-form lemma. The canonicalization program is not formally verified; its class counts match the known unlabeled-graph counts, and labeled, full-class and normal-form computations agree. The independent verifier checks the recorded witnesses and profiles, not maximality. No Lean file was run or checked. Nothing here claims a solution of Conjecture 34 or a result for n >= 10.
