# Lean-XXIX — Spectral-free max-cut support and variance-robust exclusions

Scope: prefix-only Q*, not the original Betti total persistence conjecture. Uses XX's horizon sum, XXIV's weighted identity and XXVIII's finite variance bound; B0=0.0437272 is the archived bipartite lower benchmark, not independently audited here. All new structural inequalities below are analytic proofs, not inferred from numerical experiments.

## 1. Max-cut excess of an induced support

Let H be a triangle-free graph with n vertices, h>0 edges, C=MaxCut(H). For U subset V of size s>0 put e=e_H(U). For a uniform vertex v of H[U], its neighborhood is independent, so the cut of that neighborhood has size sum_{u in N(v)} d_{H[U]}(u). Averaging gives a cut of size at least sum_u d_{H[U]}(u)^2/s >= 4e^2/s^2 by Cauchy-Schwarz. Also a random cut has expected size e/2. Choose the better cut and extend it to the outside vertices using independent fair signs. All h-e edges not internal to U then have probability 1/2 of crossing. Consequently
 C >= h/2+max(0,4e^2/s^2-e/2).
For q>=0 the function max(0,4q^2/s^2-q/2) is nondecreasing: zero up to s^2/8, increasing thereafter. Thus if a protected set S of k>0 original edges has support U,
 C >= h/2+max(0,4k^2/s^2-k/2).
In particular, since C>=h/2,
 s^2 >= 4k^2/(C-h/2+k/2).
This bound is independent of any adjacency eigenvalue. Mantel also gives s^2>=4k.

Normalize delta=2h/n^2, t=k/h, z=s/n, and assume C<=c*h with c>1/2. Then
 z >= max(sqrt(2delta*t), sqrt(2delta)*t/sqrt(c-1/2+t/2)).
With normalized degree standard deviation <=sigma, sum of positive deviations is <=sigma*n^2/2 by centering and Cauchy-Schwarz. Since 2k<=sum_{v in U}d_H(v)<=delta*n*s+sigma*n^2/2, also z>=t-sigma/(2delta).
All three bounds may be combined by maximum. Infeasible support parameters need not be optimized; clipping a lower support bound to 1 gives a valid weakening.

## 2. Per-neighborhood max-cut omission inequality

Let J contain H and preserve a k-edge subset S of H. Write X_v=n-1-d_J(v), M=binom(n,2)-|E(J)|. For every vertex w, N_J(w) is independent in S. Its S-degree sum is the size of an S-cut and is at most C, because S is a subgraph of H. Its complement has S-degree sum at least 2k-C. Every set of r vertices has H-degree sum at most delta*n*r+sigma*n^2/2. Apply this to the complement, which has X_w+1 vertices:
 delta*n*(X_w+1)+sigma*n^2/2 >= 2k-C.
Sum over w to obtain
 2M >= max(0,(2k-C-sigma*n^2/2)/delta-n).
In normalized form, with x=k/h and C<=c*h,
 M/n^2 >= max(0,(x-c/2-sigma/(2delta))/2-1/(2n)).
This uses the ORIGINAL protected set, not a trimmed subset. It complements rather than adds to XXVIII's omission estimate (the two may count the same missing edges).

## 3. Variance robust spectral-free envelope

Retain XXVIII's variance assumptions and trimming rule: for eta>0, remove from the protected set the edges incident to vertices with H-degree below (delta-eta)n, and choose a remaining subset of k'=floor(h*max(0,x-t0)) edges, where t0>=2(sigma/eta)^2. For eta=sigma=0 choose k'=k,t0=0. This never deletes actual edges from H or J. Write t=max(0,x-t0); rounding affects normalized bounds by o(1) uniformly as n grows with delta in [.39,.40]. For the support z of the trimmed set use section 1's lower bound
 Z(delta,t)=min(1,max(sqrt(2delta*t),sqrt(2delta)*t/sqrt(c-1/2+t/2),t-sigma/(2delta))).
When k'=0 use only the trivial bound M>=0 in this part.

The finite XXVIII inequality gives, after normalization, discarding a nonnegative term and relaxing the support range to [Z,1],
 f1(delta,x)=max(0,1/2*((1-delta+eta)*t+max(t-c,0)/2
 -(2-delta+eta)*sigma/(2delta)+(delta-eta-t/2)*v)),
where v=Z if delta-eta-t/2>=0 and 1 otherwise. This expression is zero at t=0 for the certified parameters. It is valid up to a uniform o(1) finite-size error. Section 2 gives
 f2(delta,x)=max(0,(x-c/2-sigma/(2delta))/2).
Set f=max(f1,f2). Then all horizons in XX are bounded by binom(n,2)-h-n^2*(f(delta,k/h)-o(1)). The integrand is continuous (including at the coefficient sign switch), and the Riemann sums converge uniformly on the compact degree interval. Therefore
 limsup Q*/n^4 <= sup_{delta in [.39,.40]} [delta/4-delta^2/8-delta/2*integral_0^1 f(delta,x) dx].
There is NO spectral hypothesis. Neither the horizon relaxation nor these omission bounds are asserted to be exact.

## 4. Exact rational interval certificate

R=100000, degree cell [a/R,b/R] with width 10/R, x cell [j/R,(j+25)/R]. Parameters sig,e,c0 represent sigma,eta,c in units 1/R. Round t0 UP to shift/R, shift=ceil(2*sig^2*R/e^2), or zero when both e and sig are zero. Let t,T be the scaled lower/upper endpoints for max(0,x-shift/R).

A valid scaled lower support bound is
 l=min(R,max(isqrt(2*a*t),isqrt(floor(4*a*t^2/(2*c0-R+t))),t-ceil(sig*R/(2*a)))).
Both square-root bounds are monotone in delta and t, since c0>R/2. All divisions/square roots are rounded down for lower bounds. Set coeff=2*(a-e)-T and v=l if coeff>=0, R otherwise. A lower bound for f1, multiplied by the common denominator 4*R^2*a, is
 num=2*a*(R-b+e)*t+a*R*max(t-c0,0)-(2*R-a+e)*sig*R+a*coeff*v.
For f2 the corresponding lower numerator is num2=R*(a*(2*j-c0)-sig*R). Take max(0,num,num2) per cell. Summation and multiplication by a/(2R) lower bounds the integral penalty because f is nonnegative; evaluate the increasing baseline at b/R. This yields exact rational upper enclosures with no floating point assumptions.

Actual execution of certify.py (7 cases, 100 degree cells x 4000 x cells each = 2,800,000 cell evaluations):
(sig,e,c0) -> exact upper, approximate upper, excluded
(0,0,85000) -> 2792959591062629/64000000000000000, .043639993610353575, yes
(0,0,86000) -> 27976635040179221/640000000000000000, .04371349225028003, yes
(0,0,87000) -> 28020195404580917/640000000000000000, .04378155531965768, no
(10,400,84000) -> 27971157144139177/640000000000000000, .04370493303771746, yes
(50,1000,80000) -> 5595852061957641/128000000000000000, .04371759423404407, yes
(30,800,82000) -> 34973043135506833/800000000000000000, .04371630391938354, yes
(20,500,83000) -> 2801107815146537/64000000000000000, .04376730961166464, no
Worst upper enclosure for each case occurs at degree cell [39990/R,40000/R]. Failure to certify is not evidence of a counterexample. Parameters are sufficient rectangles in (delta,sigma,cut-ratio) space, not distinct counts of graphs.

## 5. Necessary condition for candidate extremizers

If a sequence has liminf Q*/n^4>=B0 and all degrees delta in [.39,.40], it cannot have an infinite subsequence satisfying any of the five certified parameter boxes. In particular, regular sequences in this degree interval must eventually have C/h>.86. For general sequences, the certified implications include C/h<=.84 => sigma>.0001 and C/h<=.82 => sigma>.0003, in the same eventual/subsequence sense. This excludes graph families without assuming spectral bounds. It does not prove all remaining graphs are near-bipartite, and the degree interval excludes other possible density regimes. Some excluded graph families were already covered by older structural results.

No new unconditional global constant, no Lean kernel verification, no external novelty claim. Main only; collaborator branches unchanged.
