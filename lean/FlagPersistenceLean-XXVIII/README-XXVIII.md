# Lean-XXVIII — Variance-robust spectral support exclusion

Scope: prefix-only lifetime objective Q*, using XX and XXIV. B0=0.0437272 is the archived bipartite lower benchmark, not independently audited here. No original Betti-persistence transfer or unconditional global optimum claim.

## 1. Normalized variance and exceptional vertices
Let H be triangle-free, h=|E(H)|, delta=2h/n^2, and assume its normalized degree standard deviation is at most sigma:
 sum_v (d_H(v)-delta*n)^2 <= sigma^2*n^3.
The centered deviations sum to zero, so Cauchy-Schwarz implies each of the total positive and negative deviations is at most sigma*n^2/2. Fix eta>0; the set B of vertices with degree below (delta-eta)n has size at most (sigma/eta)^2*n. All edges incident to B number at most delta*n*|B|, at most delta*(sigma/eta)^2*n^2. For a protected k-edge subset S of H, after removing its edges incident to B at least k-delta*(sigma/eta)^2*n^2 remain. Select exactly k' = max(0, floor(k-delta*(sigma/eta)^2*n^2)) of these, or fewer when convenient. In particular, for x=k/h and any fixed shift t0>=2*(sigma/eta)^2, one may choose k'=max(0,floor(h*(x-t0))). Then x'=k'/h=max(0,x-t0)+O(1/h). This discards protection constraints, not actual graph edges. All selected endpoints have H-degree >=a=(delta-eta)n. When sigma=eta=0 take B empty, t0=0, k'=k.

## 2. Finite variance-robust missing-edge bound
Let J contain H and preserve S. It also preserves the selected S' of size k'. For k'>0 let U be the support of S', s=|U|, X_v=n-1-d_J(v), M=binom(n,2)-|E(J)| and C=MaxCut(H). Set R=(n-2)k'+n max(0,k'-C).
Every u in U has a protected neighbor in U whose H-degree is at least a. Their J-neighborhoods are disjoint. Therefore a-1<=X_u<=n-1. XXIV gives sum_U d_S'(u) X_u>=R.
Put D=delta*n. Since sum_U (d_S'(u)-D)_+ <= sum_V(d_H(v)-D)_+ <=sigma*n^2/2,
 D sum_U X_u = sum_U d_S'(u)X_u + sum_U (D-d_S'(u))X_u
 >= R+(a-1)(D*s-2k')-(n-a)*sigma*n^2/2.
For w outside U, its nonneighbors in U form a vertex cover of S'. If that cover has q vertices, k'<=D*q+sigma*n^2/2 by the same positive deviation budget. These q vertices are genuine missing neighbors of w. Hence X_w >= max(0,(k'-sigma*n^2/2)/D).
Adding yields the finite inequality
 2M >= R/D+(a-1)(s-2k'/D)-(n-a)*sigma*n^2/(2D)
          +(n-s)*max(0,(k'-sigma*n^2/2)/D).
This does not require a uniform upper bound on any individual degree. For k'=0 use M>=0.

## 3. Variance-based spectral support
Let A be the adjacency matrix and assume its Rayleigh quotient on 1-perp is at most L*n. For z=s/n and y=1_U-z*1, expand
 2k'<=2e_H(U)=z^2*2h+2z*1^T A y+y^T A y.
By centered Cauchy-Schwarz, |1^T A y| <= sigma*n^2*sqrt(z(1-z)). Hence
 delta*x' <= delta*z^2+L*z*(1-z)+2*sigma*z*sqrt(z*(1-z))
            <= delta*z^2+L*z*(1-z)+sigma*z.
For 0<L<delta the final polynomial is strictly increasing on [0,1]. Thus z is bounded below by its unique root z0 for target delta*x'. The first inequality with the square root is stronger; the certificate uses only the simpler polynomial. The compressed spectral bound is not the ordinary second eigenvalue for irregular H.

## 4. Asymptotic upper envelope
Assume delta in [.39,.40], sigma and eta as above, L<.39, C<=c*h. Write t=max(0,x-t0). Dropping the max(0,...) in the outside term of section 2, the normalized bound (uniform O(1/n) error, with fixed positive delta) is
 M/n^2 >= 1/2 * [(1-delta+eta)*t+max(t-c,0)/2
       -(2-delta+eta)*sigma/(2delta)
       +(delta-eta-t/2+sigma/(2delta))*z].
For a convenient conservative certificate drop the nonnegative term sigma*z/(2delta) inside the bracket. With z0 the polynomial root from section 3 at x'=t, minimize the remaining linear expression in z over [z0,1]: use z0 if delta-eta-t/2>=0, otherwise 1. Clamp the resulting lower bound to zero, denoting it f(delta,x). This continuous function also equals zero at t=0. The floor in k' changes the asymptotic estimate by o(1) uniformly (continuity on compact parameter domain); k'=0 needs only M>=0. For any surviving k-edge subset, remaining omissions are at least n^2*(f(delta,k/h)-o(1)), independently of the suffix order. XX's horizon sum and uniform Riemann approximation therefore give
 limsup Q*(H)/n^4 <= sup_{delta in [.39,.40]} [delta/4-delta^2/8 - delta/2*integral_0^1 f(delta,x) dx].

## 5. Exact certificate (executed)
Use Rscale=100000 (different from the finite weighted R), degree cells width 10/Rscale and horizon cells width 25/Rscale. Input sig,e,L0,c0 are integer-scaled sigma, eta, L, c. Shift is rounded UP to t0=ceil(2*sig^2*Rscale/e^2)/Rscale. If e=0 and sig=0 the shift is zero.
For delta cell [a/Rscale,b/Rscale], x cell [j/Rscale,(j+25)/Rscale], let t,T be integer-scaled lower/upper endpoints for max(0,x-t0). Find largest l in [0,Rscale] satisfying
 a*l^2+L0*l*(Rscale-l)+sig*l*Rscale <= a*t*Rscale.
The monotonic polynomial and delta>=a/Rscale show z>=l/Rscale. Let coeff=2*(a-e)-T and v=l for coeff>=0, Rscale otherwise. A uniform lower bound for f is max(0,num)/(4*Rscale^2*a) where
 num=2*a*(Rscale-b+e)*t+a*Rscale*max(t-c0,0)
     -(2*Rscale-a+e)*sig*Rscale+a*coeff*v.
This bounds each positive term from below and the negative constant by delta's lower endpoint; the linear term is bounded using the lower coefficient and correct endpoint according to its sign. Multiplying by cell width and a/(2*Rscale), then subtracting from the increasing baseline at b/Rscale, gives exact rational upper enclosure. Each parameter case evaluates 100 degree cells x 4000 horizon cells.

Actual outputs of certify.py:
(sig,e,L0,c0) = (1,60,12700,80200): 139862585486683287/3200000000000000000 = .04370705796458853, excluded.
(2,100,12500,80100): 6992083972550273/160000000000000000 = .043700524828439204, excluded.
(0,0,13000,80200): 13981183838649937/320000000000000000 = .043691199495781055, excluded.
(3,100,12500,80000): 5600337601034839/128000000000000000 = .04375263750808468, not certified.
Worst enclosure in all four cases is the degree cell [39990/100000,40000/100000]. Last case is failure of this upper certificate, not a counterexample.

The first criterion permits sigma<=1e-5, L<=.127, C/h<=.802, without a pointwise degree-deviation hypothesis. For example take a balanced complete C5 blow-up on a fraction 1-q of the vertices and q isolated vertices, with fixed positive rational q sufficiently small. The mean degree tends to .4(1-q)^2 and the variance to .16*q*(1-q)^3, while maximum pointwise deviation is at least .4(1-q)^2. MaxCut/h=.8 for equal class sizes; the compressed spectral bound tends to (sqrt(5)-1)/10 as q->0 (use the normalized class-indicator matrix plus the isolate class, with projection onto the orthogonal complement of sqrt(class masses); within-class zero-sum vectors give eigenvalue 0). Consequently all first-case hypotheses hold for sufficiently small fixed q, e.g. existence by continuity. This is outside XXVII's pointwise hypotheses, though may be excluded by earlier structural results too. Rounding class sizes changes normalized parameters by o(1); choose rational masses and exact integer multiples for an immediate sequence.

## 6. Limitations
The variance thresholds are tiny, and the spectral and cut restrictions remain substantial. No proof that general extremizers satisfy them, no new unconditional global upper bound, no Lean kernel verification, and no claim of novelty in the literature. The numerical integration certificate has been executed with exact rational arithmetic, not a graph enumeration or formal verification. Main only; collaborators' branches unchanged.
