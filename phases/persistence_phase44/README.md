# Phase XLIV–XLVIII: activation-safe special edges and weighted schedule repair

Research draft, not externally reviewed or formally verified. This is a restricted C5 lifecycle theorem with a strictly weaker *early-special* restriction than Phase XXXIX–XLIII on its stated neighborhood. It does not resolve arbitrary suffixes. The proof uses the Phase XXXIV early-block comparison and the Phase V complete bipartite benchmark; those dependencies are not independently recertified here. All asymptotic statements take n to infinity for fixed positive t, before taking t to zero. The objective Q is the sum of the number of nontriangular edges after each edge insertion.

## 1. Setup and exact weighted exchange

Let A,B,C,D,E be the consecutive nonempty classes of a complete C5 blow-up with integer sizes a,b,c,d,e, and put p=a+c, s=d+e, q=b+s, h=ab+bc+cd+de+ea. The suffix edges are partitioned into J=AD,CE,within-D,within-E (the repair block), I=within(A union C),within B (core edges), and U=BD,BE (special edges). Both H and K=K_{p,q} are maximal triangle-free, so every suffix edge immediately lies in a triangle and remains non-live. The core prefix edges AB and CB are exactly the complete bipartite graph K_{p,b}. A B vertex is core-activated once it is incident to a BB edge. A special edge is called unsafe if its B endpoint has not been core-activated at its insertion. Let u_bad count unsafe special edges preceding the last J edge; safety after that time is irrelevant.

Given P, postpone just those u_bad unsafe early special edges to immediately after the last J edge, preserving all other relative orders, obtaining P0. At each retained event the graph is a subgraph of the corresponding original state, so every old live edge remains live if it was live before. The moved events have nonnegative score and each originally scored at most h. Consequently Q(P) <= Q(P0)+h*u_bad. In fact the h*u_bad can be replaced by the sum of original live scores over the moved events. Every special edge before the last J edge in P0 is safe: the core order was unchanged.

Pack all J events in P0 first (preserving their order), and then all retained events (I and U) in their original relative order, to obtain P1. At an event of P0 let x,y count internally activated vertices in the left core and B, respectively. Let N count retained events processed (both I and U). Put D_f=pb-(p-x)(b-y) at J event f. Before completion, let E0,D0 count vertices of E,D which have no special B-neighbor yet; let W1,W2 count missing AD,CE edges. The old core edge live count is exactly (p-x)(b-y): a core edge dies through an internal core neighbor, or a D/E witness involving a special edge, whose B endpoint must already be core-activated. This latter kind of witness cannot kill a core edge not already dead. At corresponding retained pre-completion events in P1, core live counts coincide and every old small edge (AE,CD,DE) is dead. At J events P1 has all pb core edges live and at least as many other old live edges as P0, by deletion of earlier retained edges. After both orders have performed the last J and all formerly preceding retained events, their states coincide.

The small live count at each retained event before completion is bounded by

    small_live <= (E0/d + e/a)*W1 + (D0/e)*W2.                  (1)

Indeed a live AE edge requires its A endpoint to have no D-neighbor and its E endpoint to have no B-neighbor. Thus at most (W1/d)*E0 such edges survive. Similarly CD contributes at most (W2/e)*D0. A live DE edge requires its D endpoint to have no A-neighbor, contributing at most (W1/a)*e. These are necessary conditions, not assumed sufficient.

For a missing AD event f, define L_f to be the sum of E0/d+e/a over preceding retained events; for CE use D0/e. This double-counts each W term exactly once for each later missing edge. It proves the exact finite inequality

    Q(P0)-Q(P1) <= sum_{f in AD,CE} L_f - sum_{f in J} D_f.    (2)

In particular, when e=d=c, set r=1+e/a. Then each individual charge per retained event is <=r. Unlike the previous exchange bound, the dominant part of the charge decreases when vertices of D/E receive any special edge. This is the key improvement.

## 2. Local normalized constants and the two cutoffs

Hereafter use normalized masses p in [0.432,0.433], q=1-p, a=p-t, b=q-2t, c=d=e=t in (0,0.002]. For finite integer counts converging to these masses, all displayed continuum quantities are limits (or estimates up to o(1) for fixed t); finite event counts are scaled by n^2, vertex counts by n and Q by n^4. The proof can be read along any subsequence of orders. The bounds have strict rational margins, and integer rounding is harmless. Define

    p0=.432, p1=.433, b0=.563, b1=.568, tau=.002,
    smax=.004, rbar=1+tau/(p0-tau)=216/215,
    theta=.9, T0=.237, T1=.239, delta=.0007,
    Nmax=(p1^2+b1^2)/2+smax*b1=.2573285,
    L=p1*b1-T0=.008944.

At a pre-completion state all specials are safe, so N <= (x^2+y^2)/2+s*y (the actual finite edge capacities are even smaller). Consequently

    D=bx+py-xy >= min(rbar*N,.99*pb).                         (3)

For a proof, the function D-rbar*((x^2+y^2)/2+s*y) is concave, since its Hessian has eigenvalues -rbar +/- 1. It is nonnegative on the union of [0,theta*p] x [0,b] and [0,p] x [0,theta*b] by its corner values. The two axis conditions are rbar*p/2<=b and rbar*(b/2+s)<=p; the two upper right corner conditions follow from the interval inequalities in verify.py. Outside this union D>=.99pb. This proves (3). Since .99*p0*b0>rbar*T1, every missing event with N<=T1 has L_f<=rbar*N<=D_f in normalized event-count units. If there is no later missing event, packing is non-lossy up to rounding.

Otherwise, take the retained-event cutoff T0, which exists before J completion. Let Z_D,Z_E be the masses of D/E vertices with no special B-neighbor at this cutoff, and Z=Z_D+Z_E. The old core count in the core-only order is <=L after T0 by (3) and monotonicity. For each missing event with N>T1, D_f>=rbar*T1. The charge to it from all retained events through T0 is <=rbar*T0. The DE part of its later charge (only for AD events) is bounded by (rbar-1)*Nmax. These fit within D_f, because rbar*(T1-T0)>(rbar-1)*Nmax. The remaining charge for AD is <=(Nmax-T0)*Z_E/d, and for CE <=(Nmax-T0)*Z_D/e. Summing over at most ad and ce missing events, equation (2) gives

    Q(P0)-Q(P1) <= (Nmax-T0)*(a*Z_E+c*Z_D)
                <= kappa*Z,                                 (4)
    kappa=p1*(Nmax-T0)=.0088022405.

Here and below Q in normalized displays denotes its limiting scaled value; equivalently add o(1) at finite n. In particular the residual is zero when all D/E vertices have received a special neighbor before cutoff. No count bound on early safe special edges is used.

## 3. Schedule repair pays for every untouched vertex

Compare P1 to K1, the K_{p,q} prefix followed by a clique on D union E and the identical retained order. By Phase XXXIV (its equation (4), upper-bound side), on this symmetric direction

    Q(K1)-Q(P1) >= p^2*t^2-(8/3)*p*t^3-t^4/2.               (5)

This is a lower bound for the gap against the *specified* K1, not a claim of its optimality. The old cross edges incident to D/E in K1 are all dead after its clique block. Let C denote the core-only suffix score for the same retained core order with all special events removed, and C_L,C_B its two side contributions. Write U_B for the sum of the live core count at each B vertex's first BB activation in that core-only order (normalized by n^3). A finite counting bound is

    C_B <= (b-1)/2 * U_B                                      (integer sizes).

To see this, list the B vertices in activation order, breaking ties arbitrarily. Assign each BB edge to its later-ranked endpoint. It contributes at most the live count at that endpoint's activation. A vertex ranked k receives exactly k-1 edges in the full BB clique; its activation weight w_k is nonincreasing in k. The reverse Chebyshev inequality sum (k-1)w_k <= (b-1)/2 sum w_k proves the bound. For the L-side events, after i internal edges at least the least k with binom(k,2)>=i vertices are active, so C_L<= b sum_i(p-k(i)). In the limit C_L<= b*p^3/6. Thus in normalized units

    U_B >= (2/b)*(C-b*p^3/6).                               (6)

If C < p*b^3/6-delta, replace the entire retained order of K1 by B-clique expansion first, L-clique expansion next, and specials last. This comparison K order has core suffix score at least p*b^3/6. K1's core-event contribution is at most C (extra specials can only kill core edges), and its special-event contribution is at most s*b*pb. Therefore the improvement is at least delta-s*b*pb, which exceeds kappa*Z because Z<=s and the rational low_core_margin in verify.py is positive.

If C >= p*b^3/6-delta, (6) gives U_B >= 2*(p0*b0^3/6-b1*p1^3/6-delta)/b1 (positive numerator). For each untouched z at T0, advance every edge zv with v a B vertex already core-activated by T0 to immediately after v's first BB activation. All these edges originally occur after T0. The core order and all other relative orders are unchanged. Moving a special edge to a point at which its B endpoint is already core-activated cannot kill additional live core edges; it is safe to advance. Before T0 all other special edges were safe too (since T0 precedes J completion). Thus each moved special edge has new score at least the core-only live count at that activation. Its original score is <=L (after cutoff). The total gain for z is at least the sum of early activation weights minus L per early activated B vertex. Each omitted late B activation has weight <=L, so the gain is >=U_B-b*L per z. All nonmoved event scores do not decrease: at every earlier event the new edge has a core-activated B endpoint, and no old D/E cross edges are live in K1. This argument does not require safety of any specials after the last J edge. In total the repair produces a comparison K2 with

    Q(K2)-Q(K1) >= Z*(U_B-b*L) >= .0106358512441*Z,

where the last decimal is rounded down. The exact rational lower coefficient in verify.py exceeds kappa by .0018336107441. Combining the low-core and high-core cases, there exists a complete-bipartite comparison order with improvement at least the positive residual in (4). If no late missing event occurs, use K1 itself. Taking subsequential limits justifies these bounds even when the core score C crosses the case threshold along the sequence. All constants were chosen explicitly, not optimized.

## 4. Result and scope

Let upsilon(t)=limsup u_bad/n^2 for a family of suffixes. Since every comparison K order is bounded by the asymptotic complete-bipartite optimum F(p), the cleaning cost, equations (4),(5), and the repair imply

    Phi_family(t) <= F(p)-p^2*t^2+(8/3)*p*t^3+t^4/2
                         +(pq-pt+t^2)*upsilon(t).           (7)

This holds for p in [0.432,0.433], 0<t<=.002. At p=alpha, if upsilon(t)=o(t^2), the maximum within the class of all such families has quadratic coefficient -alpha^2, using the Phase XXXIV early-block lower construction (u_bad=0). In particular the family with no unsafe early specials has expansion B-alpha^2*t^2+O(t^3). This is strictly weaker than requiring *all* early specials to have density o(t^2), on this neighborhood: safe edges can number Theta(t*n^2) before completion, as the large structured examples demonstrate. For a family matching/exceeding B for every sufficiently small t, (7) implies liminf upsilon(t)/t^2>=alpha/(1-alpha). This is a necessary condition only. Arbitrary early unsafe edges still need to be controlled, and no unrestricted C5 exclusion or new global extremal bound follows. The restricted-class topological equivalence has not been established; the earlier unrestricted transfer cannot be applied to this class without proving it preserves the restriction.

## 5. Reproduction and verification

Run `python verify.py` (standard library). It checks nine rational constant margins and the exact weighted exchange bound, cleaning inequality, reverse Chebyshev bound and schedule repair on 480 seeded small random/cleaned orders plus two structured cases n=500 and n=1000. The trace uses incremental bitset updates for old live edges; 30 small random inputs also check every state by direct common-neighbor tests across all five comparison traces. The large cases process all BB and left core edges before the J block, with BD safely interleaved and BE delayed. At n=1000 there are 1126 early safe BD edges and no unsafe early ones; the repair increases the complete bipartite comparison score by 137002932. These calculations are sanity checks, not exhaustive enumeration, not a numerical proof for all masses, and not a direct evaluation of the asymptotic optimum. No new global upper bound, external review, Lean certification or GitHub update.
