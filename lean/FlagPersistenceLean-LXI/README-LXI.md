# LXI — Vertex-cover moment inequalities and boundary-safe support coverage

## Scope

The unrestricted equality remains open. The prior LX certificates were actually replayed. This phase gives a new cut-independent uniform exclusion for limiting one-edge-triple density sigma >= 0.04115; a boundary-safe 52-variable relaxation with a complete cover for one fixed query; and a separate nontrivial small-current-cross-omission query. It does not cover every parameter of the original LIX 8-tangent model, nor every positive defect. The unrestricted upper constant remains Junqi's audited 0.04535734976750359. No Lean kernel check or external peer review.

## 1. New finite, cut-independent theorem

Normalize vertex degrees by n, edge counts by n^2, and vertex averages by 1/n. Let H be a triangle-free prefix, J a suffix state containing H, S its surviving nontriangular original graph. Write f=deg_H/n, g=deg_S/n, m=1-deg_J/n, h=e(H)/n^2, ell=e(S)/n^2, T=e(J)/n^2, mu=1-2T, V=Var(f), and R_fm=E(f*m). Thus E f=2h, E g=2ell, E m=mu; all quantities include ordered diagonal omissions. The one-edge-triple identity is sigma=h-4h^2-V.

Every current open neighborhood N_J(v) is independent in S. Its complement is a vertex cover of S. Therefore ell <= E(f 1_{V\N_J(v)}), which by covariance Cauchy-Schwarz is at most 2h*m(v)+sqrt(V*m(v)*(1-m(v))). For h>0 and 0<=ell<=h, the smaller root of (ell-2h*m)^2=V*m*(1-m) is

    m0=(4h*ell+V-sqrt(V^2+4V*ell*(2h-ell)))/(2*(4h^2+V)).

It lies in [0,ell/(2h)] and is a lower bound on every m(v). To see this, if m>=ell/(2h) the conclusion is immediate; otherwise the unsquared inequality has nonnegative left difference, and the upward quadratic must be nonpositive. The degenerate V=0 case yields m0=ell/(2h).

Every live edge has disjoint current neighborhoods, hence E(g*m)>=ell. Since f-g>=0, R_fm >= ell+2*m0*(h-ell)=R0. The inserted-degree function q=1-f-m>=0 satisfies E q=2(T-h), so E(m*q)>=2*m0*(T-h). Expanding m=f*m+m^2+m*q pointwise gives Var(m)<=mu*(1-mu)-R_fm-2*m0*(T-h). Cauchy-Schwarz gives the necessary condition

    (R0-2h*mu)_+^2 <= V*[mu*(1-mu)-R0-2*m0*(T-h)],

with the bracket necessarily nonnegative. This uses the original, dead-original and inserted edge budgets jointly. It strengthens LX's inequality because R0>=ell and T>=h. The root lower bound, R0 and bracket are valid on finite graphs without an asymptotic correction.

## 2. Exact uniform integration

Use the inherited audited static envelope and integral from LX. Under sigma>=s, h<=H(s)=(1+sqrt(1-16s))/8 and V<=h-4h^2-s. Cover h<=.1945 by the inherited static-only bound. For s=.04115, h_cap rounded up to 1e-6 is .198059. Cover [.1945,.198059] by 356 closed cells of width at most 1e-5. In each use 500 time cells on envelope parameter v in [1,2].

For a candidate survivor density e, use upper h and V to obtain a lower m0; equivalently solve the relaxed cover inequality with upper 2h and V. The smaller root is rounded down using upward integer square-root rounding at scale 10^15. Use lower h in 2*m0*max(0,h-e), lower 2(T-h), upper A=2h*mu, and upper B=mu*(1-mu). These bounds follow from interval endpoints, since mu is in [0,1/2] on the credited time cells. Rejection at e rejects all larger achievable densities: the fixed lower bound on m remains valid and e+2*m0*max(0,h_low-e) is nondecreasing because m0<=1/2. Bisection therefore preserves a certified upper endpoint (no assumption about floating monotonicity). Use the minimum of this and the LX cap. Credit a lower loss per cell by downward-rounded width and downward-rounded right-endpoint envelope; ignore negative and outside-interval losses. Include the prefix loss (1/4-h_upper)^2/2. Take the minimum across the full h cover, and use the proved pi upper 355/113.

Exact replay obtains

    U(.04115)=14822705724570917/339000000000000000
             =0.04372479564770182...
    B_lower-U=423508248791/169500000000000000 > 0.

This covers all H, all cut choices and all suffix orders at limiting sigma>=.04115; Junqi's finite approximation transfers it to C(s). Monotonicity then covers all s>=.04115 (empty classes above 1/16). The 361-cell .04112 test returns .04372834573159882, above B_lower; no exclusion there. A finer attempted scan timed out and is not credited. This is a 0.001859 decrease of the previously certified threshold .043009, not a global-constant improvement. The 356-cell certificate accounts for 178000 density/time combinations, with the low-h static case evaluated separately.

Actual exhaustive verification (C++17): all nonempty labeled triangle-free prefixes on n=3..5 and all suffix subsets; 433 prefixes, 42734 states, 213062 vertex cover inequalities. The stronger R0 using the actual minimum missing degree strictly exceeds ell in 35455 states. All exact integer assertions passed. This is a check of the theorem's component inequalities, not enumeration of Q* optima.

## 3. Boundary-safe 52-variable support cover

Retain LIX's variables (10 original capacity variables, 10 original block edge masses, 16 degree-product moments and 16 live endpoint moments), using a 3-tangent grid for this demonstration rather than 8. Clear the x,y denominators in all mixed-block lower bounds; at a zero endpoint the cleared inequalities remain valid by direct counting. Clear the LVI chord denominator 1-k; at k=1 the resulting inequality is harmless. Use the upper k endpoint for this chord. The LVII square-root chord is weakened to sqrt(u^2+d^2)<=u+d, avoiding division by dmax=0. The low-degree cap uses the upper omission endpoint and downward square-root rounding. Empty classes have zero mass variables; k may be arbitrary on an empty class. Clip r=a-x and s=1-a-y to nonnegative interval values. The actual graph remains in the relaxed domain even where interval combinations violate x<=a or y<=1-a. All bounds preserve nonnegative variables. Interval evaluation uses exact lower row coefficients, upper right sides, upper capacities and upper objective base. The result is a boundary-safe *weaker* version of the 52-variable model, not equality to every original LIX row.

At the fixed query h=.24, I=.001, D=.011, L=.055, sigma_min=.008, T_target=.4, use a root covering all a with a(1-a)>=h-I, all supports x,y, and all k_R,k_S in [0,1]. Swap sides so x>=y. Intersect every box with necessary support inequalities x<=a,y<=1-a,xy>=L-2D. Children split at the same midpoint and cover the parent after safe shrinkage. The 199-node complete binary tree has 100 leaves: 96 verified by rational duals and four by the simple capacity bound. Maximum upper 3329539318496713421654069843/8327415702898688000000000000=.39982864279703667. Standard-library-only replay reconstructs the tree, verifies every leaf and checks full usage. No feasibility or optimum assertion from the numerical proposer is used.

This fixed query is already excluded by the static envelope (T(3)=.39, E(T(3))=.03 < .055). It is a coverage and boundary-handling test, not new integral credit. Tighter near-envelope query h=.2447,I=.000833,D=.006133,L=.057,sigma_min=.004,T=.345 hit the 150-node budget with an unresolved path; other tighter trials timed out. They are not certified. Full 52-variable coverage over all h,D,L,sigma,V,I and time remains open.

## 4. Nontrivial positive-current-omission query via threshold supports

For any cut of masses a,b with current cross missing mass <=D and cross live mass >=L, define X,Y to be vertices with cross live degree at least eta>0 (normalized by n). Let x,y be their masses. All live pairs outside X times Y touch a low-live-degree endpoint, so xy>=L-eta*(1-x-y)>=L-eta. Every internal neighbor of a vertex in X must miss all of its live opposite neighbors, hence has missing cross degree >=eta. Such neighbors have total mass at most D/eta on that side. Thus internal edges touching X have mass <=xD/eta, and internal edges away from X have mass <=(a-x)^2/2. Symmetry yields

    T <= a(1-a)+[(a-x)^2+(1-a-y)^2]/2+(x+y)*D/eta.

No division by support masses is needed. This is a separate cheap analytical bound, not the 52-variable dual. With h>=.2447, original internal mass <=.000833, D<=.000001, L>=.057, eta=.001, the root for all qualifying cuts and supports is covered by 113 nodes and 57 leaves. Exact maximum bound

    20887585468073370710622002933119680249993781/60591323004091044833809764610680560025600000
    =.34472898812034636 < T(2.3)=.3449351811364343.

This excludes total live mass >=.057833 at this time or later while the cut budgets hold. The static envelope E(T(2.3))=.05813350992440116 is strictly larger, so this query is nontrivial relative to it. No lower sigma assumption is needed; it applies in particular to sigma>=.004 when the other conditions hold. The original h lower bound and internal budget justify the a root; unlike the previous query h need not be exactly fixed. If the current cross-omission budget already holds at the start of the bin T(2.3), it persists, and the loss against the static envelope on [T(2.3),T(2.304)] is at least 1.9276945414e-8 by a right endpoint rectangle. This conditional loss is NOT a uniform all-prefix area credit. A separate complete-current-cross D=0 case was also covered in 83 nodes/42 leaves. No claim that every prefix has a qualifying cut with small current cross omissions.

## 5. Replay

    python3 -S replay_LXI.py
    g++ -O3 -std=c++17 verify.cpp -o verify && ./verify

The first replays all 100 leaves of the fixed 52-variable cover, the new uniform integral, and the 57-leaf positive-current-omission cover without any optimizer. Optional discovery: `python3 outer.py .24 .011 .055 .008 .001 .4 500` (SciPy proposes prices, exact rational replay decides); `python3 -S cover_moment.py .04115 .04112`. The old LX replay and new fixed replay actually completed. All artifacts preserve fixed certificates. No new unrestricted bound, no proof of positive-defect rigidity below .04115, no Lean kernel certification, no claim of external novelty.