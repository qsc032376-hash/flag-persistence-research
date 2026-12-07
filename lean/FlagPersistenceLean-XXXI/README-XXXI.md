# Lean-XXXI — Degree-profile dynamic program without a regularity hypothesis

Scope: prefix-only lifetime objective Q*. This phase develops a finite upper certificate for arbitrary degree distributions, not a proof that high variance alone rules out extremizers. The new result can be used alongside XXV and XXX. No new unconditional asymptotic constant is asserted.

## 1. Exact degree-quantile cover lower bound

Let H be triangle-free on n vertices with h>0 edges and let C be MaxCut(H), or any certified upper bound for it. Let J contain H and preserve a set S of exactly k>0 edges in no triangle. Write X_v=n-1-d_J(v), M=binom(n,2)-|E(J)|, U={v:d_S(v)>0}, s=|U|.
Write d_1>=...>=d_n for the sorted H degrees and define
 q_k=min{r: sum_{i=1}^r d_i >= max(k,2k-C)}.
For every w the set U minus N_J(w) covers S, since N_J(w) is independent in S. The S-degree sum on N_J(w) is at most min(k,C) (it equals a cut size in S). Thus its complement in U has S-degree sum at least max(k,2k-C). The sum of H degrees of any r vertices is at most the r largest degrees. Consequently |U minus N_J(w)|>=q_k, and X_w>=q_k-1. Counting these nonneighbors over all vertices, with the s diagonal pairs included, gives 2M_U+M_cross+s>=n*q_k. Counting only vertices outside U gives M_cross>=(n-s)*q_k. Hence
 2M >= (2n-s)*q_k-s.
This strengthens the degree-moment cover bound whenever its sorted-degree version is larger. No minimum degree, variance, or spectral assumption is needed.

## 2. Neighbor-degree profile constraint

For each v, let a_v(1)<=...<=a_v(d_H(v)) be the sorted H degrees of its H-neighbors (not the degrees of v itself). If d_S(v)=j>0, the j chosen neighbors have maximum H degree at least a_v(j). Any uv in S has disjoint J-neighborhoods, so d_J(v)+d_J(u)<=n and X_v>=d_H(u)-1. Therefore, defining
 c_v(0)=max(0,q_k-1),
 c_v(j)=max(0,q_k-1,a_v(j)-1) for j>0,
 every feasible J satisfies X_v>=c_v(d_S(v)). Also X_v<=n-1-d_H(v).
This captures the placement of high-degree neighbors, not merely the global degree histogram. In particular a vertex whose original neighbors are all high-degree must pay a substantial omission cost as soon as it has any protected incident edge.

## 3. Support-sensitive integer DP

For a fixed k, compute D_i(r,s) as the minimum sum of c_v(j_v) among choices for the first i vertices with sum j_v=r and exactly s positive choices. Initialize D_0(0,0)=0 and all other states infinity. Transition
 D_{i+1}(r+j,s+1_{j>0}) = min(previous, D_i(r,s)+c_{i+1}(j)),
 for 0<=j<=d_H(i+1), subject to c_{i+1}(j)<=n-1-d_H(i+1).
Keep r<=2k. For a real S its degree vector is one admissible choice; its r is exactly 2k and its support size s satisfies s^2>=4k by Mantel. By XXIX's induced-support cut inequality it also satisfies s^2(2C-h+k)>=8k^2. Thus
 L_k = ceil( 1/2 * min_{s admissible} max(D_n(2k,s),(2n-s)*q_k-s) )
 is a lower bound on M. Indeed the real S gives a particular admissible s and 2M>=sum X_v>=D_n(2k,s), as well as the disjoint-count cover bound. The minimum over all admissible sizes weakens these necessary conditions. No graphicality or mutual consistency of the selected j_v is required; relaxing them is safe for a lower bound. Finite states cannot all be infeasible for k<=h, since J=H preserves every original edge. The DP uses O(n^2*k*Delta(H)) elementary operations per horizon and O(n*k) rolling memory. Computing exact MaxCut is not asserted polynomial; using C=h is always valid and makes the entire certificate polynomial without a max-cut oracle.

## 4. Global objective and comparison

If m=binom(n,2)-h, then H_k(H,H)<=m-L_k by the exact horizon interpretation of XX. Consequently
 Q*(H) <= h(h+1)/2+h*m-sum_{k=1}^h L_k.
The old XXV ranked missing-edge lower bound L_k^XXV is also valid; take max(L_k,L_k^XXV) before summing, not their sum. Neither lower bound is claimed to dominate the other. The new bound is meaningful even when degree variance is large or the graph contains isolates. The DP relaxes simultaneous realizability of surviving sets at different times.

## 5. Actual exhaustive comparisons

Run python3 verify_profile.py (standard library). Enumerated all nonempty labeled triangle-free graphs on n=3,4,5 and all labeled triangle-free graphs on n=6 having at least six edges. For each H, enumerated every suffix subset independently, found the exact minimum number of remaining omissions for at least k surviving original edges, and enumerated all vertex cuts to get C. Compared both new and XXV bounds against this exact static optimum.
2,768 labeled prefixes, 16,425 horizon comparisons, all passed.
New bound strictly exceeds XXV in 4,239 comparisons (25.81%). The maximum of both bounds is exact in 5,605 comparisons. Among 15,897 horizon comparisons on irregular prefixes, 4,028 strictly improve XXV. All irregular prefixes in this particular sample have normalized degree standard deviation at least .05; this is a finite-sample observation, not an asymptotic theorem.
Maximum improvement 3 omitted edges: H=K_{3,3}, k=4, XXV=3, new=6, exact=6.
Irregular example: n=6, H={02,03,04,05,12,13}, degrees (4,2,2,2,1,1), k=1, XXV=2, new=4, exact=4. The variance threshold is checked by the exact integer comparison 400*(n*sum d_v^2-4*h^2)>=n^4.
Counts include multiple labelings and multiple k per graph. Exactness refers to one static horizon, not the full lifetime optimum.

## 6. Status and next steps

The degree-profile DP is an unconditional finite bound for arbitrary triangle-free prefixes. It introduces no new assumption of near-regularity. It is not yet a uniform exclusion of any macroscopic high-variance region at the bipartite benchmark. To get such an exclusion one must optimize or bound the admissible degree profiles jointly with cut and density information and control the horizon sum. No Lean kernel check or claim of novelty relative to literature. Main only; collaborators' branches unchanged.

Junqi's transfer theorem (branch junqi/homology-transfer, TRANSFER.md) gives a route from a future unrestricted asymptotic Q* upper bound to degree-one total persistence. That proof is separate and is not needed for this DP theorem.
