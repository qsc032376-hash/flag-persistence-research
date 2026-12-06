# Lean-XXIII — Odd-cycle obstruction and combined packing bounds

Scope: protected-edge plateau capacity from XX. All results concern prefix-only reward; no claim of a proof of Conjecture 34.

## 1. Exact C5 capacity

Suppose the protected set contains the edges of a five-cycle C. First protect only C. Within its five vertices every chord joins vertices at distance two along C and hence completes a triangle containing a protected edge. Thus all five chords must remain absent. Every outside vertex has an independent neighbor set in C, of size at most two. Every independent subset of C5 extends to an independent set of size two, including the empty set. Fill such an extension separately for every outside vertex and fill every edge between outside vertices. This preserves C and attains exactly five internal omissions and three omissions per outside vertex. Therefore, for L=C5,
 T_max(G,L)=m-3n+10.
For any larger L containing C5, this is an upper bound.

## 2. General odd-cycle obstruction

Let protected L contain an odd cycle of length s=2r+1, r>=2. (A protected triangle is impossible.) Every neighbor set in these s vertices is independent in the protected cycle and has size at most r. In particular the completed graph restricted to those vertices has degree at most r, and thus at most floor(sr/2) edges. Outside vertices have at most r incidences each to the cycle. Hence any safe completion leaves at least
 B_r(n)=binom(s,2)-floor(sr/2)+(n-s)(r+1)
missing edges. This need not be attained for general odd cycles or arbitrary existing G.

For n>=s, B_r(n)-(3n-10) is nondecreasing in n, with slope r-2. At n=s the difference is ceil((2r+1)r/2)-6r+7=ceil((r-2)(r-7/2)), nonnegative for every integer r>=2 (r=3 gives ceil(-1/2)=0). Thus every nonbipartite protected graph satisfies
 T_max(G,L)<=m-3n+10.
The C5 example proves this bound sharp as a uniform bound over all nonbipartite protected graphs (not necessarily for fixed edge count).

## 3. Max-cut triggered horizon penalty

Let c be the maximum cut size of L. Every bipartite subset of L is contained in the edges of some cut and has at most c edges; conversely the maximum cut edges form a bipartite subset. Therefore any surviving subset of size k>c is nonbipartite. In the notation of XX,
 H_k(G,L)<=m-3n+10 for c<k<=|L|.
For k<=c the single-edge bound m-n+2 still holds. Summation yields, when L is nonbipartite and p=|L|,
 residual reward <= c(m-n+2)+(p-c)(m-3n+10)
 =p(m-n+2)-(p-c)(2n-8).
Computing c exactly can be hard; any certified upper bound on c may safely replace c. The penalty is nonnegative and strictly positive for nonbipartite L. It is of order at most n^3, so this alone does not close a leading-order n^4 gap.

## 4. General disjoint-block packing bound

Choose vertex-disjoint protected subgraphs F_i on sets V_i of sizes s_i, with independence numbers alpha_i, and let t=n-sum_i s_i. Every safe completion has at most floor(s_i alpha_i/2) internal edges in V_i, and at most min(s_i alpha_j,s_j alpha_i) edges between distinct V_i,V_j: count incidences by rows and columns, each a protected-independent neighbor set. An outside vertex has at most alpha_i neighbors in V_i. These are disjoint categories of missing edges. Consequently total omissions are at least
 sum_i [binom(s_i,2)-floor(s_i alpha_i/2)]
 +sum_{i<j}[s_i s_j-min(s_i alpha_j,s_j alpha_i)]
 +t sum_i(s_i-alpha_i).
Subtract from m for a capacity upper bound. Replace an internal term by any stronger valid internal bound, e.g. binom(a,2)+binom(b,2) for a protected biclique K_{a,b}. No assumption of joint attainability is required; only lower bounds on disjoint omissions are added. This is a general combination of odd-cycle and bipartite block penalties. Optimizing the packing and deriving a sharp global extremal inequality remain open.

## 5. Finite validation and limitations

The joint XXII/XXIII seeded generation on n=5,6,7 included 180 C5 and 360 biclique states, all exact capacity checks passed, across 1,796,224 enumerated missing-edge subsets. The C5 cases explicitly include nonbipartite protected sets. The more general odd-cycle, max-cut, and packing bounds above are proved analytically but have not yet been separately benchmarked. No Lean kernel check, no global repartitioning theorem, and no claim of external novelty.
