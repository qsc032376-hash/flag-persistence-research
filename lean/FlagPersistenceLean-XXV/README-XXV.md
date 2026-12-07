# Lean-XXV — Ranked missing-edge weights and degree-sensitive horizon bounds

Scope: prefix-only objective. This is a strengthening of XXIV, not a proof of the global conjecture.

## 1. Ranked-weight theorem
Let G be the current graph, L its protected live edges, p=|L|>0, m=binom(n,2)-|E(G)| and C=MaxCut(L). For 1<=k<=p, put R_k=(n-2)k+n max(0,k-C).
For every missing edge uv of G assign w_k(uv)=min(k,d_L(u))+min(k,d_L(v)). Sort these m weights in descending order and let W_k(q) be the sum of the q largest weights, with W_k(0)=0. Define q_k=min{q in [0,m]: W_k(q)>=R_k}.
Then H_k(G,L)<=m-q_k.

Proof: consider any future graph J with k surviving protected edges S subset L (choose exactly k if more survive). By XXIV, the weighted omission sum sum_v d_S(v)(n-1-d_J(v)) >= R_k. The left hand side equals sum_{uv missing from J}(d_S(u)+d_S(v)). Since d_S(u)<=min(k,d_L(u)) and missing edges of J are a subset of the missing edges of G, if J has q omissions this sum is at most W_k(q). Therefore q>=q_k. Existence of q_k follows by taking J=G and any k-edge subset S of L. The number of inserted edges is m-q. Taking the maximum over all possible surviving subsets and schedules proves the theorem.

Since each weight is at most 2 Delta_L, q_k>=ceil(R_k/(2 Delta_L)). Thus the ranked-weight bound dominates the integer version of XXIV, for every horizon. It may be combined by maximum omission lower bound with independent-set, matching, star and packing bounds. These are not additive unless disjointness is proved.

## 2. Consequences
Using XX's horizon sum, residual reward <= p m - sum_{k=1}^p q_k. At G=L=H triangle-free prefix, Q*(H)<=h(h+1)/2+hm-sum q_k.
For a supplied C (or any certified upper bound on C), computing the bound takes O(p m log m) elementary operations by independently sorting weights for each k. Exact MaxCut is not claimed polynomial. For k>=Delta_L, all weight arrays are identical, so one sort and prefix sums suffice for that range. Binary search gives each threshold in O(log(m+1)) operations after sorting.

## 3. Strict improvement example
Take n=5 and H=K_{1,4}. At k=4 all six missing edges join leaves, each of weight 2. R_4=12. XXIV forces only ceil(12/8)=2 omissions, whereas the new bound forces all six omissions. The actual full-protection horizon is zero, agreeing with XXI's star formula. This example illustrates why restricting weights to genuinely missing edges matters.

## 4. Finite validation
Exhaustively considered every labeled G on n=4,5 and all nonempty subsets L of edges of G in no triangle. For each state, independently enumerated all missing-edge subsets, directly counted surviving protected edges, and computed exact H_k. Across 7267 protected states (12 nonbipartite), 15686 horizon comparisons passed; ranked weights strictly improved on the integer XXIV bound in 11682 comparisons, with maximum improvement 4 insertion events. No invalid upper bounds found. These counts are labeled state/horizon cases, not distinct isomorphism classes or coverage of general n. The full benchmark script was not committed in this step; the analytic proof is independent of the experiments.

## 5. Limitations and next step
The stronger bound still relaxes simultaneous attainment of horizons and does not establish a uniform comparison with the complete-bipartite optimum B. No new global constant claimed. No Lean kernel verification. Main research branch only; collaborator branches unchanged.
