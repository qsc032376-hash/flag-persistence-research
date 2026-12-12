# Exact unrestricted optima through 15 vertices

**Computer-assisted theorem.** For every field, $M_{14}=1055$. Every maximizing order passes through $K_{6,8}$. In particular the return to a balanced split at 13 vertices ends at 14. This statement concerns the unrestricted maximum.

The [earlier proof](FIELD.md) excluded all normal orders with at most 35 free edges (ceiling 1036) and all remaining prefixes lacking a dominating pair (ceiling 1054). Normalization puts the free edges first without decreasing persistence. The same census leaves 31,436 dominated connected triangle-free graphs up to isomorphism. Four are complete bipartite. For smaller sides 4, 5, 6 and 7 the exact restricted scores are respectively 854, 996, 1055 and 1046 by the prefix and clique-expansion formulas of [PR 11](RESULTS.md). See the [attaining order](bipartite_witness_n14.json).

The new [binary replay](complete14.log) bounds all other 31,432 dominated cases by 1054, including potential ties with the balanced score. For each such graph H, every supergraph has two induced cones covering its vertices as a partition. The two-piece lemma in FIELD.md proves integral first homology is free. Thus computing binary ranks in this part gives the answer over every field. The previous proof and this run together account for every normal order.

For an independent check of the suffix rank method, the [signed replay](signed14.log) certifies the same ceiling for **all 84,964** non-complete-bipartite cases, with no domination assumption. The two methods share the census, stage envelope, prefix bound, twin test and recursion principle. These checks are not a formal verification of those shared components.

For every optimizer, sorting preserves the identity of its free set. This set must therefore be $K_{6,8}$. If the first internal insertion preceded a remaining cross edge, all cross edges at both endpoints of that insertion must already be present. Otherwise the later cross edge to some opposite vertex would not be free. Moving the next free insertion left across intervening nonfree insertions cannot hurt. Swapping it over the first internal insertion then strictly improves the middle Betti number, since the latter kills at least five units by the independent new triangles. Thus even the unsorted optimizer visits $K_{6,8}$.

## Incremental rank certificates

At a connected m-edge state the first Betti number equals $m-(n-1)-r$ with r the triangle boundary rank. The search starts with no triangles. The new triangles for an insertion are exactly those indexed by current common neighbors. Maintain the span along the recursion, pushing each new pivot index to a stack. Rows of the previous basis are never changed. On returning to a sibling, clearing exactly the pushed pivots restores the old state. The binary version uses full edge coordinates and XOR. The signed version uses the chord coordinates of a fixed spanning tree of the initial connected H. Projection is injective on graph cycles over every field, because a forest has no nonzero cycles.

In the signed version each stored row has entries in $\{0,1,-1\}$, with the first nonzero entry equal to 1. The row for vertices $a<b<c$ has signs $+,+,-$ on $ab,bc,ac$. Carry out signed integer elimination, switching to integer arrays when mask subtraction would produce a coefficient of magnitude two. The array path stops on multipliers above one million in absolute value. At most 105 updates of size at most one million each occur per coordinate, within signed 32-bit range. A row without an admissible unit pivot or with an unrepresentable tail may be discarded. Every retained row is an integral combination of triangle columns and their distinct unit pivots certify independence over every field. The count remains a lower bound even after discards. The parent Betti cap remains valid by suffix monotonicity.

At a child, even a partial rank lower bound gives a valid cap c. If c plus the sum of future layer bounds capped at c fits the remaining budget, skip the rest of its triangles and the child. Otherwise complete the update and recurse with c charged to the budget. As in FIELD.md, memoized budgets apply to the labeled graph, since each proved bound holds for every field and every continuation. Clearing the cache loses only speed. Both programs enumerate all legal children up to actual twin transpositions.

An unsuccessful attempt proves nothing. The signed checker retries a deterministic vertex permutation to change the spanning tree and pivot order, restarting with an empty cache. A single successful labeling suffices by isomorphism. On 14 vertices 84,960 cases passed immediately and four required a second labeling. All cases passed. The first binary run expanded 99,792,561 states and generated 1,798,925,596 children. The signed run counted 213,592,990 expansions and 4,014,978,336 children including retries.

## Replay

Run in this directory after the 14-vertex build and original replay described in FIELD.md. Both C++ programs include search.cpp, and require a GCC or Clang compatible compiler with unsigned 128-bit integers. The recorded compiler was Zig 0.13.0 in C++ mode. On Windows append .exe to executable names.

~~~sh
python -B build.py 14
c++ -O3 -std=c++17 dominated.cpp -o dominated
python -B complete14.py ./dominated 8
c++ -O3 -std=c++17 -DSIZE=14 signed.cpp -o signed14
python -B signed.py ./signed14 10 14
~~~

The Python drivers check graph rows, classify exceptions and require every scheduled case to succeed. Hashes cover sorted per-class records. The graph files are regenerated by build.py. The worker count is configurable. No enumeration of flag torsion graphs is required.

## Closing the earlier size gaps

The [small-size replay](small.log) applies exactly the same signed argument to 7 through 13 vertices. It bounds every non-complete-bipartite class in the searched range by the witness score minus one. The unrestricted maximum and compulsory split are therefore as follows.

| n | First searched h | Smaller-h ceiling | Non-complete classes searched | Maximum | Compulsory split |
|---|---:|---:|---:|---:|---|
| 7 | 11 | 35 | 1 | 37 | 3+4 |
| 8 | 14 | 71 | 4 | 74 | 4+4 |
| 9 | 17 | 130 | 13 | 134 | 4+5 |
| 10 | 20 | 216 | 74 | 221 | 5+5 |
| 11 | 24 | 344 | 202 | 350 | 5+6 |
| 12 | 28 | 518 | 946 | 520 | 5+7 |
| 13 | 32 | 746 | 6,822 | 756 | 6+7 |
| 14 | 36 | 1,036 | 84,964 | 1,055 | 6+8 |

The strict interchange argument above works throughout the table, as the smaller side is at least three. In particular the first strict failure of balanced optimality is 12 even among unrestricted orders. For 2 through 6 the earlier labeled DP and the balanced construction attain the same maximum. The 10- and 11-vertex rows close the gaps left by PR 11. The 12-vertex row rechecks the previous result with a different suffix implementation sharing the same layer recurrence and census method.

Run `python -B small.py` from this directory with c++ on PATH, or supply a compiler command such as `python -B small.py zig c++`. The earlier n=14 signed run used the same calculation before the size and ceiling constants were generalized to include smaller sizes.

## Fifteen vertices

**Computer-assisted theorem.** Over every coefficient field $M_{15}=1441$, and every maximizing order visits $K_{7,8}$. In particular any field-dependent global optimum must have at least 16 vertices.

The [generated layer bounds and census](build15.log) give a maximum upper bound of 1425 for normal prefixes through 40 edges. The remaining 41–56 edge layers contain 730,594 connected triangle-free isomorphism classes. The four complete bipartite cases, with smaller parts 4, 5, 6 and 7, give respectively 1103, 1310, 1420 and 1441. The [attaining order](bipartite_witness_n15.json) includes signed profiles. For the other 730,590 classes the [signed search](signed15.log) certifies the strict ceiling 1440. Of these, 730,534 passed on the first labeling and 56 on the second. The search counted 10,075,474,679 expanded states and 240,780,651,411 generated children including retries. The same strict swap argument forces the visit even before normalizing. The two-piece lemma then implies that the entire order has torsion-free first homology at every stage.

All 16 layer counts agree between the generator and the search after adding back one complete bipartite class at each of 44, 50, 54 and 56 edges. The full search was run once. Its engine is the signed method above with 15 vertices, 105 possible edges, maximum cap 42 and budget 1440. The size dispatch was subsequently generalized to the smaller replays without changing that recursion. This is a computational proof subject to the census and search implementation, without a separate independent 15-vertex search or Lean formalization.

~~~sh
python -B build.py 15
c++ -O3 -std=c++17 -DSIZE=15 signed.cpp -o signed15
python -B signed.py ./signed15 10 15
~~~
