# Phases XXXIX–XLIII: delayed core interleaving and schedule repair for C5
Research draft, not externally reviewed or formally verified. This package proves a larger **restricted** class of symmetric C5 perturbations has the same quadratic coefficient as Phase XXXIV–XXXVIII. It does not solve arbitrary C5 suffixes. The proof uses Phase XXXIV's early-block gap and Phase V's complete-bipartite optimum and plateau merge. The full C5 topology transfer concerns unrestricted suffixes, not this restricted optimization.

## 1. Definitions and exact exchange inequality
Let A,B,C,D,E be the consecutive nonempty classes of a complete C5 blow-up with integer sizes a,b,c,d,e. Set p=a+c, q=b+d+e, s=d+e, h=ab+bc+cd+de+ea, m=ad+ce. All missing edges are legal from the full prefix. Q counts nontriangular edges after each insertion, with prefix contribution h(h+1)/2. Partition the suffix into:
* repair block J = AD, CE, within-D, within-E;
* core edges I = within (A union C), within B;
* special edges U = BD, BE.
These are disjoint and exhaustive. Let R count U-edges occurring before the last J-edge in an arbitrary suffix P. Postpone those R edges to immediately after the last J-edge, preserving all other relative orders, to obtain P0. Since all live edges are old prefix edges, earlier retained events cannot lose score, the tail is identical, and each moved event loses at most h. Thus Q(P0)>=Q(P)-hR.

Now move all J-edges in P0 before the intervening core edges, preserving their relative order and the relative order of all remaining edges. Call the result P1. For a J-event f in P0 let N_f be the number of earlier core edges and x_f,y_f the numbers of internally activated core vertices in A union C and B. Define D_f=pb-(p-x_f)(b-y_f). Set

    r=max(e/d+e/a,d/e).

Then, exactly at finite n,

    Q(P1)-Q(P0) >= sum_{f in J} D_f - r sum_{f in AD union CE} N_f.     (1)

In particular define E=sum_{f in AD union CE} max(0,r N_f-D_f). Then

    Q(P) <= Q(P1)+hR+E.                                               (2)

Proof: During the pre-completion interval in P0 no special edge is present. Core live edges AB and CB form the complete bipartite graph on the internally untouched vertices; D and E cannot witness a triangle containing a core edge because B has no neighbor in either class. At a J-event P1 has all pb core edges live, whereas P0 has pb-D_f. Its remaining old edges cannot be fewer in P1 since the preceding core edges were removed. At a core event the live core count is unchanged by packing, and all small old edges AE,CD,DE are dead in P1 (both cross rectangles were completed). If W1,W2 are remaining AD,CE edges at that event in P0, AE live count is at most (e/d)W1: every live AE edge requires its A endpoint to have no D-neighbor. CD count is at most (d/e)W2 by reflection. A live DE edge requires its D endpoint to have no A-neighbor; hence DE count is at most (e/a)W1. Total small live count <=r(W1+W2). Summing over core events, each remaining missing edge is charged once per earlier core event, giving (1); dropping nonnegative terms yields (2). At the block-completion point both orders contain identical edges, so tails agree. QED.

## 2. Explicit core cutoff
Let theta=9/10. Suppose r>=1 and

    r*p/2<=b, r*b/2<=p,
    r*(theta^2*p^2+b^2)/2<=pb,
    r*(p^2+theta^2*b^2)/2<=pb.                                  (3)

For any pre-completion core state with N prior core edges and x,y activated vertices, N<=(x^2+y^2)/2. The function

    D(x,y)-r*(x^2+y^2)/2 = bx+py-xy-r*(x^2+y^2)/2

is concave (Hessian eigenvalues -r+1,-r-1). On each rectangle [0,theta*p]x[0,b] and [0,p]x[0,theta*b], its corner values are nonnegative by (3), hence it is nonnegative everywhere on their union. Outside the union D>=pb*(1-(1-theta)^2)=0.99pb. Consequently

    D >= min(r*N,0.99pb).                                      (4)

If every missing AD/CE event has N<=0.99pb/r, then E=0 and the packed order dominates P0. This permits many core events, including arbitrary mixing between both core partitions. In normalized symmetric masses p in [0.432,0.433], c=d=e=t in (0,0.005], a=p-t, b=1-p-2t, we have b in [0.557,0.568], r=1+t/a. The inequalities (3) hold by conservative rational interval bounds, and 0.99pb/r>=0.23546061. Thus 0.235n^2 earlier core edges at every missing event suffice, subject to rounding and the absence of early special edges. For the general R case the same estimate gives Q(P)<=Q(P1)+hR.

## 3. No unconditional packing: explicit counterexamples
Let c=d=e=1, a=p-1, n=p+b+2. Choose a distinguished vertex A*. First insert CE and every AD edge except A*D. Next add all internal core edges avoiding A*, namely the clique on (A union C) minus A* and the clique on B. Finally insert A*D. Append the remaining edges in any order. No special edge occurs before repair completion. The only extra old edge live at these core events, relative to the packed order, is A*E. At the final missing event the original loses pb relative to packing, since B is fully activated. Thus

    Q(P)-Q(P1) = binom(p-1,2)+binom(b,2)-pb.                   (5)

For positive right-hand side this disproves unconditional *same-relative-order packing*, even with R=0. It does not disprove existence of another early-block order at least as good, nor global bipartite optimality. `witness.py` independently simulates four examples up to n=1000 using bitset triangle detection. In the n=1000 example p=433,b=565, advantage=7781; the normalized weights approach the local direction. The counterexample motivates the following alternative comparison.

## 4. Repair late schedules rather than pack them losslessly
Return to normalized symmetric weights as in section 2 (or integer counts converging to them for fixed t). Write all bounds below after division by n^4; endpoint discretization errors vanish for fixed t. Let rho=limsup R/n^2 along a family. Phase XXXIV compares the packed P1 to a K_{p,q} filtration K1: first its complete bipartite prefix, then a clique on D+E, then the same tail. Its gap on this direction satisfies

    Q(K1)-Q(P1) >= p^2*t^2-(8/3)*p*t^3-t^4/2                 (6)

in normalized limiting form. The score bound Q(K1)<=F(p) is always valid.

If E>0 in (2), some missing event has rN_f>D_f. By (4), N_f>0.99pb/r. All special edges in K1 follow at least that many core insertions: the packed block is followed by the original pre-completion core events, then the postponed special edges, then the original tail. Hence at each special event the live core count is at most 0.01pb, using (4) at the corresponding core state (adding special edges only kills more). All old cross edges incident to D/E in K1 are already dead after the initial D+E clique. Let S_core be the optimum normalized suffix score on K_{p,b} (excluding its prefix-end state). The suffix after the D+E clique in K1 is bounded by S_core+0.01 p b^2 s: at core events delete special edges to obtain a core-only order, and at the sb special events apply the live bound.

Construct a better K order with the identical prefix and initial D+E clique. Run an optimal core clique-block order, inserting all s edges from each B vertex to D+E immediately after that vertex's first core activation. These inserted edges do not kill additional live core edges, since that B vertex is already internally active and D/E are already internally active. They add s times the sum of live core counts at B activations. The Phase V smoothed block merge for b>p can take the first 3b/4 mass of B before any A union C activation (up to o(n) rounding). Therefore this sum is at least p*int_0^(3b/4)(b-v)dv=(15/32)p b^2 in normalized n^3 units. The ordinary core score is S_core+o(1) by the same asymptotic benchmark (the finite Betti and live objectives differ by O(n^3)). Thus

    F(p)-Q(K1) >= (15/32-1/100)*s*p*b^2 >= 0.12t.           (7)

Meanwhile by (4) the normalized residual E is at most

    m*max(0,r*(p^2+b^2)/2-0.99pb) < 0.01t,                  (8)

since m=pt and s=2t. Rational interval verification in repair.py gives upper coefficient 0.0085843765804 and lower repair coefficient 0.12297029364. These have strict margins. Consequently whenever the simple packing has positive residual, the complete bipartite scheduling improvement more than pays for it. Along any subsequence with E>0 the strengthened bound includes an extra deficit of at least 0.11t, before adding h*rho. All assertions are asymptotic for fixed t then n->infinity; no uniform finite-n error is claimed as t also tends to zero.

## 5. Enlarged quadratic theorem and necessary conditions
For all symmetric t in (0,0.005] and p in [0.432,0.433], for any family of suffixes with normalized early-special density limsup R/n^2<=rho(t), equations (2), (6), (7), (8) imply

    Phi_family(t) <= F(p)-p^2*t^2+(8/3)*p*t^3+t^4/2+h*rho(t),   (9)

where h=pq-pt+t^2 is now normalized prefix edge density. In the positive-residual subsequence the right side is smaller by 0.11t. No cutoff on the number of core insertions is required. In particular at p=alpha, if rho(t)=o(t^2), then the unrestricted supremum within that early-special restriction has expansion B-alpha^2*t^2+o(t^2), since the Phase XXXIV early-block lower construction has R=0. For R=0 the stronger O(t^3) error holds. These are maxima within classes allowing the stated early-block construction, not lower bounds on every individual order.

To match or exceed B at p=alpha, any unrestricted candidate must satisfy

    rho(t) >= [p^2*t^2-(8/3)*p*t^3-t^4/2]/h,

hence liminf rho(t)/t^2 >= p/q approximately 0.7623755 for a family that matches or exceeds B for every sufficiently small t. Late positive-residual candidates require an additional 0.11t/h in this lower bound. This is a necessary condition, not a contradiction, since rho can be as large as 2bt=O(t). The arbitrary-suffix quadratic coefficient remains open; the remaining obstruction is early BD/BE edges. The proposed sample-based route was not implemented in this package.

## 6. Reproduction
Run `python verify.py`, `python witness.py`, `python repair.py` (Python 3 standard library). The first tests the exact exchange/charging inequality on 840 actual suffixes, including 280 core-only orders and 38 threshold-certified packings; maximum n=41. The second simulates the four explicit counterexamples, up to n=1000. The third verifies the rational interval constants and solves exact integer core clique-block DPs with/without activation-time special insertions for five rounded symmetric partitions up to n=2000. These checks do not replace the analytic arguments or exhaust arbitrary suffixes. No new global bound for arbitrary filtrations, external review, Lean 4 certification, or GitHub change. Earlier drafts are dependencies and have not been comprehensively re-certified here.
