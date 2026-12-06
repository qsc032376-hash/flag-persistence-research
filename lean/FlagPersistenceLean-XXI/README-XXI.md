# Lean-XXI — Component decomposition and exact matching/star horizons

Scope: protected-edge plateau capacity in XX, hence prefix-only objective. No global extremal or homological-transfer claim.

Let G be a simple graph on n vertices, L a subset of its edges none of which lies in a triangle of G, and m=binom(n,2)-|E(G)|.

## 1. Exact decomposition by protected components

Partition all vertices into connected components V_1,...,V_r of (V,L), counting isolates. Partition missing edges into blocks indexed by unordered component pairs, allowing diagonal blocks. An individually forbidden candidate remains forbidden in its own block. Every conflict consists of uw,vw with uv in L. Since u,v lie in the same component, both candidate edges lie in the same block. Thus the conflict graph is the disjoint union of its block graphs, and
 T_max(G,L)=sum_{i<=j} alpha(C_ij).
The maximizing independent sets can be united and inserted in any order. This holds for nonbipartite L too. For distinct i,j the unrestricted conflict graph on V_i x V_j is the Cartesian product L_i square L_j; delete candidates already present and those individually forbidden. The diagonal block is handled by the same triangle rule on unordered vertex pairs. This provides exact independent subproblems, not a claim that each is polynomial in general.

## 2. Matching formula

If L consists of k disjoint edges, then
 T_max(G,L)=m-k(n-k-1).
Proof: partition vertices into k protected pairs and n-2k isolates. Between a protected pair and an isolate at most one edge can be present; the existing edges extend to such a maximum. Between two protected pairs the 2x2 cross matrix must be a partial matching: each row and column has at most one entry. Every partial matching extends to a perfect matching of size two. All isolate-isolate edges can be present and each protected pair already contains its edge. These choices are independent by section 1. The total number of missing edges at a maximal-size completion is k(n-2k)+2 binom(k,2)=k(n-k-1). Subtract from m. No assumption on other existing edges beyond protection.

## 3. Star formula

Let L be a star with k>=1 edges, center u, k leaves, and b existing G neighbors of u outside the star. Then
 T_max(G,L)=m-binom(k,2)-(n-k-1)-(k-1)b.
Proof: all leaf-leaf edges must remain missing. For an outside vertex w already adjacent to u, all k leaf incidences must remain missing. For an outside vertex not adjacent to u, fill all k leaf incidences, leaving only uw missing. These choices respect all existing edges and minimize omissions, since at least one incidence must remain absent. Edges between outside vertices are unrestricted. Sum omissions: binom(k,2)+kb+(n-k-1-b). This includes k=1 and is symmetric in the choice of center in that case.

## 4. Consequence: cheap simultaneous residual upper bound

Let p=|L|, q=nu(L) its maximum matching size, Delta maximum degree. For any k surviving edges S subset L, nu(S)>=ceil(k/(2 Delta-1)) for Delta>=1: take any maximal matching in S and charge every edge to an incident matching edge, each matching edge covering at most 2 Delta-1 edges. Also Delta(S)>=ceil(2k/n). Thus using sections 2 and 3 on subgraphs of S, and writing a=ceil(k/(2 Delta-1)), b=ceil(2k/n),
 H_k(G,L)<=m-max{a(n-a-1), binom(b,2)+n-b-1}.
Indeed a surviving matching of size a and a surviving star of size b are necessary, and each forces the stated number of omissions (ignoring the nonnegative external-neighbor term). If p>0, Delta>=1; both a,b are feasible integers. The stronger matching size q can be used when protecting all L, not for arbitrary k. Sum this bound over k as in XX to bound the residual score. This is a computable unconditional bound, not a sharp universal extremal constant. It does not ensure simultaneous attainment of horizons.

## 5. Actual finite checks

Enumerated/sampled graph and protected-edge states on n=4,5,6 with a seeded generator, skipping empty L. For each state independently enumerated every missing-edge subset and compared actual maximum safe capacity with the sum of component-block maxima. Counts: 2376 states, 695716 global insertion subsets, 2376 decomposition comparisons, 1488 matching formula checks, 1674 star formula checks (overlap possible). All passed. These are not exhaustive for n=5,6, nor distinct isomorphism classes. Section 4 is a direct theoretical consequence and has not been separately benchmarked. Lean kernel verification not performed; global conjecture, simultaneous sharp horizons, and repartitioning remain open.
