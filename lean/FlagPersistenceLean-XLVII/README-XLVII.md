# XLVII — Exact completion-first rectangle DP, and a counterexample to the proposed cubic correction

This note responds to Youyang's report supplied in chat. The report's bundle was not attached here; we have not audited its branch or the two reported n=9 SC-E counterexamples. We independently establish a rectangle result and test it. The unrestricted asymptotic conjecture remains open.

Let H=K_{p,q} minus X times Y, with |X|=x<p, |Y|=y<q, x,y>0. The parts are A,B. Write D=xy, h=pq-D. Q is the original-edge lifetime sum (not finite Betti total). The prefix contributes h(h+1)/2 independently of its order.

## Theorem 1 (exact completion-first optimum)
Define r(0)=0 and r(i)=min{t>=2: binom(t,2)>=i} for i>0. For i internal A edges and j internal B edges, set
 L(i,j)=(p-r(i))(q-r(j))-(x-r(i))_+(y-r(j))_+.
Define F(0,0)=0 and for other grid states
 F(i,j)=L(i,j)+max{ F(i-1,j) if i>0, F(i,j-1) if j>0 }.
Then the maximum over orders filling the whole missing rectangle before any internal edge is
 Q_fill(H)=h(h+1)/2+Dh+F(binom(p,2),binom(q,2)).
In particular Q*(K_{p,q}) is the same formula with x=y=0 (all suffix orders are internal).

Proof. Filling missing cross edges creates no triangle, so the first D suffix steps contribute Dh. Once the cross graph is complete, an original edge uv is nontriangular if and only if both endpoints have internal degree zero: any internal neighbor of either endpoint supplies a triangle, and every triangle containing uv uses such an internal edge. With i internal edges at least r(i) vertices are nonisolated, since t nonisolated vertices can carry at most binom(t,2) edges. If the actual nonisolated sets have sizes a>=r(i),b>=r(j), the count of original edges induced between the remaining isolated sets is at most the maximum over all isolated sets of sizes p-r(i),q-r(j). This follows by extending the actual isolated sets to those sizes and monotonicity of edge counts. At the prescribed sizes one minimizes the missing rectangle count by choosing as few X and Y vertices as possible; the minimum is (x-r(i))_+(y-r(j))_+. This proves the upper bound L(i,j). Simultaneous attainment: in each side choose a vertex order listing the hole class first, and insert internal edges in clique-growth order (increasing larger endpoint, then smaller). At i>0 the first r(i) vertices are precisely the nonisolated ones. Thus for every interleaving the bound is attained at every state, and grid DP optimizes over all interleavings. QED.

The DP costs O(p^2 q^2) arithmetic operations and O(q^2) rolling memory. This is an exact polynomial-time calculation of the restricted optimum; it does not assert Q_fill=Q* for arbitrary H or all rectangles.

## Corollary 2 (quadratic penalty under completion-first)
Q_fill(H) <= Q*(K_{p,q})-D(D+1)/2.
Proof: L(i,j)<= (p-r(i))(q-r(j)), so F_H<=F_K. The difference between the K prefix contribution and the H prefix plus D fill rewards is precisely D(D+1)/2. QED.

## Lemma 3 (which early internal edges are genuinely obstructive)
Call an internal A edge mixed if exactly one endpoint belongs to X, and an internal B edge mixed if exactly one endpoint belongs to Y. If a suffix order has no mixed internal edge before its last missing cross edge, moving ALL missing cross edges to its beginning (preserving both relative orders) weakly increases Q_H. Proof: at any stage before the last fill, each internal edge joins vertices with identical original opposite neighborhoods. An original edge with a nonisolated internal endpoint therefore already has a triangle using an original opposite edge; with two isolated endpoints it has no triangle. Thus the original live set depends only on the internal-edge history, not on which missing cross edges have been inserted. For each original internal insertion before the last fill, moving all fills earlier leaves its live count unchanged; the later internal stages have exactly the same graph. Each fill insertion in the modified order has reward h, at least its original reward. Sum. QED.
This proves the full completion-first inequality for orders satisfying this condition, and isolates the only missing exchange step: control of mixed internal edges BEFORE the last fill. We have not shown that an optimal order can be chosen with this condition.

## Counterexample to the reported explicit cubic correction
The proposed equality Q*(H)=Q*(K)-D(D+1)/2-x*binom(y,3) (with p<=q) is false. Even allowing interchange of sides when p=q does not repair it. Take p=6,q=7,x=3,y=6 (connected because x<p,y<q). K has Q*=1133 by Theorem 1. For H, h=24,D=18. The prefix+fill reward is 300+432=732. After filling, use hole-first vertex orders and internal clique growth on each side; interleave edge runs A^3 B^10 A^3 B^5 A^4 B^6 A^5. The live sums over these runs are respectively 64,90,12,10,4,0,0, totaling 180. Hence Q*(H)>=912, whereas the proposed formula equals 1133-171-60=902. This refutation needs no unrestricted exponential solve at n=13. The exact completion-first value is 912. The quadratic bound is 962 and is NOT refuted. Another n=13 case (p,q,x,y)=(6,7,4,6) gives completion-first 765 vs predicted 753. Even using the min of the two cubic corrections on equal-sized parts fails as an equality at (7,7,6,6), where Q_fill=719 vs predicted 724; this latter discrepancy alone would not refute an unrestricted equality.

## Actual computations (run in current container)
verify.cpp enumerates all suffix subsets of each connected rectangle instance with 4<=n<=8, 2<=p<=q, 1<=x<p,1<=y<q, plus K cases as cross-checks. It computes exact original edge deaths via all triangle witness masks and the exhaustive Bellman recurrence. All 42 rectangle instances have Q*=Q_fill. The unqualified cubic formula agrees on 40 of 42; both exceptions have p=q=4 and can be corrected by swapping side labels. scan.py computes Q_fill for every such labeled class-size tuple through n=20. 2,565 tuples tested, 163 discrepancies with the raw cubic formula, 51 after taking the smaller cubic correction when p=q. This latter count is discrepancies of the *restricted* score; only cases whose Q_fill exceeds the predicted full score necessarily disprove the full equality. The n=13 counterexample is one such case. Results are in results.txt and scan-results.txt.
 
## Next target
Prove or refute the existence of a completion-first optimal order in connected single-rectangle defect graphs, using the mixed-edge characterization. Even a proof would establish only this specific bipartite family, not SC-E for all near-extremizers. The latest XLVI global bound is unchanged. No Lean kernel certification or independent external review. No changes to collaborators' branches.
