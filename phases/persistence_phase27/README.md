# Phases XXVII–XXIX — Uniform local P4 exclusion

Research draft, not externally or formally reviewed. The objective is Q, the sum of nontriangular-edge counts, constrained to a specified triangle-free P4 blow-up prefix followed by edges that immediately create a triangle. No claim for fixed-prefix Betti optimization, arbitrary C5 prefixes, or unrestricted global optimum. This proof extends the canonical-regret argument of Phase XXIV–XXVI, restated below.

## Theorem
Let p+q=1, p,q in [2/5,3/5], a=p-c, b=q-e, and 0<c,e<=tau=10^-8. Let Phi be the limsup of optimal normalized Q for the prefix H=K_{p,q} minus C x E, interpreted through integer class sizes converging to these masses. Write F(p) for the full complete-bipartite prefix asymptotic optimum. Then

Phi <= F(p) - (ce/2) min(pe,qc) + (32768/3)c^2 e^2(c+e).   (1)

In particular Phi <= F(p)-(ce/4)min(pe,qc) < F(p) <= B for *all* positive c,e in this neighborhood, without any ratio restriction. The explicit radius is deliberately conservative. As before, use the earlier full-bipartite benchmark only; the proof does not require prior isolate-repair results.

## 1. Weighted protected vertices and missing-edge budget
Use normalized vertex and edge masses. At a suffix state, internal edge densities i,j give u=sqrt(2i), v=sqrt(2j), R=p-u, S=q-v. Actual internally activated vertex masses x,y satisfy delta=x-u>=0, gamma=y-v>=0; put X=p-x and Y=q-y. Denote by P the mass of active A vertices having no internal A neighbor (protected), and Q' its B analogue. Let L_A be the density of live A-E edges whose A endpoint is protected and whose E endpoint is inactive. Define L_B symmetrically. Every live prefix edge is either between inactive endpoints or one of these two types: AB requires both endpoints inactive, AE requires inactive E and either inactive A or protected A; CB is symmetric. All suffix edges are triangular. Consequently

T <= XY+L_A+L_B,
T-RS <= D_A+D_B,
D_A=L_A-delta(Y+gamma/2), D_B=L_B-gamma(X+delta/2).

The unweighted estimates L_A<=P min(e,Y), u^2 <= (x-P)^2+2Pc, and u^2<=x^2-P^2 hold exactly for normalized finite graphs (diagonal terms may be relaxed). Protected vertices have internal neighbors only in C, and no edges among themselves. As in Phase XXIV, P<=4delta+u 1_{u<4c}: if x>=4c then x^2-u^2>=P(2x-P-2c)>=Px/2, giving P<=4delta; else P<=x and u<4c. Also P<=sqrt(2u delta)+delta from P^2<=x^2-u^2.

Let W be the density of missing C-E edges at the current state. If Y>0, for each protected A vertex z let l_z be its live inactive-E neighbor mass, d_z its internal-C neighbor mass, and theta_z=l_z/Y. These weights lie in [0,1]. Define P_eff=(sum theta_z)/n, D_eff=(sum theta_z d_z)/n. Weight each protected vertex by 1-theta_z, all other active vertices by 1. The remaining weighted edge density is i-D_eff (since protected vertices have no mutual edges), bounded by (x-P_eff)^2/2. Hence

u^2 <= (x-P_eff)^2+2D_eff.

Also L_A=Y P_eff. For every pair consisting of an alive E neighbor and an internal C neighbor of z, the C-E edge must be missing, otherwise the A-E edge is triangular. Counting such pairs gives

Y D_eff=(sum l_z d_z)/n <= a W.

If D_A>0, P_eff>delta, so P_eff-delta=u-(x-P_eff)<=2D_eff/u. Therefore, when u>=p/2,

D_A <= Y(P_eff-delta) <= 2a W/u <=4W.   (2)

If Y=0 or D_A<=0, this holds trivially. The reflected bound holds when v>=q/2. This is the new key estimate, valid at finite n as well. It does not require W to be bounded below in terms of c or e.

## 2. Canonical path regret
The internal events trace a monotone staircase (u,v) from (0,0) to (p,q) up to finite-size rounding. Event mass is u du+v dv. Define f_p(u)=u(p-u), g_p(u)=3p^2/16 for u<=3p/4 and f_p(u) thereafter, and A_p(u)=integral_0^u(g_p-f_p)=u(4u-3p)^2/48 on the plateau and zero thereafter. Define analogous functions on the other side.

The canonical score S_can=integral RS(u du+v dv) assigns each pair of activation coordinates (u,v) its f_p(u) if the left is first and f_q(v) otherwise. Replacing these by g increases the score by E_sm=integral A_p(u)dv+integral A_q(v)du >=0 (integration by parts). Choosing the larger g for every pair gives S_opt=double integral max(g_p,g_q). This is achieved by the descending merge of the nonincreasing g profiles with each plateau processed together, for which smoothing regret vanishes. The difference between this score and the smoothed path is a nonnegative sorting regret E_sort, the integral of the pairwise excess of the larger g over the chosen g. Thus S_opt-S_can=E_sm+E_sort and F(p)=(pq)^2/2+S_opt. The full-prefix Q optimum follows from the fact that the canonical clique expansion minimizes the number of active vertices for each internal edge count. This also gives the earlier complete-bipartite asymptotic Betti benchmark, but does not assert fixed-P4 equivalence.

## 3. Charging early and intermediate extra gains
Use K=65536, L=1024, S0=1/256. The unweighted bound in section 1 gives

D_A <= e*u*1_{u<4c} + delta[4min(e,Y)-Y-gamma/2].

If S>=12e the bracket is nonpositive (if Y<4e then gamma>=8e). If S<12e and R>=Ke its positive part is at most 4eR. If S<12e and R<Ke, u>=p/2 and (2) bounds the whole D_A by 4W; this terminal region is disjoint from u<4c. The reflected statements hold for D_B.

For the early term on vertical events, charge e*u*v dv to A_p(u)dv, since A_p(u)>=u/64 for u<4c and e<=1/64. The reflected horizontal term is paid by the other smoothing integral. No more than E_sm is used.

For early own-side (horizontal) events with S>=S0, use the sharper capacity bound P<=sqrt(2u delta)+delta. Then

D_A <= e sqrt(2u delta) - (S/2-2e)delta <= 512 e^2 u,

by maximizing the quadratic in sqrt(delta), since S/2-2e>=1/1024. The bracket bound ensures D_A<=0 outside u<4c when S>=S0. Integrating the early own-side positive bound costs at most (32768/3)e^2 c^3. The reflected cost is (32768/3)c^2 e^3.

For early horizontal events with u<4c and S<S0, all right coordinates v' in [q-1/32,q-1/64] are already processed. On this interval g_q(v')<=3/160 while g_p(u)>=3/100, so the sorting regret per du is at least 9/51200. The early own-side surplus density e u^2<=16 tau^3 is at most one seventh of this. Thus this entire charge costs <=E_sort/7. The reflected early own-side charge costs <=E_sort/7 as well.

For the intermediate left surplus 4eR on S<12e, R>=Ke, consider horizontal events. All v' in [q-Le,q-12e] are already processed; g_p(u)>=R/16 while g_q(v')<=Le<=R/32. The resulting sorting regret density per du is at least (L-12)eR/32 >=28eR. This pays the surplus density 4eR*u by a factor >=7. For vertical events use the unprocessed u' in [u,u+R/2], g_p(u')>=R/32 and g_q(v)<=12e<=R/64. Sorting regret per dv is >=R^2/128>=28eR, again a factor >=7. These pair sets do not overlap within each individual charge as its integration coordinate varies. The reflected two charges satisfy the same bounds. Summing the four intermediate charges and two early own-side sorting charges costs at most 6 E_sort/7, with no need to assume disjointness between different charges. All early and intermediate terms except the two explicit quadratic integrals are therefore paid by canonical regret.

## 4. Charging the terminal terms against delayed missing events
Let ell=ce, h=pq-ell, lambda=min(a/c,b/e). At the k-th missing-edge event (k normalized by n^2), every already inserted missing edge has an internally active C or E endpoint, because it must have made a triangle upon insertion. Thus k<=e x_C+c y_E, and disjoint killed original C-B and A-E edge densities are >=b x_C+a y_E>=lambda k. Hence T<=h-lambda k. This provides the standard total missing-event penalty (1+lambda)ell^2/2=(ce/2)min(pe,qc) relative to the complete prefix.

The unused nonnegative penalty at each missing event is h-lambda k-T. If either terminal region (R<Ke,S<12e or its reflection R<12c,S<Kc) has been reached, all subsequent states have T<=RS+p e+q c<=12K tau^2+tau. At such a missing event h-lambda k>=pq-ce-min(ae,bc)>=6/25-tau^2-tau. Thus the unused penalty is at least 1/5. Let W_* be the missing mass at the first internal event in either terminal region (zero if none). All subsequent missing events pay at least W_*/5 in total slack. The total remaining internal-event mass in a left terminal region is at most (K+12)e (since u,v<=1); similarly (K+12)c on the right. By (2) both terminal charges combined are at most 8(K+12)tau W_*<W_*/5. Therefore all terminal surplus is paid by unused missing-event penalty, irrespective of the size of W_* or of the ratio c/e. This is the second new ingredient.

## 5. Finish and finite-size limit
On finite graphs, use normalized integer class sizes, event mass 1/n^2, and right-endpoint activation coordinates. The finite capacity and missing-edge budget estimates are exact. For the internal path, extend to (p,q) from its terminal coordinates sqrt(p^2-p/n), sqrt(q^2-q/n) by a path of event mass O(1/n). The canonical integrals and the piecewise polynomial envelope terms in section 3 differ from the discrete sums by o(1) uniformly in the event order for fixed positive masses: maximal coordinate increments are <=sqrt(2)/n; any moving coordinate crosses a fixed threshold at most once. For the diagonal-free terminal argument, use the first internal event in either terminal region: the remaining internal-event mass on each side is bounded by its displayed region width plus 1/n^2, W can only decrease, and all subsequent missing events are individually charged at least 1/5. Hence the total terminal estimate incurs only o(1). The normalized finite prefix-versus-missing-event penalty converges to the expression in section 4; endpoint convention differences are o(1). Taking limsup gives (1). Constants have strict slack; rounding masses within the stated range is sufficient, and the optimal ratio is interior.

Finally (32768/3)c^2 e^2(c+e) divided by ce min(c,e) is at most (65536/3)tau^2 < 1/10. Since min(pe,qc)>=(2/5)min(c,e), the remainder is smaller than (ce/4)min(pe,qc). This proves uniform strict exclusion for all positive weight ratios. For c=e=t the upper is F(p)-min(p,q)t^3/2+O(t^5); the earlier anchor construction provides F(p)-pt^3/2-t^4/6 for p<q and sufficiently small t. Thus the cubic coefficient is unchanged, but the quartic coefficient is not determined.

## 6. Computational checks and limitations
`verify.py` executes 17 exact rational constant tests and scans actual random legal suffixes on six finite configurations. It checks weighted capacity and the exact missing-pair incidence inequality. The late-surplus numerical check uses a rational square-root enclosure with an explicit 10^-12 error. The graphs are not tiny-mass examples satisfying tau: they test the key algebraic lemma in a more broadly applicable setting. `results.csv` and `verification.txt` are actual outputs. This is supplemental verification, not formal proof or exhaustive enumeration. No external review, no GitHub modification, no new unrestricted upper bound, and no claim to have excluded all P4 weights. Remaining work includes larger-weight P4 global certificates, genuine C5 perturbations, and independent auditing of prior phases.
