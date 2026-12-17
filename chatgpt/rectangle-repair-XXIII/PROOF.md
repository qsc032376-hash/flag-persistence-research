# Rectangle repair XXIII — schedule coupling and averaged missing-degree thresholds

Scope: Q is the prefix-only lifetime objective. XXII's numerical certificate was independently re-executed. We extend strict global complete-bipartite replacement to h>=0.249994 (twelve times the width of XXII) and record a low-density exclusion h<=0.1935 from the previously audited static envelope. Neither proves strict gain throughout the intermediate range; replacement may change the cut and all insertion orders. No new global C* upper bound or Lean check.

## 1. Schedule coupling

Normalize vertex sizes by n and edge counts by n^2. Let H be any triangle-free prefix of density h, A,B any cut of sizes a,b, i the original internal edge mass, D=ab-h+i the original missing cross mass, and c=max(a,b). Put J=K_(A,B). For a vertex v write m(v) for its H-missing opposite-side degree divided by n. For tau>0 mark v bad iff m(v)>=tau, and denote the bad vertex mass by z(tau). Count at most c z(tau) internal edges incident to bad vertices (normalized). For each original suffix, retain only the internal insertion events with both endpoints good, keeping their relative order.

Construct a suffix of J by reading the retained events, but at each event use the next edge of the canonical nested clique expansion on that event's side. Complete all unused events afterward. This is legal since the number of retained events on each side is at most its total internal edge count. At original time t let u,v be the masses of all vertices on the respective sides with at least one good internal neighbor in the current graph (including any initial internal edges). Every retained event so far has both endpoints in the respective active set. Since the active sets increase, its cumulative side count is at most binom(nu,2) or binom(nv,2). Thus the canonical suffix activates no more than nu or nv vertices, by the minimal clique capacity characterization. With zero insertions the activated count is zero. Consequently the J live reward at the matched retained slot is at least n^2(a-u)(b-v).

Every old live cross edge incident to an active vertex must have its opposite endpoint missing from a good internal neighbor of the active vertex (else a triangle exists). Select one such neighbor for each active vertex. Each has current missing cross degree at most tau*n. Counting the union of such live edges rather than counting all witness multiplicities gives at most tau(u+v)n^2<=tau*n^2. The remaining old cross live edges number at most n^2(a-u)(b-v), and old internal live edges number at most i*n^2. Therefore at each retained slot the original reward exceeds the constructed J reward by at most (i+tau)n^2. Removed original suffix slots number at most (D+c z)n^2, each of reward at most h*n^2. All additional J suffix rewards are nonnegative.

Subtract the J prefix reward from the H prefix reward and normalize. The difference is (h^2-(ab)^2)/2+(h-ab)/(2n^2). Since ab=h+D-i, adding hD gives hi-(D-i)^2/2. There are at most (1/2-h)n^2 retained slots. It follows for every tau that
Q(H,pi)/n^4 <= Q*(J)/n^4 + i/2 +(1/2-h)tau+hc z(tau)+1/(8n^2).
Here we used h<=1/4 for the finite prefix error and discarded the nonpositive square. The argument permits original internal edges and even nonbipartite H. The complete-bipartite optimum satisfies Q*(J)/n^4=F(a)+O(1/n) uniformly: the canonical clique order maximizes live reward for each fixed internal side interleaving; its reward differs from the Betti component-product reward of the same order by at most O(n) per event (zero insertions in one side is the only potential discrepancy), and prefix ranks cost at most n per event. Then apply Theorems 1–2 of junqi/bipartite-optimum, BIPARTITE_OPTIMUM.md. Thus the displayed coupling inequality holds with F(a)+O(1/n) in place of Q*(J)/n^4. The error is uniform in the cut, threshold and original schedule.

## 2. Threshold averaging

Layer cake gives int_0^infinity z(tau) d tau=2D, including the finite graph empirical degree distribution. For positive A0,B0, average A0*tau+B0*z(tau) on [0,T]: its mean is at most A0*T/2+2*B0*D/T. Take T=2 sqrt(B0*D/A0). Hence its infimum is at most 2 sqrt(A0*B0*D); this suffices for a uniform bound because the coupling inequality holds for every positive threshold. With the convention z(tau)=mass with m(v)>=tau, an exact minimizing threshold need not be attained; alternatively choose any threshold giving the bound plus an arbitrary epsilon and take the infimum. For D=0 take tau->0. Cases A0=0 or B0=0 follow by limits (only positive parameters are used in the certificate).
Consequently
Q(H,pi)/n^4 <= F(a)+i/2+2 sqrt(hc(1/2-h)D)+O(1/n).
This is a global comparison with the complete cut, not a proof that its score exceeds that of every incomplete cut.

## 3. Improved cut and analytic bound near balance

Let delta=1/4-h. Start with the neighborhood A of a maximum-degree H vertex, which is independent. If i0 is internal mass in B, summing degrees over B gives h+i0<=ab. Hence i0<=delta, a>=1/2-sqrt(delta), and initial cross omission D0<=2delta. Mark vertices in B missing at least a/2 of A, total mass z0<=2D0/a<=4delta/a. Unmarked B is independent because adjacent vertices must have disjoint A-neighborhoods, each strictly larger than a/2. For a marked vertex its neighborhoods in A and unmarked B span a missing rectangle by triangle-freeness, whose area is at most D0. Assign the marked vertex to the side where its neighborhood among the two unmarked sides is smaller, contributing at most sqrt(D0) internal mass per unit marked mass. Edges with two marked endpoints number at most z0^2 n^2/4 by Mantel. Thus the new cut has internal mass
i<=I(delta)=(4delta/(1/2-sqrt(delta)))*sqrt(2delta)+(4delta/(1/2-sqrt(delta)))^2/4.
This elementary repair is a conservative specialization of the audited Phase XLVI cut construction. For the new cut let s=|a-1/2|. Then D=delta+i-s^2>=0.

Write g(t)=3/16 for 0<=t<=3/4 and t(1-t) thereafter. From BIPARTITE_OPTIMUM.md, F(a)=(ab)^2/2+ab int_[0,1]^2 max(a^2 g(x), b^2 g(y)) dxdy.
Since c=1/2+s and ab<=1/4,
F(a)<=1/32+(c^2/4)J0, J0=2 int_0^1 (1-t)g(t)dt=283/1536.
In particular F(1/2)=1051/24576. For 0<=s<=s0, F(a)<=F(1/2)+K*s with K=J0(1+s0)/4. Let delta<=d0, i<=I0, e=d0+I0<=s0^2, A0=1/4+d0 and C0=(1/2+s0)/4. Then hc<=C0 and 1/2-h<=A0. The coupling and Cauchy-Schwarz in R^2 give
Q/n^4 <= F(1/2)+I0/2+K*s+2 sqrt(A0*C0*(e-s^2))+O(1/n)
<=F(1/2)+I0/2+sqrt(K^2+4*A0*C0)*sqrt(e)+O(1/n).
No independent maximization of balance and missing mass is necessary.

## 4. Exact high-density certificate

Choose d0=6/1000000, s0=1/400, a0=1/2-s0, z0=4d0/a0, I0=z0*(35/10000)+z0^2/4. Verify s0^2>d0+I0, (35/10000)^2>2d0, and M=358/1000 has M^2>K^2+4*A0*C0. Therefore for all such prefixes and suffixes
Q/n^4<=U23+O(1/n), U23=F(1/2)+I0/2+M*s0
=16598350794187/380169600000000 =0.043660384192178964....
The explicit XXII complete bipartite order with p=7/16, q=9/16, first expand the q-clique to mass 1/2, then the entire p-clique, has asymptotic score B0=2863/65536=0.0436859130859375. The strict gap B0-U23>25/1000000. Thus for all sufficiently large n and every H with h>=0.249994, a completely new complete-bipartite order strictly improves Q. Uniform asymptotic gap at least B0-U23. The interval width is twelve times XXII. No positivity is asserted for same-cut promotion or for density near the best bipartite split.

## 5. Low-density exclusion (corollary of existing audited envelope)

Use the static nontriangular envelope of junqi/global-structural-theory/GLOBAL_CERTIFICATE_AUDIT.md (published Gruslys–Letzter theorem as cited there). In normalized units E(t)=t through 1/4 and, for u>=1, T(u)=(u^4-u^2+2u)/(2(1+u^2)^2), E(T(u))=u/(1+u^2)^2. The prior audit proves the envelope asymptotically uniformly and supplies its antiderivative R(u)+atan(u)/32, where
R(u)=(3u^7+11u^5-43u^3+48u^2-3u)/(96(1+u^2)^4).
For any h<=h0=387/2000=0.1935, use h as a live cap until time T(5/4), then E. The prefix contributes h^2/2+o(1). Therefore
Q/n^4<=h*T(5/4)-h^2/2+atan(4/5)/32-R(5/4)+o(1).
The quadratic expression in h increases on [0,h0] because h0<T(5/4). Bound atan(4/5) above by its alternating Taylor partial sum through the positive j=40 term. The exact rational certificate gives Ulow=0.043660247809411475... < B0-25/1000000. Hence these low densities also admit a uniform positive complete-bipartite replacement for sufficiently large n, assuming the already-audited static envelope. This is a numerical corollary of prior external theorem/audit, not a new static extremal graph theorem.

## 6. Status and reproducibility

The two exclusions leave candidate densities in (0.1935,0.249994). The relevant best bipartite density near 0.245455 is still inside. An unrestricted strict improvement for every high-density prefix is false if it includes an already optimal complete-bipartite prefix and the replacement is restricted to complete bipartite graphs. The meaningful unresolved claim is nonnegative comparison for every prefix, strict for nonextremizers (or a direct global upper bound), especially incomplete/nonbipartite near the benchmark density. Even proving strict for all incomplete prefixes would need careful finite versus asymptotic quantifiers. The coupling error is not yet small enough there. No claim of full repair or C*=B*. verify.py was actually executed locally using Python Fraction arithmetic, including XXII recheck; output recorded in verification.txt. This tests numerical certificate inequalities, not a machine formalization of the analytic proofs.
