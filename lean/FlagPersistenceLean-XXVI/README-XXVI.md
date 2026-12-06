# Lean-XXVI — Spectral support and fourth-order exclusion for dense regular prefixes

Scope: prefix-only Q*. The comparison uses the archived explicit bipartite lower benchmark B0=0.0437272 (Phase LXXXIII, among others); this step does not independently reproduce that lower construction or homological transfer.

## 1. Finite support-sensitive inequality

Let H be a d-regular triangle-free graph on n vertices, d>0, h=nd/2, C=MaxCut(H). Let J contain H, preserving a nonempty subset S of k original edges. Put U={v:d_S(v)>0}, s=|U|, x_v=n-1-d_J(v), M=binom(n,2)-|J|, R_k=(n-2)k+n max(0,k-C).

XXIV gives sum_{u in U} d_S(u)x_u >= R_k. For each u in U choose a live neighbor v. Their J-neighborhoods are disjoint, so d_J(u)<=n-d_J(v)<=n-d and x_u>=d-1. Hence
 d sum_{u in U} x_u
 = sum_{u in U} d_S(u)x_u + sum_{u in U}(d-d_S(u))x_u
 >= R_k+(d-1)(ds-2k).
For w outside U, N_J(w) intersect U is independent in S. Its complement in U is a vertex cover, of size at least k/d because each cover vertex meets at most d protected edges. Since w is outside U, these omissions count genuine missing edges, so x_w>=k/d. Adding yields
 2M >= R_k/d + (d-1)(s-2k/d)+(n-s)k/d.
No regularity of S or J is assumed. For a given k the bound holds for any surviving set and insertion order.

## 2. Spectral support constraint

Let lambda be an upper bound for the adjacency quadratic form of H on vectors orthogonal to the all-ones vector, in Rayleigh quotient units. Apply to 1_U-(s/n)1:
 2k <= 2e_H(U) <= d s^2/n + lambda s(1-s/n).
This is the standard decomposition into the constant and orthogonal directions, valid also for disconnected regular graphs if lambda bounds the full orthogonal subspace. No absolute-value eigenvalue assumption is required.

## 3. Uniform asymptotic exclusion theorem

Consider sequences of regular triangle-free H with normalized degree delta=d/n in [0.39,0.40], C<=0.8h, and lambda<=n/8. The conclusion also holds with o(1) perturbations of these normalized hypotheses by continuity/compactness and uniform finite rounding. Write x=k/h in [0,1], z=s/n. The spectral constraint implies
 x <= z^2+(1/(8delta)) z(1-z).
Let z0(delta,x) be the unique root in [0,1] of equality (the right hand side is strictly increasing). Thus z>=z0. The finite inequality in section 1, after normalization and with uniform O(1/n) error, gives
 M/n^2 >= F(delta,x,z) - O(1/n),
 F(delta,x,z) = [(1-delta)x+max(x/2-0.4,0)+(delta-x/2)z]/2.
If delta-x/2>=0, replace z by z0; otherwise replace it by 1. Denote the resulting lower bound f(delta,x). This minimization is valid even if the true support cannot reach the chosen endpoint.

For each k, the horizon H_k(H,H) is at most binom(n,2)-h minus the lower bound on remaining omissions. Sum over k as in XX, normalize by n^4, and take the Riemann-sum limit (continuous f on compact domain, including where the coefficient switches sign). This proves
 limsup Q*(H)/n^4 <= sup_{0.39<=delta<=0.40} [delta/4-delta^2/8 - (delta/2) integral_0^1 f(delta,x) dx].
The exact rational certificate in certify.py bounds this supremum above by
 349258267981803/8000000000000000 = 0.043657283497725375 < 0.0437272.
Thus no sequence satisfying these hypotheses reaches the archived bipartite benchmark. This includes the balanced complete C5 blow-up (whose normalized second eigenvalue is (sqrt(5)-1)/10<1/8 and max cut is 4/5 of its edges). This is a new spectral sufficient criterion; balanced C5 was already excluded by prior activation-box methods. No claim that all nonbipartite graphs satisfy the criterion or that all newly covered parameter values are realized by graphs.

## 4. Exact arithmetic certificate

Use R=10000, delta cells [a/R,b/R] of width 2/R on [3900/R,4000/R], x cells [j/R,(j+5)/R]. For each cell, lower bound z0 by l/R, where l is the largest integer in [0,R] satisfying
 R*(a*l^2+1250*l*(R-l)) <= a*j*R^2.
Indeed lambda/d <=1250/a and x>=j/R; monotonicity yields z>=l/R. The normalized coefficient delta-x/2 is at least (2a-j-5)/(2R). If that lower coefficient is nonnegative use l; otherwise use R. Calling this choice v, a lower bound on F is
 [2(R-b)j+max(j-8000,0)R+(2a-j-5)v]/(4R^2).
This is valid throughout the entire cell, including sign switches. Sum cell lower bounds times cell widths. The integrand f is nonnegative (directly from its expression, using x/2<=1/2 and delta<=.4); hence multiplying by a/(2R) safely lower bounds the integral penalty. Bound the prefix baseline by b/(4R)-b^2/(8R^2), monotone on this interval. All comparisons use integer or Fraction arithmetic. There are 50 degree cells, 2000 x cells per degree cell, 100000 exact cell evaluations. Worst certified upper is attained as a cell bound on [0.3998,0.4]. It is an interval enclosure, not the true maximum.

## 5. Limitations
Regularity, spectral upper bound and cut condition are substantive hypotheses; no general structural theorem implying them. No new unconditional global constant. The benchmark is imported, not independently audited here. No Lean kernel verification. Main only; collaborator branches unchanged.
