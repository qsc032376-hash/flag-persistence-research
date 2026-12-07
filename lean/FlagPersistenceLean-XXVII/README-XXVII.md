# Lean-XXVII — Near-regular spectral exclusion with relaxed max-cut threshold

Scope: prefix-only Q*, not original Betti persistence. The archived lower benchmark B0=0.0437272 is imported. XXVI's certificate was independently rerun in Python and reproduced exactly (349258267981803/8000000000000000).

## 1. Irregular finite support bound

Let H be triangle-free on n vertices, h edges, minimum degree a>=1, maximum degree b>0, and C=MaxCut(H). Let J contain H and preserve k>0 original edges S, with support U of size s. Put x_v=n-1-d_J(v), M=binom(n,2)-|J| and R_k=(n-2)k+n max(0,k-C).
Then
 2M >= R_k/b+(a-1)(s-2k/b)+(n-s)k/b.
Proof: for u in U, a protected neighbor v has d_J(v)>=a, and disjoint J-neighborhoods imply x_u>=a-1. By XXIV,
 b sum_U x_u = sum_U d_S(u)x_u+sum_U(b-d_S(u))x_u
 >= R_k+(a-1)(bs-2k).
For w outside U its nonneighbors in U cover S because its neighbors form an independent set in S. Every cover vertex meets at most b edges, so x_w>=k/b. Add the two inequalities. More generally any lower bound a>=1 and upper bound b on H degrees work, even real-valued. No regularity of H, J, or S is required.

## 2. Centered spectral inequality without regularity

Let delta=2h/n^2, eta>=0, and suppose all H degrees are in [(delta-eta)n,(delta+eta)n]. Suppose the Rayleigh quotient of the adjacency matrix A on 1-perp is at most L*n. This is the largest eigenvalue of the compressed operator on 1-perp, not necessarily the second adjacency eigenvalue of an irregular graph. Put z=s/n, y=1_U-z*1.
Expand
 2e_H(U)=z^2*2h+2z*1^T A y+y^T A y.
Here 1^T A y=sum_U(d_H(v)-delta*n)<=eta*n*s and ||y||^2=s(1-z).
Thus
 2k/n^2 <= (delta+2eta)z^2+L*z*(1-z).
This supplies a support lower bound when L<=delta (as in the certificate): for x=k/h, z>=the unique root z0 in [0,1] of delta*x=(delta+2eta)z0^2+L*z0*(1-z0). The RHS is increasing, starts at zero, ends at delta+2eta.

## 3. Asymptotic exclusion

Assume delta in [.39,.40], eta=.0005, L=.125, and C/h<=c=.801. Apply section 1 with a=(delta-eta)n, b=(delta+eta)n for sufficiently large n. Normalize:
 M/n^2 >= F(delta,x,z)-O(1/n),
 F = 1/2 * [r*((1-delta+eta)*x+max(x-c,0)/2)
                 +(delta-eta-r*x/2)*z],
 r=delta/(delta+eta).
If the z coefficient is nonnegative replace z by z0; otherwise replace it by 1. This yields continuous f(delta,x), nonnegative since in the negative branch F at z=1 equals half of [delta-eta+r*((1/2-delta+eta)*x+max(x-c,0)/2)], and in the positive branch all terms are nonnegative. Sum horizon bounds as in XX and take uniform Riemann-sum limits:
 limsup Q*/n^4 <= sup_delta [delta/4-delta^2/8 - delta/2*integral_0^1 f(delta,x) dx].
The exact rational certificate in certify.py gives an upper enclosure of
 1400090300707094639/32024000000000000000
 = 0.04372003187319182 < B0.
An additional tradeoff point eta=.0006, c=.8 gives 50016385261281591/1144000000000000000 = 0.04372061648713426 < B0. The combined more permissive point eta=.0006,c=.801 is NOT certified by this grid; its upper is 0.04373055908452749, not a counterexample. These are sufficient conditions, not necessary ones.

Nonvacuity: perturb equal C5 blow-up class masses to (1/5+t,1/5-t,1/5,1/5,1/5) for sufficiently small fixed t>0, and round or use rational t. The normalized average degree is .4-2t^2, degrees are not all equal, and their deviations from the average tend to zero as t tends to zero. The max-cut fraction is continuous in class masses because maximum cut of a complete blow-up can be chosen not to split any class (optimize each class linearly), so it tends to .8. For the compressed Rayleigh condition, use the orthonormal normalized class indicators: the adjacency operator divided by n has five-by-five block matrix with adjacent entries sqrt(w_i*w_j), and is zero on the within-class zero-sum directions. The constant unit vector corresponds to sqrt(w); projection to its orthogonal complement varies continuously with w. At equal masses its maximum compressed Rayleigh quotient is (sqrt(5)-1)/10<.125. Thus sufficiently small nonzero t meets all conditions and the family is genuinely irregular with deviations of order n. Some of these graphs may already be excluded by older C5-specific results; this is not a novelty claim about those particular examples.

## 4. Certificate details

R=10000, e=eta*R, c0=c*R. For degree cell [a/R,b/R] and x cell [j/R,(j+5)/R], a lower bound for z0 is l/R where l is the largest integer satisfying
 R*((a+2e)*l^2+1250*l*(R-l)) <= a*j*R^2.
This follows by maximizing eta/delta and L/delta at the lower delta endpoint. Let coeff=2*(a-e)-j-5 and v=l if coeff>=0 else R. Since r>=a/(a+e) and r<=1, a lower bound for F is
 [a*(2*(R-b+e)*j+max(j-c0,0)*R)+(a+e)*coeff*v]/[4*R^2*(a+e)].
Clamp to zero using f>=0. Sum these over x cells of width 5/R, multiply by a/(2R), and subtract from the increasing baseline evaluated at b/R. All arithmetic is exact. 50 degree cells x 2000 x cells per parameter pair. The original XXVI case is recovered at e=0,c0=8000. The code was executed locally for all stated points; no Lean kernel check.

## 5. Limitations
This is near-regularity, not arbitrary irregularity. The benchmark is imported, the spectral and max-cut hypotheses remain restrictive, and the horizon relaxation need not be attainable simultaneously. No unconditional global bound or proof of Conjecture 34. No homological transfer claim. Main only; collaborators' branches not edited.
