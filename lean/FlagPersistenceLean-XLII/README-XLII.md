# Lean-XLII — Structural weak-codegree budgets

Scope: arbitrary finite triangle-free graphs. This gives necessary restrictions on XLI's free profile parameters. It does not prove an improvement of the universal Q* upper constant or eliminate a new persistence parameter box by itself.

## 1. Exact identities
Write H for a triangle-free graph on n vertices, m=|E(H)|, d_u=deg_H(u), c_uv=|N_H(u) intersect N_H(v)|, and Sigma=nm-sum_u d_u^2. Sigma counts induced triples with exactly one edge: each edge uv has n-d_u-d_v vertices adjacent to neither endpoint. For each nonedge uv write delta_uv=d_u+d_v-2c_uv=|N_H(u) symmetric difference N_H(v)|. Each induced one-edge triple contributes to delta on its two nonedges exactly once each, while zero- and two-edge triples do not contribute. Thus sum_nonedge delta_uv=2Sigma.

For any u, the exact local identity is
 L_u=sum_{v notin N_H(u),v!=u} delta_uv
     =(n-d_u)d_u+2m-3 sum_{z in N_H(u)} d_z.
Indeed the sum of degrees of nonneighbors other than u is 2m-d_u-sum_N d_z, and the sum of their codegrees with u is sum_N(d_z-1), since the graph is triangle-free. In particular sum_u L_u=4Sigma.

## 2. Ranked finite weak-pair bounds
Fix integer threshold t>=1. Let F be the graph of H-nonedges whose codegree is <t and W=|F|. Every such pair satisfies d_u+d_v<=n+t-3, because the union of the two neighborhoods lies in the other n-2 vertices. Assign weight a_uv=max(0,d_u+d_v-2(t-1)) to every candidate nonedge satisfying this degree-sum restriction. Then a_uv<=delta_uv on F. Therefore W is at most the largest number of smallest candidate weights with sum <=2Sigma. Likewise at each vertex u, the weak degree is at most the largest number of smallest incident candidate weights with sum <=L_u. Half the sum of these per-vertex caps, rounded down, is another upper bound on W. Take the minimum. Both are computable from the original adjacency and degrees; neither needs enumerating possible suffixes. They are not necessarily exact.

## 3. Uniform covariance inequality
Normalize h=m/n^2, w=W/n^2, gamma=(t-1)/n. Regard D=d_u/n and B=d_F(u)/n as random variables under a uniform vertex. Their means are 2h and 2w. Put v=Var(D), c=-Cov(D,B), L=h-4h^2, and M=2w(1-1/n-2h-2w)>=0 (the last inequality follows from W<=binom(n,2)-m).

Since all weak pairs have codegree <=t-1,
 sum_{uv in F}(d_u+d_v-2(t-1)) <= 2Sigma.
Dividing by n^3 gives
 2(2h-gamma)w <= 2L-2v+c.
Also D+B<=1-1/n pointwise. Multiply by B>=0 and average to obtain
 Var(B)<=M+c.
Cauchy-Schwarz gives c^2<=v(M+c). If c<=0, then c-2v<=0. If M=0 and c>0, then v>=c and again c-2v<=0. Otherwise c>0,M>0; rearrange and put z=c/M:
 c-2v <= c-2c^2/(M+c)=M*z(1-z)/(1+z)
 <= M*(3-2sqrt(2)).
For the last inequality, differentiate the rational function or complete the square: with k=3-2sqrt(2), k(1+z)-z(1-z)=(z-(sqrt(2)-1))^2. Therefore
 (2h-gamma)w <= h-4h^2+(3-2sqrt(2))*w*(1-1/n-2h-2w).
For a real weak threshold gamma0*n, choose t=ceil(gamma0*n), so gamma<=gamma0. Dropping -1/n yields the uniform continuum bound with gamma0. No asymptotic argument is required for this weakening.

For comparison, ignoring D+B<=1-1/n and using only 0<=B<=1 gives Var(B)<=2w(1-2w), so c-2v<=2w(1-2w)/8 by completing the square in sqrt(v). This implies the basic bound
 (2h-gamma)w <= h-4h^2+(1/8)*w*(1-2w).
These are two independent valid bounds; take their minimum. The new coefficient is not smaller than 1/8, but the factor 1-1/n-2h-2w can be much smaller, especially for dense prefixes. Keep the exact variance-dependent inequality if v is available. No claim of universal strict dominance.

## 4. Rational root certificates
Use k=43/250>3-2sqrt(2). As M>=0, the weakened rational inequality is valid. Ignoring the finite diagonal correction, w must satisfy
 2k*w^2+(2h-gamma-k*(1-2h))*w-(h-4h^2)<=0,
 and w<=1/2-h. For 0<=h<=1/4 the polynomial has nonpositive constant and positive quadratic coefficient, so the feasible nonnegative interval ends at its largest nonnegative root. The integer bisection in certify.py encloses it from above at scale 10^9. Basic bound is computed identically with k=1/8 and factor 1 instead of 1-2h. Exact rational output:
 h gamma basic_upper new_upper
 .220 .200 .168120585 .138088094
 .230 .300 .210178515 .153451747
 .240 .300 .114722051 .081052329
 .245 .400 .226524759 .116081057
 .249 .400 .137066239 .039470687
 These are density parameter pointwise caps, not persistence-score bounds or proof that the listed densities are attained with the given weak counts. For use in XLI a whole density interval must be enclosed, not just sampled at endpoints.

## 5. Actual exhaustive finite verification
Compiled and ran verify.cpp with g++ -O3 -std=c++17. Enumerated every nonempty labeled triangle-free graph on 3..7 vertices, all integer thresholds 1..n-1. Verified both exact identities, global and local ranked bounds, the basic rational covariance bound and strengthened rational finite inequality. For each case enumerated all possible integer W up to the missing-pair count and compared the largest permitted W for the two covariance bounds. Cumulative counts:
 n graphs threshold_cases strict_covariance_improvements exact_global_rank_bounds strict_local_rank_improvements max_covariance_gain
 3 6 12 0 12 0 0
 4 46 132 0 132 0 0
 5 433 1680 332 1425 240 1
 6 6221 30620 6215 22853 6660 2
 7 139721 831620 151769 593032 193987 3
 All assertions passed. These are labeled graph/threshold cases, not distinct isomorphism classes. Counts do not demonstrate asymptotic sharpness.

## 6. Status
The inequalities constrain weak-pair profiles without choosing a cut. They are complementary to the maximal-cut and concentrated-defect machinery, but not enough here to prove the target constant. Next integrate interval-uniform weak budgets and actual degree variance with XLI's death lower bound, and combine with local/cut structure. No Lean kernel certification or peer review. No new global asymptotic constant or score exclusion is claimed. Main only; collaborator branches unchanged.
