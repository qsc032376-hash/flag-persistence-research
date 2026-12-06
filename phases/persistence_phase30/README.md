# Phases XXX–XXXIII — Larger local certificates and fixed-prefix homological transfer

Research draft; not peer reviewed, novelty checked, or formally verified. Target: Beers–Botnan, *Extremal Betti Numbers and Persistence in Flag Complexes*, SoCG 2025, DOI 10.4230/LIPIcs.SoCG.2025.14. This note proves new estimates relative to the complete-bipartite benchmark F(p) from Phase V (also derived via canonical regret in Phase XXIV). It does not settle the unrestricted optimum.

## Definitions and statements

For a triangle-free prefix H, all its edges are inserted before any other edge. A legal suffix consists only of insertions that immediately form a triangle. Q_H counts, at every state, the number of inserted edges of H not yet in a triangle; Q_H^arb and Q_H^leg denote maxima over arbitrary and legal suffixes respectively. In the legal case this is the usual nontriangular-edge objective. M_H^leg is the maximum sum of first Betti numbers of the flag complexes over legal suffixes (and arbitrary prefix order), over any fixed field. Normalization is by n^4. Prefix-only scores and the disjoint-pair objective of Phase XII differ by O(n^3), uniformly. The arbitrary-suffix asymptotic prefix-only value is denoted Phi_arb; the legal value below can be interpreted as a limsup.

For P4 use H=K_{p,q} minus C x E, with p=a+c, q=b+e, p+q=1 and p,q in [2/5,3/5]. All letters denote limiting normalized masses. Let B=max F(p), and C0=512000/363.

**Theorem A (larger legal neighborhood).** If 0<c,e<=1/4000, then

Phi_leg <= F(p) - (ce/2) min(pe,qc) + C0 c^2 e^2(c+e)
         <= F(p) - (ce/4) min(pe,qc) < B.

The radius is 25,000 times that in Phase XXIX. No ratio restriction.

**Theorem B (arbitrary suffix, prefix-only).** If 0<c,e<=1/10000, then

Phi_arb <= F(p) - (ce)^2/2 + C0 c^2 e^2(c+e)
         <= F(p) - c^2 e^2/5 < B.

In particular this estimate permits a missing C-E edge to be inserted without making a triangle. Such new edges are not counted as prefix edges. It is NOT an upper bound for unrestricted Betti continuations of a P4 prefix.

**Theorem C (homological transfer).** Let H_n be any complete blow-up of a fixed finite triangle-free graph (class sizes may vary with n). Uniformly in the class sizes and coefficient field,

M_H^leg <= Q_H^arb + o(n^4).

If H_n is maximal triangle-free, every suffix is legal, and |M_H^leg-Q_H^leg|=o(n^4). In particular the latter equality holds for every C5 blow-up with all five classes nonempty. It also holds for nonempty complete bipartite prefixes. This is an equivalence of optimized sums, NOT pointwise equality of Betti and nontriangular-edge counts.

**Corollary D.** Theorem B gives strict local exclusion for legal P4 Betti optimization. In addition, write a C5 mass vector in cyclic order as (a,b,c,d,e), d>0, and set p'=(a+c)/(1-d), q'=(b+e)/(1-d), c'=c/(1-d), e'=e/(1-d). If p',q' in [2/5,3/5], 0<c',e'<=1/10000 and 0<d<(2/5)c^2 e^2, the C5 optimized normalized Betti sum is strictly below B. This is a very narrow genuine positive-weight C5 region, not all C5 weights.

## 1. State inequalities (restated for arbitrary prefix-only suffixes)

Use internal edge densities i,j and canonical activation u=sqrt(2i), v=sqrt(2j). Let R=p-u, S=q-v. Actual activated masses x,y satisfy delta=x-u>=0, gamma=y-v>=0; X=p-x, Y=q-y. Let P be the mass of active A vertices with no internal A neighbor; define the reflected protected B mass analogously. Let L_A count live prefix A-E edges with protected A endpoint and inactive E endpoint, and L_B its reflection. A live AB edge has both endpoints inactive. A live AE edge has inactive E endpoint and either inactive or protected A endpoint; the reflected fact holds for CB. Thus, with T counting live prefix edges only,

T <= XY+L_A+L_B, T-RS <= D_A+D_B,
D_A=L_A-delta(Y+gamma/2), D_B=L_B-gamma(X+delta/2).

All of this is true even if new CE edges are nontriangular. Protected A vertices have internal neighbors only in C, and no mutual edges. Consequently

L_A<=P min(e,Y), u^2<=(x-P)^2+2Pc, u^2<=x^2-P^2.

If x>=4c, x^2-u^2>=P(2x-P-2c)>=Px/2, so P<=4delta. If x<4c, P<=x and u<4c. Also P<=sqrt(2u delta)+delta. Therefore

D_A <= e u 1_{u<4c} + delta[4min(e,Y)-Y-gamma/2].                 (1)

Since Y+gamma=S, the bracket is <=(7e-S)/2 (maximize over Y at Y=e), and in particular <=7e/2. It is nonpositive for S>=7e.

The weighted missing-edge estimate from Phase XXIX is also valid for arbitrary suffixes: let W be the density of uninserted CE edges. For each protected A vertex z, let l_z be its live inactive-E neighbor mass and d_z its internal-C neighbor mass. When Y>0 set theta_z=l_z/Y, P_eff=sum(theta_z)/n, D_eff=sum(theta_z*d_z)/n. The weighted internal graph obtained by giving z weight 1-theta_z has edge density i-D_eff and vertex mass x-P_eff. Thus u^2<=(x-P_eff)^2+2D_eff. Each pair counted by l_z*d_z must be a missing CE edge, so Y D_eff<=a W. If D_A>0, P_eff>delta and u-(x-P_eff)<=2D_eff/u. It follows that

D_A<=2a W/u   for u>0.                                           (2)

If Y=0 or D_A<=0 the same upper bound is immediate. All inequalities have reflected versions. Finite diagonal corrections only weaken the capacity upper bounds.

## 2. Canonical regret and improved constants

Set K=300, tau=1/4000, S0=1/64. Define f_p(u)=u(p-u), g_p(u)=3p^2/16 on [0,3p/4] and f_p(u) thereafter. Let A_p(u)=integral_0^u(g_p-f_p)=u(4u-3p)^2/48 on the plateau, zero thereafter. The internal events trace a monotone path with event mass u du+v dv. Its canonical score S_can=integral RS(u du+v dv) is the double integral over activation pairs (u,v) of f_p(u) if the left coordinate is processed first, f_q(v) otherwise. Replacing f by g gives smoothing regret E_sm=integral A_p(u)dv+integral A_q(v)du, by integration by parts. The best g score is S_opt=double integral max(g_p,g_q), attained by descending merge of the nonincreasing g profiles, with each plateau processed as a block. That path has zero smoothing regret. Thus

S_opt-S_can=E_sm+E_sort,
F(p)=(pq)^2/2+S_opt,

where E_sort is the integral of the positive gap between the larger g and the chosen g over all misordered pairs. The canonical clique path realizes the smallest possible activated mass for each internal edge count, which justifies the full-bipartite benchmark. Split E_sort into two nonnegative parts according to which coordinate was processed first. This split is the key improvement: all three charges for D_A use only pairs with right coordinate first, and all reflected charges use only pairs with left coordinate first.

The following estimates hold for all p,q in [2/5,3/5]:

g_p(u)>=(3/40)R, g_q(v)<=q S, g_p(u)^2>=(9/100)u R^2.          (3)

For the first two, check the plateau and tail separately. For the last, on the plateau use u(p-u)^2<=4p^3/27, giving ratio >=243p/1024>=9/100; on the tail the ratio is u>=3p/4. Endpoints follow directly.

### 2a. Early surplus

The early term e u 1_{u<4c} in (1) on vertical events is paid by A_p(u)dv, since A_p(u)>=u/64 for u<4c and e v<=1/64. The reflected horizontal term is paid by A_q(v)du. These charges use at most E_sm.

For early horizontal events with S>=S0, use P<=sqrt(2u delta)+delta to obtain

D_A<=e sqrt(2u delta)-(S/2-e)delta<= e^2 u/(S-2e).

Outside u<4c, D_A<=0 here by (1). Integrating the positive bound against u du over [0,4c] costs at most C0 e^2 c^3, where

C0=64/[3(S0-2tau)]=512000/363.

For early horizontal events with S<S0, the right coordinates with S' in [S0,2S0] are already processed. They have g_q<=3/160 while g_p>=3/100, so the sorting regret per du from these pairs is >=9/51200. The early surplus density e u^2<=16tau^3 is at most one third of this. This entire charge therefore costs at most one third of the right-first sorting regret. Reflect the argument for D_B.

### 2b. Intermediate surplus

By (1), after separating the early term, the only positive left surplus outside the terminal region is <=(7/2)eR on S<7e, R>=Ke. On a horizontal event write g=g_p(u). Every right coordinate with S' in [7e,g/q] is already processed, since g/q<=q and g/(4q)>=7e by (3) and K=300. The right-first sorting regret density per du from these pairs is at least

integral_{7e}^{g/q}(g-q S') dS' >= g^2/(2q)-7eg >= g^2/(4q)
>= (3/80)u R^2 >= 3*(7/2)eR*u.

Thus this horizontal charge costs at most one third of the right-first sorting regret. For a vertical event, use unprocessed u' in [u,u+R/2]. By (3), g_p(u')>=3(p-u')/40 and g_q(v)<=21e/5. The right-first sorting regret per dv from these pairs is at least

(9/320)R^2-(21/10)eR >= 3*(7/2)eR*v,

using R>=300e and v<=3/5. This is another one-third charge. In both integrals each pair is counted at most once within that charge. Summing the early own-side sorting charge and the two intermediate charges uses at most the right-first sorting regret. The reflected three charges use at most the left-first sorting regret. Hence there is no overcharging even if the pair regions overlap within one orientation.

### 2c. Terminal surplus and missing-edge events

The left terminal region is R<Ke, S<7e; the right one is its reflection. In the left region u>=p-Ktau and 2a/u<=2p/(p-Ktau)<=5/2, so (2) gives D_A<=5W/2. This region is disjoint from u<4c. The reflected bound holds for D_B. Once either region is entered, monotonicity gives T<=RS+pe+qc<=7K tau^2+tau at every subsequent state. The total internal-event mass remaining in the left region is <=(3/5)(K+7)e, and similarly on the right. Let W_* be the missing mass at the first internal event in either terminal region (zero if none). The total terminal charges are at most

(5/2)(3/5)(K+7)(c+e)W_* <=3(K+7)tau W_* =0.23025 W_*.

Let ell=ce, h=pq-ell. At the k-th missing-edge insertion (k normalized), for a legal suffix each already inserted CE edge has an internally active C or E endpoint, since its insertion made a triangle. Thus k<=e x_C+c y_E, and the disjoint killed CB and AE prefix edges have mass >=b x_C+a y_E>=lambda k, lambda=min(a/c,b/e). Therefore T<=h-lambda k. For an arbitrary suffix use lambda=0, since T<=h always. In either case the unused nonnegative slack h-lambda k-T after entering either terminal region is at least

6/25-(7K+1)tau^2-2tau >=47/200=0.235.

All W_* remaining missing events occur after entry, and thus their total slack pays the terminal charge. This works also when W_*=0. It does not require any lower bound on c/e or on e/c.

## 3. Assemble Theorems A and B

The full-prefix score exceeds the P4 prefix score by h ell+ell^2/2. Missing-event score is at most h ell-lambda ell^2/2 minus its slack. Sections 2a–2c show that the internal-event surplus over S_opt is at most C0 c^2 e^2(c+e) plus the slack used to pay the terminal charge. Combining gives

Phi <= F(p)-(1+lambda)ell^2/2+C0 c^2 e^2(c+e).

For legal suffixes (1+lambda)ell^2=ce min(pe,qc); since 2 C0 tau^2<1/10 and min(pe,qc)>=(2/5)min(c,e), the remainder is at most one half of the leading penalty. This proves A. For arbitrary suffixes take lambda=0 and c,e<=sigma=1/10000. Since 1/2-2C0 sigma>1/5, this proves B.

Finite-to-continuous passage: use normalized integer counts, each event has mass 1/n^2, and right-endpoint u,v coordinates. Internal path ends at sqrt(p^2-p/n), sqrt(q^2-q/n), and extending it to (p,q) changes event mass by O(1/n). The maximal coordinate increment is <=sqrt(2)/n. The canonical integrals and polynomial envelope bounds differ from discrete sums by o(1), uniformly in the order for fixed limiting positive masses: each coordinate crosses each fixed threshold at most once. Terminal charges are bounded directly by the remaining event count and W_* (the event-width bound incurs at most O(1/n^2)). The prefix and missing-event sums have their usual O(1/n^2) rounding errors for fixed masses. All numerical constants have slack; the estimates extend to limiting boundary values of the stated parameter intervals. Taking limsup proves the displayed asymptotic estimates. No claim about a finite-n gap at masses shrinking with n is made.

## 4. General normal-form rank bound (any triangle-free H)

Fix a graph G at a state after a legal suffix of H. For delta>0 call an edge heavy if it has >delta*n common neighbors, light otherwise. There is a sample S of O(log(n)/delta) vertices hitting the common-neighbor set of every heavy edge (random sample and union bound). Project the triangle-boundary vectors onto the coordinates of edges not incident to S. For every heavy edge outside S, choose a triangle with third vertex in S. Its projected boundary is a nonzero unit vector at that heavy edge. These vectors are independent over every field.

Now, for each light suffix edge outside S, use a triangle witnessing that edge's insertion. After discarding the heavy coordinates, its projected boundary has a nonzero entry at that edge, and any other light suffix entries belong to strictly earlier insertions. Ordering the light suffix coordinates chronologically gives a triangular pivot system, independent of the heavy unit vectors. Therefore rank(partial_2)>=#heavy edges outside S + #light suffix edges outside S. As beta_1<=|E(G)|-rank(partial_2),

beta_1(G)<=|L_H(G)|+O(n log(n)/delta),                           (4)

where L_H(G) is the set of light edges belonging to H. This strengthens the light-edge estimate of Phase VI by excluding all suffix edges from the main term. It does not require H to be a blow-up. Signs of triangle boundaries do not affect the nonzero pivots, so the proof is field independent.

## 5. Prefix-preserving cleaning for a fixed blow-up

Let H be the complete blow-up of a triangle-free base on r classes, with r fixed. We show that for any eta>0, taking delta sufficiently small and then n sufficiently large, one can delete only suffix edges D, |D|<=eta n^2, so that all but eta n^2 light prefix edges are nontriangular in G-D.

First remove triangles with two prefix edges. For each vertex u and class k, if there exists a light prefix edge uv such that the class of v is adjacent in the base to class k, delete all G edges from u to class k. They are suffix edges, because the base is triangle-free (including the case k is u's class). Each such edge has its other endpoint a common neighbor of u and v, so there are at most delta*n of them. At most r*n pairs (u,k) are triggered, hence the cost is <=r delta n^2. Every triangle with a light prefix edge and one other prefix edge is destroyed by this rule.

For triangles with exactly one prefix edge, construct a tripartite auxiliary graph with three copies of V(G). Between parts 1 and 2 put both orientations of the light prefix edges; between parts 1 and 3 and between parts 2 and 3 put both orientations of the suffix edges. There are at most 2|L_H| delta*n <=delta n^3 triangles. Apply the ordinary triangle removal lemma (with the parameter scaled for 3n vertices). Delete at most eta*n^2/2 auxiliary edges by choosing delta sufficiently small. Deletions on the first leg mark the corresponding light prefix edges as exceptions, but do NOT delete them in G. Deletions on the other legs delete their underlying suffix edges in G. Any triangle with an unmarked light prefix edge and two suffix edges is now destroyed. There cannot be a triangle with three prefix edges. With r delta<=eta/2 the claimed budgets follow. This is uniform in the class sizes and uses the published triangle removal lemma; no algorithmic quantitative bound on delta is claimed.

## 6. Optimized homological transfer (Theorem C)

Take an optimal legal Betti suffix and partition it into K intervals of length at most ceil(binomial(n,2)/K). At each right endpoint j apply (4) and section 5. The union D of all suffix deletion sets has size <=K eta n^2. Reorder the suffix by moving D to its end, preserving relative order within each group and leaving H untouched. At each retained original index i in an interval ending at j, all light prefix edges of the endpoint j except the at most eta n^2 marked exceptions are present and nontriangular in the new state: that state contains H and is a subgraph of G_j-D. Consequently its prefix-only score is >= beta_1(G_j)-eta n^2-O(n log(n)/delta). This uses the fact that all prefix edges are already present, so no extra missing-edge correction is needed for earlier times.

The original legal suffix Betti sequence is nonincreasing: a triangle-creating insertion induces a surjection on H_1, since any cycle using the new edge can be modified by a triangle boundary to avoid it. Its total variation is <=n^2. Thus approximating its sum by right endpoint values costs O(n^4/K). Dropping the |D| original indices costs O(K eta n^4), and appending the deleted edges gives nonnegative prefix-only score. During the triangle-free prefix, Betti and edge count differ by at most n per state, hence O(n^3) total. It follows that

Q_H^arb >= M_H^leg - O(n^4/K) - O(K eta n^4) - O(n^3 log(n)/delta).

Fix K, then eta and its delta, let n tend to infinity, then eta to zero, then K to infinity. This proves the first assertion uniformly in the field and class sizes. If H is maximal triangle-free, all missing edges already have a common neighbor in H, so the reordered suffix remains legal and Q_H^arb=Q_H^leg. Conversely beta_1>=T-n, because the cycle space of nontriangular edges injects into H_1 (no triangle boundary uses such an edge). Thus M_H^leg>=Q_H^leg-O(n^3). This proves the equivalence. Every positive-class C5 blow-up is maximal triangle-free: each internal or distance-two missing edge has a common prefix neighbor. This need not hold for P4; hence the arbitrary-prefix-only estimate B, rather than the legal estimate A, is needed for its Betti upper bound.

## 7. Genuine C5 wedge (Corollary D)

Use the disjoint successful pair convention of Phase XII, differing from Q by O(n^3). Delete the class D of mass d. Restriction preserves every successful disjoint pair with all four endpoints outside D, and the remaining prefix is P4. Its restricted suffix may not be legal, which is why Theorem B is essential. On four vertices there are at most three disjoint unordered edge pairs. Hence the normalized C5 score is bounded above by

(1-d)^4 Phi_arb(a',b',c',0,e') + [1-(1-d)^4]/8.

Using Theorem B, F(p')<=B, and (1-d)^4 c'^2 e'^2=c^2 e^2 gives

Phi_C5 <= B - c^2 e^2/5 + d/2.

For d<(2/5)c^2e^2 the right side is strictly below B. By Theorem C this also excludes the corresponding C5 Betti optimization. The argument uses fixed positive limiting masses, not an assertion of uniform strict gap when they tend to zero. This wedge is extremely narrow; it does not handle d comparable to c or e. The Phase XI equal-C5 exclusion and any other valid C5 prefix-only upper bounds now transfer to optimized Betti as well.

## 8. Reproduction and limitations

Run `python verify.py`. It checks 19 rational constant inequalities, and tests the projected boundary rank and two-prefix cleaning rules on random legal complete suffixes of P4, C5, K2 and C7 blow-ups, with three common-neighbor thresholds. GF(2) rank computations use exact integer bitsets. `results.csv` and `verification.txt` are actual outputs. The tests do not prove the triangle removal lemma or the continuous estimates. The latter are mathematical arguments above. No external review, Lean certification, GitHub update, or improvement of the unrestricted global numerical upper bound. No full weight-space P4/C5 exclusion. The radius improvement and the homological transfer are separate from the unreviewed earlier isolate-repair claims. The new P4 Betti gap is quartic, not a claimed cubic coefficient for Betti. The triangle-removal step is nonquantitative in n.
