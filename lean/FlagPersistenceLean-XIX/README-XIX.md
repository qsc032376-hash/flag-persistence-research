# Lean-XIX — Exact retained-time repair and finite obstructions

Scope: the prefix-only objective of XVIII. No global conjecture or homological transfer claim.

## Exact dynamic program

Use XVIII notation, and enumerate T in original order f_1,...,f_m. Let L_i be the original old live set after f_i, and W_i the old edges in a triangle with f_i and an added patch edge. The original live sets are decreasing. For a retained set S, let U_i be the union of W_j over retained j<=i. The exact old-edge repair penalty is
 C(S)=sum_{i notin S}|L_i|+sum_{i in S}|L_i intersect U_i|.
By XVIII, Q(H,pi)-Q*(J)<=-D(D+1)/2-A+C(S).
Define mu=min_S C(S). Then 0<=mu<=lambda (XVIII), and the resulting bound is at least as strong. It is exact for this penalty, not for the full repaired score, since new J edges and appended rewards are ignored.

Initialize DP[empty]=0. At event i, from state U of cost c, either drop: keep U, add |L_i|; or retain: replace U by U union W_i, add |L_i intersect (U union W_i)|. Merge identical states by minimum. Induction on i proves exactness; every choice sequence appears and its costs match C. Complexity O(m 2^h) set operations, not polynomial generally.

### Live-frontier compression
Before event i discard U outside L_i, because no such edge can occur in any later live set. After each transition intersect the next state with L_{i+1}. This preserves every possible future incremental cost and reduces the number of states at event i to at most 2^{|L_i|}. Moreover a state U with cost c dominates any V containing U with cost >=c: mimic every future choice, preserve inclusion under union and intersection, and incur no larger increments. This gives exact antichain-style pruning; no general polynomial bound is claimed.

### Independent components
Build a graph on event indices, joining j<i whenever W_j intersects L_i. For the exact penalty, all cross-event interactions lie on these edges. The cost of choosing retain/drop at i depends only on choices in its connected component (and the self term W_i). Thus mu is the sum of component minima. This is exact even for non-contiguous components; each component can run the same DP using its event subsequence. In constructing this graph one may omit edges for old edges not in L_j, since L_i is decreasing. Isolated events cost min(|L_i|,|W_i intersect L_i|).

## Finite checks and obstructions
Edge order for n=5 is lexicographic: 01,02,03,04,12,13,14,23,24,34. Masks below use bit k for edge k. A seeded 15000-attempt generator produced 13225 nonempty proper H subset J schedule cases; repeated instances possible. Exhaustive retained-subset enumeration found 109 strict improvements mu<lambda; 58 violations of lambda<=budget; 51 violations of mu<=budget; 7 cases in which even the actual best stable-partition repair score was below the original schedule. Budget=D(D+1)/2+A. These are not uniform random graph samples or counts of distinct graphs.

Example (strict relaxation gap at threshold): H=14, J=15, pi=[4,6,7,5,9,0,8]. lambda=5, mu=4, budget=4, original Q=14, best actual stable-partition repair Q=14. Thus exact DP certifies non-decrease where cut relaxation does not.

Example (exact penalty still insufficient): H=130, J=386, pi=[0,5,3,9,6,8,4,2]. lambda=mu=4, budget=3, original Q=13, best actual repair Q=16. The extra new-edge and appended rewards matter.

Example (actual fixed-target repair obstruction): H=11, J=15, pi=[7,5,9,6,2,8,4]. lambda=mu=6, budget=4, original Q=16, best actual stable-partition repair Q=14. This matches the isolated-vertex fixed-cut obstruction in XVII up to relabeling. It does not refute comparison to the best cut or to unrestricted extremizers.

## Remaining work
The naive universal lambda-A inequality for arbitrary H subset J is false. Even mu-A cannot satisfy it in general. A valid global strategy must choose the target structurally, include actual repair rewards, or impose and prove suitable hypotheses. Live-frontier compression is a new exact computational reduction, not a proof of the global conjecture. No Lean kernel check performed.
