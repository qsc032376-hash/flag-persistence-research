# Lean-XXXII — Two-sided omissions from a large high-degree independent set

Scope: prefix-only Q*, all triangle-free prefixes, arbitrary suffixes. This proves conditional macroscopic exclusions with no small-variance or spectral assumption. Comparison uses the archived bipartite lower benchmark B0=0.0437272, not independently audited in this step. Junqi's transfer theorem concerns the unrestricted optima; we do not claim these exclusions directly apply to arbitrary fixed-prefix Betti orders.

## 1. Finite structural and two-sided omission theorem

Partition V=A union B, with A independent in H, P=|A|>0, T=|B|>0. Write D=P*T-e_H(A,B), I=e_H(B), and a=min_{u in A} d_H(u). For each u in A its nonneighbors in B form a vertex cover of H[B], by triangle-freeness of H. A cover of H[B] has at least I/T vertices. Sum over A to obtain P*I<=T*D. Also D<=P*(T-a).

Let J contain H, and S be any nonempty protected subset of cross edges of H, of size l, with B-side support of size s>0. Let M_A,M_B be the numbers of missing edges of J within A and B respectively. Define r=ceil(l/s), V0=(P-1)*l-P*D.
Then
 M_A>=max(0,ceil(V0/(2s)),ceil(V0/s)-binom(r,2)),
 M_B>=max(0,ceil((a-1)*s/2),(a-1)*s-binom(s,2)).
The two omissions are in disjoint blocks, so the bounds ADD, unlike bounds on the same missing-edge set.

Proof for B: each active v in B has a protected neighbor u in A. Its J-neighborhood is disjoint from N_H(u), which lies in B and contains v. Hence v has at least a-1 missing internal neighbors. The sum of missing degrees over the support counts an internal missing edge at most twice, and double-counts at most binom(s,2) edges. This gives both inequalities.

Proof for A: let X_u denote internal missing degree in A and D_v=P-d_H(v,A) for v in B. For uv in S the disjoint-neighborhood condition gives X_u>=P-D_v-1. Thus
 sum_{u in A} d_S(u) X_u >= (P-1)*l-sum_{v in B} d_S(v)D_v >= V0.
Every d_S(u)<=s and the sum of these degrees on A is l. Therefore the weighted sum is at most 2s*M_A, and is also at most s times the sum of the r largest X_u values: allocate the mass l to the largest coordinates under the cap s, then allow r full coordinates. The sum of missing degrees on any r vertices in A is at most M_A+binom(r,2). Combining proves the theorem. No constraint on regularity, MaxCut or induced B structure other than the original triangle-free condition.

## 2. Macroscopic horizon envelope without trimming

Use normalized p=P/n, b=1-p, h=|H|/n^2. Assume p<1/2 and a/n>=b-epsilon>1/2. In particular any set of vertices satisfying this degree threshold is independent (adjacent H vertices have degree sum <=n). Put alpha=b-epsilon. Then
 D/n^2<=p*epsilon, I/n^2<=b*epsilon,
 p*(b-epsilon)<=h<=p*b+(b-p)*epsilon.
The last upper bound uses h=p*b-D/n^2+I/n^2 and P*I<=T*D.

Define g_c(z)=max(c*z/2,c*z-z^2/2) for c,z>=0. This is nonnegative, nondecreasing in c and z: for z<=c the second branch dominates and increases; for z>=c the first dominates and increases.
At a state protecting k original edges (normalized density k/n^2), at least k-I are cross edges. Choose exactly l=max(0,k-I) cross edges or any smaller number. For normalized cross mass L>0 and support mass y=s/n, define x=L/y, beta=p*max(0,1-(D/n^2)/L). The finite theorem gives
 (M_A+M_B)/n^2 >= g_beta(x)+g_alpha(y)-O(1/n).
Here 0<y<=b, 0<x<=p; the effective x need not equal the actual A support. When L<=D/n^2, use g_0=0 and the A bound zero. The finite rounding error is uniform: l/s<=P, ceil(l/s) differs from l/s by <1, and the -1 terms contribute O(n) to omission counts. This is a linear defect budget on the weighted A-degree sum, rather than discarding high-deficit neighbors using a threshold.

For a lower target l_density=max(0,k/n^2-b*epsilon) use floor(n^2*l_density) protected cross edges; the denominator beta may use D/n^2<=p*epsilon. For positive L define
 f(p,epsilon,L)= min_{L/p<=y<=b} [g_{p max(0,1-p*epsilon/L)}(L/y)+g_{b-epsilon}(y)].
At L=0 use zero. All choices are feasible relaxations; if the lower target is zero the trivial bound suffices. For fixed p,epsilon, summing horizons as in XX gives
 limsup Q*/n^4 <= h/2-h^2/2 - integral_0^h f(p,epsilon,max(0,k-b*epsilon)) dk
 along sequences with limiting p,h in the stated domain. More directly the uniform interval certificate below avoids any need for numerical integration or continuity at L=0. Prefix contributes h^2/2, residual baseline h*(1/2-h). Internal omissions add; cross omissions are ignored, so the envelope is a valid weakening. Independently valid previous omission bounds may be combined by pointwise maximum.

## 3. Exact interval certificate

Use scale R=100000, independent-set mass cell [P/R,Q/R] (width 50/R), horizon cells of width 25/R in absolute live-edge density, and B-support cells of width 50/R. Here P,Q are scaled mass endpoints, not the finite vertex counts in section 1. Input e=epsilon*R is integral. For the p cell use a=R-Q-e, b=R-P (lower scaled alpha, upper scaled b). The integer bounds
 Hlo=floor(P*a/R), Hhi=ceil((Q*(R-Q)+(R-2P)*e)/R),
 Dhi=ceil(Q*e/R), Ihi=ceil(b*e/R)
 enclose the scaled density and defect quantities. The upper baseline Hhi*(R-Hhi)/(2R^2) is valid by monotonicity of h/2-h^2/2 on [0,1/2].

Integrate only complete horizon cells [j/R,(j+25)/R] up to Hlo/R, ignoring the nonnegative omission penalty afterwards. Choose L=max(0,j-Ihi)/R (round the edge count down at finite n; it converges to L). If L=0 use zero. Otherwise l=R*L, beta=floor(P*max(0,l-Dhi)/l) is a scaled lower bound on beta. For each support cell [y/R,Y/R], 0<=y<Y<=b, retain only cells with Q*Y>=l*R. The latter is necessary in the limit since L<=p*y_actual. Lower-bound x by floor(l*R/Y)/R, and lower-bound the B support by y/R. By monotonicity of g, the integer numerator
 gnum(beta,floor(l*R/Y))+gnum(a,y), where gnum(c,x)=max(c*x,2*c*x-x^2),
 divided by 2R^2, is a lower bound on the sum in that box. Take the minimum over retained support boxes. Sum over horizon cells times 25/R. Subtract from baseline; common denominator 2R^3. All floors/ceilings are outward. Since there are finitely many grid cells, any asymptotic sequence has convergent subsequences of p,h and, for each positive lower target, support fractions; the limiting support must lie in a retained box, so finite-size rounding does not undermine the bound. Equivalently all strict discarded-cell inequalities persist for sufficiently large n. At grid boundaries retain either closed cell.

## 4. Actual computation

g++ -O3 -std=c++17 certify.cpp -o certify && ./certify

The exact upper enclosures (lo,hi,epsilon in units of 1/R):
25000 32000 500: 217427121539/5000000000000 = 0.0434854243078; excluded.
25000 35000 200: 3469875936169/80000000000000 = 0.0433734492021125; excluded.
25000 38000 50: 3485357252929/80000000000000 = 0.0435669656616125; excluded.
25000 39000 50: 43799447871/1000000000000 = 0.043799447871; not certified.
25000 36000 200: 699952959421/16000000000000 = 0.0437470599638125; not certified.
25000 33000 500: 3521525223143/80000000000000 = 0.0440190652892875; not certified.
25000 30000 1000: 358851701971/8000000000000 = 0.044856462746375; not certified.
All seven ran to completion. See certificate-output.txt for exact cell counts. Integer comparisons against B0 use 128-bit intermediates; display decimals only are floating point. The values are enclosures, not exact optima or counterexamples when certification fails.

Independent finite verification: python3 verify.py. For all nonempty labeled triangle-free H on n=3,4,5, enumerate all supergraphs J, all nonempty proper independent sets A, and nonempty protected cross-edge subsets (all subsets at n<=4; one deterministic nested subset per cardinality at n=5). Checked P*I<=T*D, then each internal omission inequality separately. 433 H graphs, 42,734 (H,J) states, 305,486 protected-cut comparisons; no failures. The graph enumerations are supporting tests, not proof.

## 5. Macroscopic variance consequence

Let delta=2h and sigma be the normalized degree standard deviation. If p in [.25,.32], epsilon=.005, the average normalized degree on A is at least b-epsilon. The overall mean is at most 2[p*b+(b-p)*epsilon]. Their difference is at least (1-2p)b-(3-4p)*epsilon, which is >= .2362 (both terms combine to a decreasing polynomial over the interval). By decomposition of variance into within-group and between-group terms, sigma^2>=p/(1-p)*(.2362)^2>= (.2362)^2/3 > .13^2. Thus the first certified region has genuinely macroscopic degree variation, in contrast to XXVIII-XXX's small-standard-deviation criteria. The high-degree independent-set hypothesis is substantive; high variance alone does not imply it. The family includes e.g. unbalanced bicliques and incomplete or nonbipartite prefixes with the stated high-degree set; no novelty claim for individual graphs already covered in prior phases.

## 6. Limitations

This does not imply arbitrary high-variance extremizers are impossible, does not settle near-optimal bipartition ratios or large missing rectangles, and does not establish a new unconditional global constant. No Lean kernel verification or external peer review. Main branch only; collaborators' branches unchanged.
