# Lean-XIII — cut-free degree budgets and live-support matching

Research draft, not peer reviewed or Lean certified. New graph inequalities are finite and unconditional. The numerical exclusion is for prefix-only lifetime scores, including normal Q filtrations. The prior Q/Betti asymptotic identification concerns unrestricted optima; it is not by itself a fixed-prefix or minimum-degree-preserving homological transfer. We do not improve the unrestricted global constant or solve the conjecture.

## 1. Degree increment budget

Let H be triangle-free, G a supergraph, L the subgraph consisting of H edges in no triangle of G, g(v)=d_G(v)-d_H(v), n=|V|. For every uv in L, G-neighborhoods are disjoint, so g(u)+g(v)<=n-d_H(u)-d_H(v). Since all H-edge slacks are nonnegative, summing gives sum_v d_L(v)g(v)<=Sigma=n|H|-sum_v d_H(v)^2. Cauchy-Schwarz gives Sigma/n^3<=h(1-4h), where h=|H|/n². This holds even if a suffix insertion creates no triangle. In a complete ordering after H, count ordered pairs (e,f) with e an original edge, f a suffix edge sharing one endpoint, and e still live just after f. For each e, the number of these f equals g(u)+g(v) at the last step at which e survives (or the end if still live). Thus the same bound Sigma applies to this cumulative wedge count. It is not a bound on the disjoint four-vertex pair count.

## 2. Live-support matching inequalities

All vertex masses now normalized by n, edge masses by n², degrees by n. Suppose H has minimum degree at least d>0, d<=1/2. Triangle-freeness implies max degree<=1-d, since each vertex has a neighbor and adjacent H degrees sum to at most 1. Let S be the endpoints of L, s=|S|/n, w=1-s, k=maximum matching size in L divided by n, ell=|L|/n², t=|G|/n², epsilon=1-2d. For each live matched pair the sum of G degrees is <=1; for each unmatched support vertex its G degree <=1-d, using any live neighbor's H degree. Consequently the integral over S of G degrees is <= (1-d)s-epsilon*k. Similarly each matched pair has increment sum <=epsilon and each unmatched support vertex has increment <=epsilon; hence the integral of increments over S is <=epsilon(s-k). Also the H-degree integral over S is >=2h-(1-d)w, so the increment integral is <=1-d-2h-epsilon*k. These are independent bounds on the same quantity.

Write F=G\H. Every F edge touching S is counted at least once in the increment integral over S; F[W] has at most w²/2-H[W] edge mass. Thus

t <= w²/2 + min(h+epsilon*s,1-d-h)-epsilon*k-H[W].

In particular H[W]>=(w(d-s)_+)/2 by the minimum-degree condition. Also all G edges touching S count once or twice in the G-degree integral, and G[S] contains L, so

t+ell <= w²/2+(1-d)s-epsilon*k.

The unmatched vertices of a maximum matching in L are independent (maximality). Each unmatched support vertex meets at most one endpoint of each matched pair (triangle-freeness). On the 2kn matched vertices Mantel bounds the edge count by k²n². Adding the unmatched-to-matched edges proves ell<=k(s-k), with 0<=k<=s/2. All finite diagonal corrections weaken the displayed upper bounds, so these are exact inequalities with the indicated normalizations.

## 3. Integer certificate, no optimization solver

Mantel gives h<=1/4. Therefore min(h+epsilon*s,1-d-h)<=b(s)=min(1/4+epsilon*s,(1-d+epsilon*s)/2). For a fixed h the exact min is used instead. On a support interval [a,b] the terms w²/2 and increasing linear terms are bounded at a and b respectively. The optional H[W] lower bound w(d-s)_+/2 is decreasing, so use b for its lower estimate. With s upper endpoint B and t lower endpoint t0, obtain constraints epsilon*k<=A, ell+epsilon*k<=V, ell<=k(B-k), k<=B/2, for computable rational A,V. Negative A or nonpositive V excludes positive ell. Otherwise k(B-k) is increasing and V-epsilon*k is decreasing on the range; their intersection occurs at (B+epsilon-sqrt((B+epsilon)^2-4V))/2 if V<B²/4+epsilon*B/2. The maximum of their minimum is at that intersection or at the allowed upper k endpoint. Round the root upwards by taking the floor of the scaled integer square root; round A/epsilon upwards. Evaluate the increasing parabola at the smaller of these upper k bounds and B/2, and cap by V. This is a rigorous upper bound, not a claim that a graph realizes the state. For ell=0 the upper is trivial. The integer scale R is chosen so support endpoints and epsilon are integral in units of 1/R, densities integral in 1/R², and all relevant halves are exact (or a lower-bound term is rounded down).

Use the static envelope E from dependency phase-6.md, which applies directly to nontriangular edges (and hence to the prefix-only live set); for t>=1/4 parametrize it by t(u), E(u) with u>=1. Binary search a rational lower u bracket with denominator 10^6, evaluate E there and round up. The envelope is decreasing. On each time interval from 1/4 to 1/2 take t at its left endpoint, maximizing the support-cell upper bounds and taking the minimum with E there. For t<=1/4 use the bound t (area 1/32); when h is fixed use min(t,h) (area h/4-h²/2). The integral bounds asymptotic lifetime sums by Riemann integration; a fixed certificate mesh also gives an O(1/n²) discretization error for the finite sum, before any o(1) in the imported static theorem. No reliance on floating-point optimizer output.

`degree_certificate.py .482 10000 6000` gives U=15109251388793/345600000000000 = .04371889869442419, strictly below the prior strict bipartite lower bound B0=.0437272. Thus all prefix-only filtrations with minimum H degree >=.482n are asymptotically excluded. The .483 and .484 tests provide larger margins. A fixed regular degree .475n entails h=.2375; using that exact h yields .043703596979763455. This is a fixed density result, not an exclusion of every prefix of min degree .475n. The benchmark comparison relies on the earlier bipartite lower and the published static envelope. The proof does not require a bipartition or contiguous suffix blocks.

## 4. Robust lower-tail theorem

For threshold d let R be vertices with H-degree <d, r=|R|/n, lambda the H-degree integral over R. If r<=1-d, every vertex either has a neighbor outside R (hence H-degree<=1-d by triangle-freeness), or has all neighbors in R (degree<=r<=1-d). Thus the global H max degree bound holds even with low-degree exceptions. Replace L by L'=L[V\R]. Every support vertex now has H-degree>=d, so all matched-pair, unmatched-vertex and increment bounds of section 2 hold, with ell' in place of ell, except the optional H[W] minimum-degree bound, which must be omitted. The lost live mass is <=lambda<=d*r. At t>=1/4 the full L is therefore bounded by min(E(t),U_d(t)+lambda)<=min(E(t),U_d(t))+lambda. Before 1/4 use t as before. The integrated bound is U_d+lambda/4. The robust certificate explicitly omits the H[W] correction.

For d=.49, U=.043436003308485245; r<=.0023 gives U+.49*.0023/4=.04371775330848524<B0. For d=.484, r<=.0005 gives .04372259521672454<B0. More generally every asymptotic candidate at or above B0 with r<=1-d must have lambda>=4(B0-U_d). This is a necessary degree-distribution condition, not a uniform positive gap over all prefixes.

## 5. Arbitrary-density live-core estimate

Even without minimum H degree, greedily remove vertices of the current L graph having live degree <rho*n. Let S be the remaining core (possibly empty), s its mass. Each deletion loses at most rho*n edges, so ell<=ell'+rho(1-s)<=s²/4+rho(1-s). With sigma=Sigma/n³, section 1 gives the increment integral over S <=sigma/rho, since every retained vertex has live degree>=rho. Counting edges inside the complement and touching S yields

t<=h+(1-s)²/2+sigma/rho,
t+ell<= (1-s)²/2+ integral_S d_H +sigma/rho+rho(1-s).

In normalized units integral_S d_H<=2hs+sqrt((h-4h²)s(1-s)), by centered Cauchy-Schwarz and the triangle-free sum-square inequality integral d_H²<=h. These inequalities apply to every density and state. They do not, with the present coarse budget, imply a new unrestricted numerical upper constant.

## 6. Verification and reproducibility

Run `python verify_degree.py` for independent checks of all pairs H subset G on five labeled vertices with H triangle-free, plus 1000 random larger graphs and complete suffix schedules. The optimizer's crossing bound is independently compared against integer enumeration. All checks passed (see verification-XIII.txt). The proofs, not the finite tests, justify arbitrary n. Run the exact certificate commands above or `python degree_certificate.py .49 4000 3000 - robust`. Files include rational interval certificate CSVs (integer scaled upper values). Six new Lean algebraic drafts in DegreeSupport.lean; no graph-level formalization or certificate verification in Lean. Actual `bash check.sh` returns 127, lake missing. No kernel certification of these or the earlier 68 drafts; no external review or GitHub changes. The latest unrestricted global upper from XII is unchanged, conditional on prior global reductions. Next target: combine the degree-distribution obstruction with missing-cross-edge budget to exclude imbalanced or heterogeneous prefixes, rather than extrapolating a min-degree result to all graphs.
