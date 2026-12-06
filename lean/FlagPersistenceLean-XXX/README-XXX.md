# Lean-XXX — Joint support-cover omission budgets and extended density exclusions

Scope: prefix-only Q*, not original Betti persistence. Uses the archived B0=0.0437272 and XX/XXIV/XXVIII/XXIX. B0 is not independently audited here.

## 1. Two independent omission constraints with shared support

Let H be triangle-free, n vertices, h>0 edges, C=MaxCut(H), D=2h/n=delta*n. Assume normalized degree standard deviation <=sigma. The total positive deviation of H degrees above D is at most E=sigma*n^2/2. Let J contain H and preserve S0 of k original edges. For any protected subset S of k'<=k edges with support U of size s, let
 q0=max(0,(max(k,2k-C)-E)/D), q=max(0,(max(k',2k'-C)-E)/D).
For any vertex w, U minus N_J(w) is a vertex cover of S: N_J(w) is independent in S. Its S-degree sum is at least max(k',2k'-C), because the complementary independent set has degree sum at most min(k',C). Its H-degree sum is at most D times its size plus E. Hence it has size >=q. The analogous argument for S0 gives X_w=n-1-d_J(w)>=q0-1 for every w.

Write M_U and M_cross for missing edges inside U and between U and its complement. Counting nonneighbors in U, including the vertex itself when in U, gives 2M_U+M_cross+s>=n*q. For w outside U all these nonneighbors are genuine cross omissions, so M_cross>=(n-s)*q. Adding and ignoring missing edges wholly outside U proves
 2M >= (2n-s)*q-s.
This bound is separate from the degree-weighted inequality; they may overlap and cannot simply be added.

## 2. Trimmed active vertices and a stronger weighted inequality

Fix eta>=0 and trim protection constraints as in XXVIII. For eta>0 take S with k'=floor(h*max(0,k/h-t0)), where t0>=2(sigma/eta)^2. All S endpoints have H degree at least (delta-eta)n. For eta=sigma=0 take S=S0. Let Rk=(n-2)k'+n max(0,k'-C).
Choose any normalized A with 0<=A<=1 and A<=max(delta-eta,q0/n). For every active u, its protected neighbor has J-degree >=(delta-eta)n, so disjoint neighborhoods imply X_u>=(delta-eta)n-1; also X_u>=q0-1. Thus X_u>=An-1, and X_u<=n-1. Using XXIV and sum_U(d_S(u)-D)_+<=E,
 D sum_U X_u >= Rk+(An-1)(Ds-2k')-n(1-A)E.
For any P between 0 and q0/n, outside U we have X_w>=Pn-1. Hence
 2M >= Rk/D+(An-1)(s-2k'/D)-n(1-A)E/D+(n-s)(Pn-1).
This also holds when S is empty, since the weighted term then vanishes.

## 3. Normalized joint envelope

Assume C<=c*h. Set x=k/h, t=max(0,x-t0), epsilon=sigma/(2delta), z=s/n,
 p0=max(0,max(x/2,x-c/2)-epsilon),
 p=max(0,max(t/2,t-c/2)-epsilon),
 A=max(delta-eta,p0).
For delta in a fixed positive compact interval and eta<delta, the preceding inequalities imply, up to uniform o(1) rounding,
 M/n^2 >= F(z)=1/2*[r-A*t-(1-A)*epsilon+p0+(A-p0)*z],
 M/n^2 >= G(z)=p*(2-z)/2,
 M/n^2 >= p0/2,
 where r=(t+max(t-c,0))/2.
Use the support lower bound Z of XXIX. F is increasing (nonnegative slope), G decreasing. Thus a uniform lower bound on M/n^2 is the maximum of zero, F(Z), p/2, p0/2 and, if p+A-p0>0,
 [p*F(z)+(A-p0)*G(z)]/(p+A-p0).
This convex combination is independent of z. No addition of overlapping missing-edge counts is used. It is also possible to minimize max(F,G) exactly over [Z,1]. The bounds are not claimed to be sharp for all surviving sets. The individual horizon sum of XX gives the normalized Q* upper bound delta/4-delta^2/8 minus delta/2 times the integral of this omission lower envelope. All finite corrections vanish uniformly as n grows, using delta bounded away from zero.

## 4. Exact cell certificate

R=100000, degree cells width 10/R and horizon cells width 25/R. For delta cell [a/R,b/R], x cell [j/R,(j+25)/R], compute scaled t lower and T upper with upward-rounded shift. Set eps=ceil(sig*R/(2*a)), with sig=sigma*R. Use XXIX's lower support bound l/R. Compute scaled p and porig by rounding the respective max(t/2,t-c/2), max(x/2,x-c/2) down and subtracting eps, clamping to zero. Choose A=max(a-e,porig) in scaled units (e=eta*R). This A/R is a valid active lower bound throughout the cell, as is porig/R for P, so the finite inequality of section 2 can be used directly with these constants rather than assuming A is the analytic envelope's value. A>=porig. In denominator 4R^2, F(z) is bounded below by Bnum+2*(A-porig)*R*z, where Bnum=(t+max(t-c,0))*R-2*A*T-2*(R-A)*eps+2*porig*R. G(z) is bounded below by 4*p*R-2*p*R*z in the same denominator. Their convex combination cancels z; round its numerator down. Take the maximum of the five lower bounds. Integrate the cell lower bound and multiply by a/(2R), subtract from the increasing baseline at b/R. This uses only integers and Fraction. The proof applies to any C<=c*h, not only equality.

## 5. Executed results

The following eight parameter runs completed using the accompanying certificate; each upper is a rational interval enclosure, not the exact maximum. Parameters (sig,e,c,delta_lo,delta_hi) in units 1/R:
(0,0,87000,35000,40000): 69910426005528869/1600000000000000000 = .04369401625345554, excluded.
(0,0,87100,35000,40000): 69921513852226031/1600000000000000000 = .04370094615764127, excluded.
(0,0,88000,35000,40000): 14003410151474239/320000000000000000 = .043760656723356994, not certified.
(0,0,86000,10000,40000): 34897126249298131/800000000000000000 = .043621407811622666, excluded.
(10,400,85000,35000,40000): 13966386700083631/320000000000000000 = .043644958437761346, excluded.
(30,800,83000,35000,40000): 8719495859976301/200000000000000000 = .0435974792998815, excluded.
(50,1000,81000,35000,40000): 69645916285582847/1600000000000000000 = .04352869767848928, excluded.
(50,1000,80000,35000,40000): 69471573871621463/1600000000000000000 = .04341973366976341, excluded.
All worst enclosures occur at [39990/R,40000/R]. Total completed cell evaluations: 26,000,000. A ninth attempted run (100,1500,78000,35000,40000) did not finish before the execution timeout; no result is claimed for it. The script defaults to the eight completed cases. Failure to certify is not a counterexample. These results broaden XXIX's sufficient parameter boxes, but not all graphs are covered.

## 6. Remaining work

No unconditional global constant or general near-bipartite theorem follows. In particular large variance, larger cut ratios, and the remaining density intervals need further work, and the original homological transfer remains separate. No Lean kernel certification or external novelty claim. Main only; collaborator branches unchanged.
