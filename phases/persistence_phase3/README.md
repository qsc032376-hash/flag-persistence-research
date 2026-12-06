# Phase III: A 12-vertex counterexample to Conjecture 34

Reference: Lies Beers and Magnus Bakke Botnan, *Extremal Betti Numbers and Persistence in Flag Complexes*, SoCG 2025, DOI 10.4230/LIPIcs.SoCG.2025.14. Conjecture 34 concerns all edgewise filtrations of flag complexes. Theorem 16 gives the colex optimal prefix through the balanced Turan graph; Theorem 31 gives the optimal continuation among filtrations passing through it.

## Explicit all-fields counterexample

Use vertices 1,...,12. First build K_{6,5} on 1,...,11 by adding the edges of the odd/even bipartition in increasing order of their larger endpoint, breaking ties by their smaller endpoint. This uses 30 edges. For the balanced path connect vertex 12 to the six odd vertices, producing K_{6,6} at stage 36. For the counterexample connect vertex 12 to the five even vertices, producing K_{5,7} at stage 35. Both paths have identical Betti profiles up to and including stage 35, with sum 370.

Within a side, use colex order (build nested cliques). Label the balanced sides A (odd vertices) and B (even vertices including 12); label the unbalanced sides A (even vertices excluding 12) and B (odd vertices plus 12). The balanced continuation after stage 36 is B^6 A^6 B^4 A^4 B^5 A^5; the unbalanced continuation after stage 35 is B^15 A^6 B^6 A^4. Exponents count single edges, not cliques. After all cross edges are present, beta1=(c(A)-1)(c(B)-1) by the join formula (all fields). These sequences give:

| Stages | Balanced | Unbalanced |
|---|---:|---:|
| 0..35 | 370 | 370 |
| 36 | 25 | 20 |
| 37..66 | 124 | 130 |
| Total | 519 | 520 |

Why 519 is an upper bound for every through-balanced path: Theorem 16 certifies the prefix through stage 36. For a side of size p with i internal edges, its component count minus 1 is at most p-k, where k is the smallest positive integer with C(k,2)>=i: with c components the maximal edge count is C(p-c+1,2), by concentrating all nonisolated vertices in one component. Colex achieves equality at every i. Thus the exact inclusive continuation optimum for K_{p,q} is the grid DP with weights w(i,j)=(p-k(i))(q-k(j)), initial D(0,0)=w(0,0) and D(i,j)=w(i,j)+max of its existing predecessors. For p=q=6 the terminal value is 149, including stage 36. It is attained by the balanced word above (also the construction of Theorem 31). Hence H_12=370+149=519. The explicit unbalanced chain gives N_12>=520 and contradicts Conjecture 34 and both Phase I/II stronger conjectures. No assertion that 520 is the global optimum, or that 12 is the smallest counterexample. Full n=10,11,12 enumerations have not been performed.

## Reproduce

```
python counterexample.py
# Generates counterexample_n12.csv; verifies every stage over GF(2), GF(3)
g++ -O3 -std=c++17 suffix.cpp -o suffix
./suffix 4 9 > suffix.csv
g++ -O3 -std=c++17 join_search.cpp -o join_search
./join_search 80 > join_search.csv
```
The matrix verifier uses oriented triangle boundaries independently of the component formula. The suffix DP over isomorphism classes is adapted from Phase II. The join search is exact only within chains that already contain a complete spanning bipartite graph at its edge count. It computes the exclusive suffix after floor(n/2)*ceil(n/2). Its results are not full global optimizations. No external referee or Lean 4 validation yet; novelty requires independent literature checking.

## Static stability theorem (separate from disproven filtration conjecture)
For n>=4, a=floor(n/2), b=ceil(n/2), every non-Turan graph G with ab edges has beta_1(X(G)) <= (a-1)(b-1)-(a-1), over any field; the bound is attained by T-e+f, where f is an internal edge on the larger side meeting the deleted cross edge e. Proof: If triangle-boundary rank r<a-1, choose r coordinate pivots injective on the boundary span. Removing those edges gives a triangle-free H with >ab-a+1 edges. A nonbipartite triangle-free graph has at most ab-a+1 edges: take a shortest odd cycle of length 2k+1 (k>=2); the remaining s=n-2k-1 vertices give at most floor(s^2/4)+ks+2k+1 <= floor((n-1)^2/4)+1 edges in total. Thus H is bipartite. Its cut of sizes p,q has d=ab-pq>=0. In G let t internal edges and s' missing cross edges; t<=r, s'=t-d. Since min(p,q)+d>=a, each internal edge has at least a-t common neighbors across the cut. There is at least one internal edge (else G is balanced Turan). Choose all triangles around one internal edge and one cross triangle around each other internal edge. They have independent boundaries by internal-edge coordinates and unique cross-edge coordinates of the first group. Hence r>=a-t+t-1=a-1, contradiction. For connected G the cycle-space formula gives the bound. For disconnected G identify one vertex from each component into a common vertex (flag wedge), preserving beta1 and reducing the vertex number to <=n-1; apply the global extremal bound in Theorem 10, giving the same or smaller value. This theorem does not imply the filtration conjecture: later stages can recover more than the midpoint deficit, as the n=12 witness demonstrates.
