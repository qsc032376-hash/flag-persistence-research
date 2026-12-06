# Phase IX — Weighted block blow-up optimization
Research draft; 2026-12-05. Not externally reviewed or formally verified.

## Scope
Continue the total-persistence extremal problem of Beers and Botnan, SoCG 2025, Conjecture 34 (https://doi.org/10.4230/LIPIcs.SoCG.2025.14). The Phase VI argument identifies C_* = lim M_n(F)/n^4 = lim Q_n/n^4, where Q_n maximizes the sum of counts of edges in no triangle. This phase gives new constructive lower bounds for Q_n and hence C_* using that prior identification. It does not resolve the global optimum. The benchmark from Phase V is approximately 0.043727294221441; Phase VII certified a lower bound greater than 0.0437272.

## 1. Weighted template and contiguous blocks
Take k types with masses w_i>0, sum w_i=1. Replace type i by floor(n*w_i) independent vertices (append leftover vertices and edges at the end). A state records completed cross-block operations ij (all edges between types i,j) and internal clique operations ii (all edges inside type i). A cross-block has normalized duration c=w_i*w_j; an internal block has duration c=w_i^2/2. At a completed state, a cross block is alive (all its edges are nontriangular) exactly when both endpoint types have no internal clique and no third type is adjacent to both. Completed internal cliques contribute no nontriangular edges asymptotically. All masses below are normalized by n^2. Our objective is the limiting normalized sum of nontriangular edge counts, equivalently a time integral of alive mass. Rounding errors vanish for fixed k and fixed positive weights.

For a transition let K be the mass of old alive cross blocks that remain alive after completion, and let A,B denote the masses of old alive cross blocks killed at the first and second endpoint respectively (for internal operations there is only A). In a cross operation ij the two killed sets are disjoint, since ij was absent. If an old alive cross block i-z is killed, j-z must already be completed, so every vertex in i loses its edges to z precisely when first touched by an inserted ij edge. The analogous fact holds at j. Other old alive edges remain alive. If ij is alive after completion, it creates no triangles and contributes a linearly increasing mass c over its duration, giving reward c*(K+c/2).

If ij is triangular after completion, newly inserted ij edges make no asymptotically significant nontriangular contribution: with a common third type they are all triangular immediately; if a completed internal clique is responsible, at most one edge per opposite vertex can remain nontriangular. Thus the additional reward from killed old edges is exactly an endpoint-activation optimization in the continuum.

## 2. Rectangle activation theorem
Let t in [0,1] be the fraction of cross-block edges inserted, and r,s be fractions of the endpoint vertex sets touched. Necessarily rs>=t. The surviving mass is A(1-r)+B(1-s), excluding K. By exchanging endpoint labels suppose A>=B>0. For fixed t the minimum of Ar+Bs under rs>=t and r,s<=1 occurs at r=sqrt(Bt/A), s=sqrt(At/B) for t<=B/A; afterward r=t,s=1. This follows from AM-GM when the stationary point is feasible, and otherwise the minimum is at s=1. Both optimal fractions are nondecreasing, and their product is t. A nested sequence of rectangles of these sizes therefore attains the optimum in the limit: choose a mesh in t, fill each successive larger rectangle, and then send mesh size to zero. At intermediate points the touched fractions are bounded by the mesh endpoint values, so continuity controls the error; floor rounding is negligible as n grows at fixed mesh. This also describes a constructive edge ordering. If B=0 use s=1,r=t (A=B=0 is trivial).

Integration gives
    integral_0^1 min(Ar+Bs) dt = A/2+B-B^2/(6A).
Hence the optimal triangular cross-block reward is
    c*[K+A/2+B^2/(6A)], A=max(A,B), B=min(A,B),
with bonus zero if A=0. This is a homogeneous rational expression in the weights.

For an internal clique operation in type i, use clique expansion (grow one clique one vertex at a time). At fraction t of internal edges, the asymptotically touched fraction is sqrt(t); this is the minimum possible since r touched vertices support at most r^2 of the edge fraction. All killed external alive edges disappear upon first touching their endpoint. The reward of this prescribed internal strategy is c*(K+A/3), since integral_0^1 (1-sqrt(t))dt=1/3. New internal edges have negligible nontriangular mass under clique expansion. If type i has external neighbors, all its new internal edges are triangular immediately, so the internal formula is optimal. If it is isolated, other internal schedules can do better; we use only the clique expansion strategy, not a claim of optimality over every internal ordering.

For fixed weights and these transition rules, a subset-state DP computes the maximum score over all macro block orders, with dp[empty]=0 and dp[S+e]=max(dp[S+e],dp[S]+reward(S,e)). Floating point is used for the weight search. Exact Fraction evaluation of selected paths gives rigorous constructive lower bounds (not exact certification of the floating-point DP optimum).

## 3. Improved universal finite-size bound
For k>=3, take any edge order of the unweighted K_k and blow up each vertex to equal independent classes of size n/k. First insert all cross blocks in that order, then append internal edges. Let B0 count template edges which are nontriangular at their insertion, and let Q(order)=sum T(G_i). At each such birth, the block contributes (T(G_i)-1/2)/k^4. At every triangle-creating insertion, let a>=b be the number of old live edges killed at the two endpoints. Its block contributes [T(G_i)+a/2+b^2/(6a)]/k^4, with the bonus taken as zero if a=0. The bonus satisfies
    a/2+b^2/(6a) -(a+b)/3 = (a-b)^2/(6a) >= 0.
Every born live edge eventually dies because K_k has no live edge, so sum(a+b)=B0. Consequently the asymptotic score is at least
    [Q(order)-B0/2+B0/3]/k^4 = [Q(order)-B0/6]/k^4.
The B0 born edges form a triangle-free graph: the last of any triangle would not be a birth. Mantel gives B0<=floor(k^2/4). Maximizing the template order proves
    C_* >= [Q_k-floor(k^2/4)/6]/k^4,
    Q_k <= C_* k^4 + floor(k^2/4)/6.
This improves the previous Phase VIII error term floor(k^2/4)/2 by a factor of three. It does not imply a factor-three improvement in the existing analytic interval for C_*.

For k=9 the previously computed Q_9=254 gives lower bound 752/19683=0.0382055580958..., below the stronger Phase V construction. More generally the supremum of all weighted block model scores (over all k and all weights, with the prescribed internal rule) equals C_*: every score is achievable asymptotically and hence at most C_*, while the uniform-weight lower bound tends to C_* using the already-established Q_k/k^4 limit. This is an exact variational characterization, not a finite-dimensional solution.

## 4. Numerical search
search.cpp implements the DP with k(k+1)/2 possible operations. Each macro state is an operation subset; triangle-free cross block masks and transition kill masks are precomputed. The outer weight search is seeded random sampling and deterministic coordinate transfers, not global continuous optimization. For the avoid mode all states corresponding to a spanning complete bipartite template (no internal clique operations) are forbidden. In avoid mode weights below .01 are excluded, to reduce degenerating types. Rounded rational verification preserves positive weights and the chosen order. No claim of covering all graph filtrations avoiding a spanning complete bipartite graph. All six selected paths score below the previously certified 0.0437272 lower bound, even after exact rational verification. In unrestricted mode every best selected path visits a spanning complete bipartite template. This is suggestive evidence only.

## Reproduction
Compile: `g++ -O3 -std=c++17 search.cpp -o search`.
For k=3,4,5: `./search $k 150 > k${k}.txt` and `./search $k 150 avoid > avoid${k}.txt`.
Run `python verify.py` for exact rational verification of six rounded weight/order candidates, structural checks, and the finite-bound arithmetic. The DP scores are floating point; only the chosen paths are rational-certified. The input and output path files, results.csv and verification.txt are included. No k>=6 search, Lean verification, peer review, novelty certification, or GitHub update. The analytic upper bound remains unchanged; it relies on earlier phases and the published extremal theorem. The finite-size improvement is for Q_k, not finite M_k(F).
