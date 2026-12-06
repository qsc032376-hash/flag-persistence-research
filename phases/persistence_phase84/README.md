# Phase LXXXIV — General vertex marginals, weighted perturbation, and odd-girth cores

Research draft, 2026-12-06. No external review, Lean formalization, or GitHub changes. This phase does not scan C5 weights, and does not prove the global conjecture. All new arguments below concern arbitrary triangle-free prefixes (and arbitrary suffixes for the prefix-only objective). They are independent of the previous local C5 repair theorems.

## 1. Definitions

For an edge ordering beginning with a triangle-free graph H, let Q^dis be the number of successful ordered pairs (e,f) with four distinct endpoints, where e belongs to H and is present and nontriangular immediately after f is inserted. In a normal-form filtration all live edges belong to H, so Q^dis differs from the full lifetime sum Q by at most O(n^3). Let R_v count successful pairs having v as an endpoint. Each pair has four endpoints, so sum_v R_v=4Q^dis. A matching of two disjoint edges can contribute at most one successful ordered pair (the earlier edge must be the first member of the pair).

Write h0=e(H), d0=deg_H(v), D0=Delta(H), h=h0/n^2, d=d0/n, D=D0/n.

## 2. Exact finite vertex marginal bound

Let b_1>=...>=b_{n-1-d0} be the H-degrees of vertices distinct from v that are not H-neighbors of v. Put B_v(s)=sum_{i=1}^s b_i. Then

    R_v <= d0*binom(n-2,2) - 2*binom(d0,3)
           + sum_{k=d0+1}^{n-1} min(h0-d0, B_v(n-1-k)).             (1)

Proof: Partition the successful pairs involving v by whether the matching edge incident to v belongs to H. If it does, choosing that H-edge and its disjoint partner gives at most d0*binom(n-2,2) pairs, regardless of which edge is inserted first. If three other vertices all belong to N_H(v), their three leaf-leaf edges are absent in H by triangle-freeness. When the first leaf-leaf edge is inserted, the two incident spokes die. The other two possible matchings on these four vertices cannot succeed; therefore subtract 2 for each triple of H-neighbors. These triples correspond to disjoint sets of candidate matchings, so the subtraction is valid.

If the matching edge incident to v is not in H, it must be the event f. At its insertion the degree of v has risen to k, where d0+1<=k<=n-1. Every surviving disjoint H-edge must touch at least one of the n-1-k vertices still nonadjacent to v, since otherwise v is a common neighbor of its endpoints. All such nonneighbors are in the original nonneighbor set. The number of possible H-edges is at most B_v(n-1-k), by summing degrees of these vertices, and also at most h0-d0. Summing over the star insertions proves (1). No normal-suffix condition was used.

Since B_v(s)<=D0*s, the decreasing integrand Riemann-sum bound implies for D>0

    R_v/n^3 <= d/2 + integral_d^1 min(h,D(1-x)) dx.

With the star correction retained this is at most

    d/2 - d^3/3 + integral_d^1 min(h,D(1-x)) dx + O(1/n),         (2)

uniformly. The error can be taken as d^2/n since 2 binom(d0,3)/n^3=d^3/3-d^2/n+2d/(3n^2). If D=0 the score is zero. For d<=1-h/D the integral is h(1-d)-h^2/(2D); otherwise it is D(1-d)^2/2. Because h<=D/2, for any d<=1/2 the following simpler bound holds by monotonicity of the integrand in h:

    R_v/n^3 <= 3D/8 + (1-D)d/2 - d^3/3 + O(1/n).                 (3)

Equation (1) is stronger than (2)-(3) and can use the whole degree distribution of the nonneighbors, not just the maximum degree.

## 3. Universal marginal balance via weighted cloning

Let C=limsup_n max Q_n/n^4 for the unrestricted lifetime objective. In Phase VI the asymptotic equivalence with first Betti total persistence was established; here only the definition of C and the certified bipartite lower bound C>=B0=0.0437272 are needed. The same normal form works for Q (Phase X). For any fixed finite prefix-only filtration define

    P(w)=sum_(successful disjoint pairs with support {i,j,k,l}) w_i*w_j*w_k*w_l,
    w_i>=0, sum_i w_i=1.

The coefficients are nonnegative; multiple matchings on the same support are counted with multiplicity. For every w, P(w)<=C: approximate w by proportions of integer clone class sizes, replace each original insertion by the complete cross-edge block between the corresponding independent clone classes, and postpone all within-class edges. If e,f form a successful disjoint pair in the template, every clone edge corresponding to e stays live throughout the block for f, since a triangle would project to a triangle of three distinct template vertices in the original graph after f. This gives at least the product of the four clone counts successful disjoint pairs. Different template pairs have disjoint sets of lifted pairs. Divide by the fourth power of the total size and take the clone size to infinity. Extra contributions not counted by P are harmless. This works even if the lifted suffix has additional triangle-free births.

Put u_i=1/n, p=P(u)=Q^dis/n^4, a_i=R_i/n^3, mu=4p, z_i=a_i-mu. Then E_i z_i=0 and a_i in [0,1/2] since there are at most three matchings on a four-set containing i. Thus |z_i|<=M=1/2. Let V=E_i z_i^2 and choose w_i=(1+lambda*z_i)/n with lambda=1/2. This is a nonnegative normalized weight vector. Expanding the product for each support:

    prod_{i in support}(1+lambda*z_i)
      >= 1+lambda*sum z_i
         -(3lambda^2/2+M*lambda^3+M^2*lambda^4/4)*sum z_i^2.

The quadratic term is bounded by |z_i*z_j|<=(z_i^2+z_j^2)/2. For triples, average this pair inequality over the three pairs and bound the remaining factor by M. For the four-factor term, average the pair inequality over the six pairs and bound the other two factors by M^2. The resulting coefficients are exactly as displayed. After summing over successful pairs and dividing by n^4, the linear term equals lambda*E_i a_i*z_i=lambda*V, whereas the squared term sum is E_i a_i*z_i^2<=M*V. Hence

    C >= P(w) >= p + (143/512)*V >= p + V/4.                    (4)

This is an exact finite-to-asymptotic comparison (no rounding error in P). In particular any asymptotically extremal sequence of normal-form filtrations satisfies

    (1/n) sum_v (R_v/n^3 - 4Q^dis/n^4)^2 -> 0,
    R_v/n^3 -> 4C in probability over a uniform vertex v.

This does NOT assert that the prefix degrees themselves are regular. It is a necessary condition on the joint graph and event order. It also shows why a low marginal vertex can be removed or downweighted, without claiming that low prefix degree alone suffices. Quantitatively, if a fraction theta of vertices have a_i<=4B0-gamma and p is within delta of C, then either delta>gamma/8 or (4) yields delta>=(143/2048)*theta*gamma^2. Indeed mu=4p>=4B0-4delta. This provides a strict gap from C when theta and gamma are positive constants, not necessarily an absolute upper bound below B0.

## 4. Explicit low-degree exclusion corollaries

In (3), for fixed small d<=1/2 the expression increases with D, and for the listed degree ranges it increases with d. Exact rational checks give the following sufficient marginal-deficit thresholds:

    D cap    d cap      upper bound for a_v (ignoring O(1/n))
    .400     .080      .1738293333333
    .420     .060      .174828
    .450     .022      .1747964506667
    .460     .0089     .1749027650103

All are strictly below 4B0=.1749088. In an asymptotically extremal sequence with the corresponding maximum-degree cap, the fraction of vertices with degree below the listed low-degree cap must tend to zero. More generally any positive-mass set of vertices violating the marginal condition using the exact bound (1) is impossible. These statements are not a proof of min degree >3n/8, and do not yet settle the low-degree peeling goal of Phase LXXXIII.

## 5. Stronger structural core for odd-girth-restricted general graphs

Let g>=5 be odd, and suppose H has no odd cycle of length <g. If H is not bipartite, take a shortest odd cycle C of length l>=g. It is chordless: a chord would create a shorter odd cycle. Every vertex outside C has at most two neighbors on C. Otherwise the gaps between consecutive neighbors have lengths at least two, and one gap is odd because l is odd. With at least three gaps the odd gap is <=l-4, yielding a shorter odd cycle by joining its two endpoints through the outside vertex. (If H has triangles then g>=5 already excludes them.) Hence sum_{v in C}deg_H(v)<=2n, and delta(H)<=2n/l<=2n/g. Consequently minimum degree >2n/g forces bipartiteness for this odd-girth class.

Repeatedly remove a vertex of degree <=2m/g in the current m-vertex induced graph. The final induced graph K is bipartite, with |K|=m, rho=m/n. Counting each removed edge at its first removed endpoint and applying Mantel to K yields

    e(H) <= m^2/4 + [n(n+1)-m(m+1)]/g,
    h <= 1/g + (1/4-1/g)*rho^2 + O(1/n).

Using the prior necessary prefix density h>=389/2000 in the limit for asymptotically extremal normal-form sequences, the following lower bounds on the final bipartite core proportion hold:

    g=7   rho>=sqrt(241/500)=.6942621983...
    g=9   rho>=sqrt(1501/2500)=.7748548251...
    g=11  rho>=sqrt(2279/3500)=.8069342335...
    g=13  rho>=sqrt(1019/1500)=.8242167999...

In particular any C5-free triangle-free candidate has an induced bipartite core on at least 69.4% of its vertices asymptotically, strengthening the general 33.47% core size from Phase LXXXIII for this class. This is a structural reduction, not a proof that the peeled vertices can be discarded at no cost. The elementary odd-girth argument is not claimed as a new graph-theoretic result.

## 6. Reproduction and limitations

Run `python verify.py` (standard library only). It checks (1)-(2) on seeded arbitrary suffix filtrations, computes exact rational weighted polynomials and verifies (4), tests explicit clone instances, verifies exact degree-deficit certificates, and tests the odd-girth peeling inequality. See `verification.txt`, `tests.csv`, `degree_thresholds.csv`. Random tests are supplementary, not proofs.

Remaining: control all peeled vertices and establish an extremal structure theorem or a competing construction; exclude all general prefixes, including ones with C5 and moderate minimum degree; finish unresolved C5 directions. No new unconditional global upper constant or full conjecture proof. Next: combine marginal balance with time-specific death constraints and find inequalities that force a stronger graph structure (or exhibit a counterexample to the desired reduction).
