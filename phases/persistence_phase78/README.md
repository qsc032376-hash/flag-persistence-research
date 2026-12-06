# Phase LXXVIII — exact direction region and a thin positive-C5 boundary strip

Research draft; conditional on Phase 5's complete-bipartite benchmark, Phase 27's canonical-regret inequalities, and (where stated) the Phase 74–77 repair and rigidity arguments. No claim of external verification, Lean formalization, or global conjecture proof. Scores are old-prefix-edge lifecycle scores; successful disjoint pairs differ by O(n^3). For positive fixed C5 weights, the separate Phase 30 transfer is needed for asymptotic Betti persistence. Use B for the scalar bipartite optimum and A,B,C,D,E for graph classes as context permits. All vertex masses below sum to one unless otherwise specified.

## 1. Extend the Phase 77 directional comparison to limiting zero ratios with d/r bounded below

Let r=c+d+e -> 0, a->alpha, b->1-alpha, and d/r>=kappa>0. The Phase 77 weighted comparison is applicable at each fixed positive weight vector, even if c/r or e/r subsequently tends to zero: rational cloning is performed before the large-n limit. Its crude form is uniform, since all mixed four-set counts with >=2 small vertices are O(r^2), and the extra amplified same-class pair terms in the C and E comparisons are nonnegative. The Phase 74 isolate bound is uniform in its stated core-size range. Thus near-optimal sequences (score >= B-O(r^2)) have a+c-alpha=O(r) and the weighted sum of the nonnegative comparison deficits is O(r^2). For the D comparison the weight d/r is bounded below, so its individual average deficit is O(r^2); consequently the Phase 75 early-connection rigidity arguments still apply. The effective core activation lemma uses only the near-optimal lower bound on Q0 and is unaffected by the ratios of the small classes.

Pass to subsequences on which c/r and e/r converge. If e/r has a positive limit, the E deficit is O(r^2) and Phase 75's recovered E-copy pairs apply as in Phase 77. If e/r tends to zero, every original mixed two-small term involving E is o(r^2); the same-class amplified E subtraction after weighting is O(re)=o(r^2), and the purported recovered E term is also O(re). Hence we can use the ordinary E comparison, omitting the recovery, with only o(r^2) change to the final bound. No bounded individual E deficit is needed in that case. If c/r tends to zero, the corresponding original mixed terms are o(r^2) and weighted C subtraction is O(rc)=o(r^2); the C comparison otherwise uses just its prefix lower bound, not individual C rigidity. The remaining CD/DE small-pair estimates require D rigidity, which is available. The five-vertex mutual-exclusion counting inequality extends to zero limiting ratios because the direct weighted bound uses max(cd,de), not division by a small class mass. Terms with >=3 small vertices stay O(r^3). This proves, on sequences d/r>=kappa and shift O(r), the same asymptotic upper bound as Phase 77,

    Phi <= B + K(c,d,e) - (9/40)(a+c-alpha)^2 + o(r^2).

The argument uses subsequences, so it gives uniform sequential exclusion on compact negative direction sets with d/r bounded below, including limiting axes c/r=0 or e/r=0. It does not claim a uniform explicit radial cutoff, nor apply to sequences d/r->0. As in Phase 77, sequences not near-optimal cannot violate the desired upper comparison; the crude weighted comparison excludes unbounded shift/r when testing Phi>=B. This extends a prior draft proof, not an independent audit of its lemmas.

## 2. Exact sign region for the conservative quadratic coefficient

Write u=c/d, v=e/d, and use A=245511/10^6, S=1458/15625, C=99909/2000000, D=152199/10^6. Here A bounds alpha(1-alpha) from above, S bounds alpha^2/2 from below, C=3A/2-S-9/40, D=A-S. Direct expansion of the Phase 77 conservative upper coefficient gives

    R(u,v)= (1+v)(C*u-S),                 u>=v,
            -S+(C-A)*u+(D+C*u)*v,       u<=v.

Both expressions agree on u=v. Define U=S/C=20736/11101 and f(u)=(S+(A-C)*u)/(D+C*u). Since C,D>0 and f'(u)>0, f(U)=U. The sign condition is exactly u<U, v<f(u), for u,v>=0. To verify: on v>=u, the second expression is negative precisely below f(u); f(u)-u has the sign of (1+u)(S-C*u). On v<=u, negativity is equivalent to u<U. Combining yields the stated region, including the limiting axes. On any compact subset of this region there is a strictly negative upper coefficient in units of r^2 since d/r=1/(1+u+v)>0. This is the full negative region of this conservative polynomial, not necessarily the full negative region of the true quadratic coefficient or of Phi.

Relative area in the direction simplex (c/r,e/r) is obtained from the Jacobian (1+u+v)^(-3); the simplex area in these two coordinates is 1/2. For a rectangle [l,h] x [0,v], relative area equals

    1/(1+l)-1/(1+h)-1/(1+l+v)+1/(1+h+v).

For i=0,...,1866, take l=i/1000, h=(i+1)/1000, v=f(l)-1/1000. Separate convexity of R gives strict negativity over each closed rectangle from its four rational corners. Their interiors are disjoint, and the coordinate transform is injective. Flooring each exact area at scale 10^12 before summing gives a certified relative area lower bound 26425536583/62500000000 = 0.422808585328. These are direction-area certificates only; they cannot be added to the prior four-dimensional absolute volume without a radial cutoff. The negative region also has the explicit axis intercepts u=20736/11101 and v=1152/1879; equality is not certified strict.

## 3. P4 old-edge objective with arbitrary CE completion order

Let p=a+c, q=b+e, p+q=1, p,q in [2/5,3/5], and 0<c,e<=tau=10^-8. The prefix is K_{p,q} minus C x E. Define Psi as the normalized lifecycle optimum counting ONLY the original prefix edges, allowing every missing edge to be added at any time after the prefix, including CE edges which need not close a triangle immediately. This distinction is essential upon deleting class D from a positive C5 graph: a CE edge might have had its only triangle witness in D.

The Phase 27 proof of its weighted protected-vertex bounds (sections 1–3) uses only the internal edge counts and the old-prefix-edge live set. Those inequalities hold for this Psi: the statewise upper bound on old live edges does not count inserted nontriangular CE edges, and the remaining missing-edge mass W still bounds the protected-neighbor incidences. The canonical path comparison counts internal events only. Thus the early and intermediate charges and residual (32768/3)c^2 e^2(c+e) remain valid, with terminal terms pending.

Modify Phase 27 section 4 by setting lambda=0: the missing-event score is bounded by h*ell (h=pq-ce, ell=ce), simply because at most h original prefix edges are alive. The loss relative to the complete-prefix score is ell^2/2. At any missing event after a terminal region is reached, the bound T<=RS+pe+qc<=12*K*tau^2+tau still holds, K=65536. The unused penalty h-T is therefore >=6/25-tau^2-12*K*tau^2-tau>1/5. As in Phase 27 the terminal internal-event surplus is <=8*(K+12)*tau*W_*<W_*/5, so is absorbed by this unused penalty. This does not require a CE triangle witness. The same discrete-to-continuous argument then proves

    Psi <= F(p) - c^2*e^2/2 + (32768/3)c^2*e^2*(c+e)
        <= F(p) - c^2*e^2/4.

All inequalities on constants are verified exactly in verify.py. The bound is quartic, not the stronger cubic bound for normal P4 suffixes in Phase 27. Its new domain is the old-edge objective with unrestricted completion order; it is NOT a fixed-prefix Betti theorem for P4.

## 4. Positive C5 strip: direct deletion and stronger weighted deletion

Let the original C5 masses be (a,b,c,d,e), positive and normalized. Count successful disjoint pairs. Deleting D preserves any success not involving D, since deleting vertices does not create triangles. After renormalization by 1-d, the P4 comparison above applies whenever c/(1-d),e/(1-d)<=tau and (a+c)/(1-d) in [2/5,3/5]. Pairs with a D endpoint have density at most d/2: there are at most |D|*binom(n,3) such four-sets and at most 3 matchings each. Consequently

    Phi <= (1-d)^4 B - c^2*e^2/4 + d/2.

In particular d<=c^2*e^2/4 implies Phi<=B-c^2*e^2/8. This result does not use the isolate-repair lemma.

A stronger strip follows using Phase 74. Set s=c+e, r=s+d, c'=rc/s, e'=re/s. Assume r<=tau, a,b in the Phase 74 core range, and r sufficiently small for its uniform cubic repair error to be less than the explicit positive quadratic subtraction in that theorem. Then the normalized old-core isolate optimum J0(a,b,r)<=B: indeed its bound is F(a)-(a^2+ab)r^2/2+O(r^3). This sufficient radius is not explicitly computed here. All masses (a,b,c',e') sum to one and a+c' lies in the P4 comparison's core range for sufficiently small r.

For a fixed order, write Q0 for the count with no small endpoint; Q_C1,Q_D1,Q_E1 for exactly one small endpoint in the respective class. All counts are normalized. Delete D and clone C,E simultaneously by r/s. Successful disjoint pairs with j small endpoints (no D) are amplified by (r/s)^j, with rational cloning as in Phase 77. Weight the resulting P4 comparison by s/r. In that weighted bound the zero-small term is (s/r)Q0, while every other no-D pair has multiplier (r/s)^(j-1)>=1. Separately restrict to A,B and one D vertex, clone to mass r, average, and weight by d/r as in Phase 77; this covers (d/r)Q0+Q_D1, bounded above by (d/r)B. Thus every original pair is covered exactly or with a surplus, except pairs involving D AND at least two small endpoints total. Their normalized number is at most (3/2)dr, because one can select a D vertex, a distinct second small vertex, and the other two vertices in at most |D|*(r*n)*binom(n,2) ways, with at most three matchings per four-set. Overcounting is harmless.

Combining and dropping the nonnegative surplus gives

    Phi <= (s/r)[B-(c'^2*e'^2)/4]+(d/r)B+(3/2)dr
        = B -(r/s)^3*c^2*e^2/4 +(3/2)dr
        <= B - c^2*e^2/4 +(3/2)dr.

Therefore if dr<=c^2*e^2/12 then Phi<=B-c^2*e^2/8<B. This improves the sufficient strip from d=O(r^4) to d=O(r^3) when c,e are comparable to r. It holds for arbitrary positive c/e and all legal positive-C5 suffixes, with the small-r condition above. It does not cover all sequences d=o(r), and the gap may be quartic rather than quadratic. For example c=e=t,d=t^3/25 satisfies dr=t^4*(2+t^2/25)/25 <= t^4/12 for sufficiently small t.

## 5. Verification and limitations

Run python verify.py (standard library only). The executed script checked 10,000 seeded rational pairs for the exact piecewise identity and sign condition, 1,867 rectangular direction-area certificates (four corners each), and exact P4 slack/constant inequalities. No new large graph enumeration was performed. The positive-C5 strip proof uses analytic comparisons, not statistical evidence. Prior Phase 27 and 74–77 proofs are dependencies, not independently reverified in their entirety. The full direction simplex, intermediate anisotropic directions with d/r tending to zero, explicit uniform radius for the directional theorem, and full positive weight simplex remain unresolved. The previous absolute four-dimensional coverage lower bound and global extremal interval are unchanged. No repository update or formal verification.
