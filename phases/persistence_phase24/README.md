# Phases XXIV–XXVI: mixed-side cubic stability for the missing rectangle

Research draft. This is a proof for the triangle-lifetime objective Q with a specified P4 normal-form prefix, NOT an unrestricted theorem for first-Betti total persistence or all triangle-free prefixes. No external or formal review. The proof below is independent of the earlier isolate-repair and mixed-class perturbation arguments. The numerical optimal ratio is inherited from Phase V; the constructive lower bound is independently restated below.

## Theorem
Let p+q=1, 2/5 <= p,q <= 3/5, and let 0<c,e<=t. Set a=p-c, b=q-e. On n vertices consider the triangle-free prefix H=K_{pn,qn} minus C x E, with class sizes asymptotically a,b,c,e. Every suffix edge must immediately create a triangle. Write Phi for the limsup of the maximum normalized sum of nontriangular edge counts over these filtrations (the bounds hold without assuming the existence of a limit). Let F(p) denote the limiting optimum when the prefix is the full K_{p,q}. For all sufficiently small t, uniformly in the stated masses,

Phi(a,b,c,0,e) <= F(p) - (ce/2) min(pe,qc) + C1 ce(c^2+e^2),   (1)

where C1=20K(K+12)+64/3, K=65536. In particular the remainder is O(t^4).

In particular for p=alpha<q=1-alpha, c=e=t, where alpha is the maximizing bipartition ratio from Phase V and B=F(alpha),

B - alpha*t^3/2 - t^4/6 <= Phi(alpha-t,1-alpha-t,t,0,t) <= B-alpha*t^3/2+O(t^4).  (2)

Thus lim_(t->0+) (B-Phi)/t^3 = alpha/2. This holds for arbitrary legal mixed-side suffixes. The coefficient does not require that all missing rectangle edges be inserted early or that either side be processed first. It gives strict local exclusion on this symmetric path for sufficiently small t. It does not exclude every P4 perturbation with highly unequal c,e, nor all C5 expansions.

## 1. Canonical activation and protected vertices
Normalize counts by n or n^2 as appropriate. Let i,j be internal edge densities in the left/right parts, and define u=sqrt(2i), v=sqrt(2j), R=p-u, S=q-v. Let x,y be actual fractions of internally activated vertices (incident to at least one within-part edge), delta=x-u >=0, gamma=y-v >=0, X=p-x=R-delta, Y=q-y=S-gamma. Denote by P the fraction of active A vertices having no internal neighbor in A, and by Q the corresponding fraction of active B vertices having no internal neighbor in B. These are protected large-class vertices. The only old edges that can be alive despite an internally active endpoint are AE with protected A endpoint and inactive E endpoint, or CB with protected B endpoint and inactive C endpoint. AB needs both endpoints inactive. Indeed an active E endpoint has a within-right neighbor and both share every A vertex; the reflected statement holds for C. Therefore the live density T at every internal-edge event obeys

T <= XY + P min(t,Y) + Q min(t,X).   (3)

The same bound holds after rectangle completion. Edges of the suffix are immediately triangular and never become nontriangular. The capacity of the left internal graph obeys u^2 <= (x-P)^2+2Pt: protected vertices have no edges among themselves and only have neighbors in C (mass <=t), and the remaining active vertices support at most (x-P)^2/2 edge density. Likewise v^2 <= (y-Q)^2+2Qt. These inequalities are exact (with binomial terms relaxed) for normalized finite counts.

If x>=4t, x^2-u^2 >= P(2x-P-2t)>=Px/2, so P<=4delta. If x<4t, P<=x=u+delta. Thus

P <= 4delta + u 1_{u<4t}.   (4)

For u>=p/2, if P>delta then P-delta=u-(x-P)<=2Pt/u<=10tP. For t<=1/20, P<=delta/(1-10t)<= (1+20t)delta. The same statements hold on the right.

Subtract the canonical live density RS from (3), using RS-XY=delta Y+gamma X+delta gamma. Split the last term equally. Define D_L=P min(t,Y)-delta(Y+gamma/2), D_R=Q min(t,X)-gamma(X+delta/2). Then T-RS<=D_L+D_R.

Choose L=1024, K=65536, t<=1/(100K). Equation (4) gives D_L<=t*u*1_{u<4t} + delta[4min(t,Y)-Y-gamma/2]. If S>=12t, either Y>=4t or gamma>=8t, and the bracket is nonpositive. If S<12t and R>=Kt, the bracket contribution is at most 4tR. If S<12t and R<Kt, then u>=p/2, so the improved protected estimate gives D_L<=20t^2 delta<=20t^2 R. Hence the following nonnegative envelope is valid everywhere:

D_L <= t*u*1_{u<4t} + 4tR*1_{S<12t,R>=Kt} +20t^2 R*1_{S<12t,R<Kt}.  (5)

D_R satisfies the reflected bound. No assumptions on the order of internal edges, or on the actual time of rectangle completion, occur here.

## 2. Continuous canonical regret decomposition
The order of internal events traces a monotone curve (u,v) from (0,0) to (p,q); each horizontal or vertical increment has event mass u du or v dv, respectively. Let f_p(u)=u(p-u), and set g_p(u)=3p^2/16 for 0<=u<=3p/4, and g_p(u)=f_p(u) thereafter. Let A_p(u)=integral_0^u (g_p-f_p). On the initial interval A_p(u)=u(4u-3p)^2/48, and thereafter it is zero. In particular A_p>=0 and A_p(0)=A_p(p)=0.

The canonical suffix score S_can is integral RS (u du+v dv). Equivalently, each pair (u,v) in the rectangle contributes f_p(u) if the left activation u precedes the right activation v, otherwise f_q(v). Ties on a curve have zero planar measure. Replacing f by g increases this score by

E_sm = integral A_p(u) dv + integral A_q(v) du >=0,   (6)

by integration by parts along the monotone path. The smoothed score is at most S_opt=integral_0^p integral_0^q max(g_p(u),g_q(v)) dv du. The nonnegative difference E_sort is the integral over pairs of the excess of the larger score over the chosen score. It vanishes for descending merge of the nonincreasing g profiles, treating each plateau as a whole. Thus

S_opt-S_can=E_sm+E_sort.  (7)

The continuous full-prefix optimum is F(p)=(pq)^2/2+S_opt. This follows also directly for Q: at fixed i,j the canonical clique expansion minimizes the number of activated vertices, giving maximal possible live count, and the plateau merge realizes the optimum asymptotically. The original Phase V Betti benchmark has this same limit since on the complete-bipartite clique expansion their state scores differ by O(n).

## 3. Paying for the early and late surplus
Integrate (5) and its reflection with respect to internal-event mass u du+v dv.

Early terms. For u<4t, A_p(u)>=u/64, since g_p-f_p>=1/64 there for the stated p and t. The cross-event term t*u*v dv is at most A_p(u) dv (v<=1 and t<=1/64). Its reflected counterpart is at most A_q(v) du. Together they cost at most E_sm. The own-side early terms integrate to at most 2t integral_0^(4t) u^2 du = (128/3)t^4.

Late terms. For every u, g_p(u)>=R/16 (on the plateau use p>=2/5; on the tail use u>=3p/4). On the terminal tail, g_q(v')<=q-v'. Consider the left surplus 4tR with S<12t and R>=Kt.

* On horizontal path segments, for each u the right coordinates v' in [q-Lt,q-12t] are already processed. Since g_p(u)>=R/16 and g_q(v')<=Lt<=R/32, every such pair incurs sorting regret >=R/32. Integrate over the interval: regret density per du >=(L-12)tR/32 >=16tR. This pays at least four times the left surplus density 4tR*u du (u<=1).
* On vertical segments, for each v the left coordinates u' in [u,u+R/2] are still unprocessed. They have g_p(u')>=R/32, whereas g_q(v)<=12t<=R/64. Sorting regret density per dv is at least R^2/128 >=16tR, again at least four times the corresponding surplus 4tR*v dv.

For each of these two bounds, pairs indexed by distinct values of the integration coordinate do not overlap; each integrated charge is at most E_sort/4. Repeat for the reflected surplus (two more charges). We do not assume the four pair sets are disjoint: summing four bounds each <=E_sort/4 is enough. Thus all late terms with R>=Kt or S>=Kt cost at most E_sort.

Terminal terms. The remaining left term is bounded by 20Kt^3 and supported in R<Kt, S<12t. On a monotone path in this rectangle the total du+dv is at most (K+12)t; internal-event mass is no larger. The reflected rectangle has the same bound. The sum is <=40K(K+12)t^4.

Equations (5)–(7) yield the uniform inequality

integral T (u du+v dv) <= S_opt + C0 t^4,
C0 = 40K(K+12)+128/3.   (8)

Here the use of T in the integral means the pointwise envelope (3) along actual states; it is enough to integrate its upper bound. This is the essential mixed-side theorem. The constants are deliberately loose. The proof does not require the path to be near-optimal in advance: any excess above the canonical path is charged against the exact regret of that path.

## 4. Discrete-to-continuous step
At finite n the normalized edge-event mass is 1/n^2, and the right-endpoint canonical coordinates u,v are sqrt(2i_count)/n and sqrt(2j_count)/n. The finite capacities used in section 1 hold exactly. Take p_n,q_n,c_n,e_n as normalized integer masses and t_n=max(c_n,e_n); extend the canonical monotone staircase from its endpoint sqrt(p_n^2-p_n/n), sqrt(q_n^2-q_n/n) to (p_n,q_n). The added path has event mass O(1/n). The right-endpoint sum of RS and each envelope term in (5), on the original staircase, converges to its corresponding path integral uniformly over all event orders for fixed masses: the maximal coordinate increment is <=sqrt(2)/n, the envelopes are polynomial and Lipschitz on each of finitely many regions delimited by fixed coordinate thresholds; each threshold in a moving coordinate can be crossed only once, causing O(1/n) total error. A constant coordinate has the same indicator value along a segment and at its endpoint. This gives a uniform o(1) error even when the path itself depends on n. The nonnegative envelope may be integrated over the extended staircase as an upper bound. The canonical score on the added staircase differs by O(1/n). The sorting and smoothing arguments apply to this extended path exactly. Consequently (8) bounds the limsup of the normalized sum over all internal events, with no assertion about convergence of the actual activation profiles. If the target weights are on the endpoints p=2/5 or 3/5 one may use rounding staying in this interval; alternatively slightly relax the fixed p-range and adjust constants. The symmetric path at alpha is strictly interior.

## 5. Missing-rectangle event penalty
Let h=pq-ce, ell=ce in normalized masses. At the kth missing-edge insertion in a finite graph, each inserted missing edge has an internally activated C or E endpoint (it immediately creates a triangle through a within-side neighbor). If x_C,y_E are the active small-class counts, then k<=e_count*x_C+c_count*y_E. The original C-B and A-E edges already killed by these activations are disjoint and number at least b_count*x_C+a_count*y_E >= lambda*k, where lambda=min(a_count/c_count,b_count/e_count). Thus the sum over missing events is at most h_count*ell_count-lambda*ell_count(ell_count+1)/2. The complete-prefix advantage over the shorter H prefix is h_count*ell_count+ell_count(ell_count+1)/2. On dividing by n^4, their difference is (1+lambda)ell^2/2=(ce/2)min(pe,qc), with lambda interpreted for the limiting masses. Combine with (8) to prove (1). This calculation applies even when missing events occur arbitrarily late or mix with both sides.

## 6. Matching lower construction and consequence
For p<q the optimal full bipartite suffix begins with the larger side's plateau (length 3q/4 in activation coordinate), since its plateau score is strictly higher. For e<3q/4 choose the first vertex of the right clique in B and the next e*n vertices in E. Instead of inserting the missing rectangle before the suffix, insert each E column immediately after its anchor edge is added. All those missing edges now create triangles through the anchor; the right internal edges create triangles through A. After all E columns are processed the two graphs coincide, and finish in the common optimal order.

In integer class sizes the exact loss of this construction compared to the full K prefix and canonical suffix is
ell_count(ell_count+1)/2 + c_count*e_count*p_count + c_count*a_count*e_count(e_count+1)/2 + c_count*binom(e_count+1,3) - c_count(c_count+1)/2.
This is Phase XVIII's identity (reproduced using its direct verifier in this package). Alternatively the limiting loss follows from prefix loss pq*ce-(ce)^2/2, delayed column contribution integral_0^e c[pq-ce-a*j] dj = c e(pq-ce)-ca e^2/2 (anchor contributes o(1)), and internal-event loss integral_0^e c(e-j)j dj=ce^3/6. Combining these gives ce^2(p/2+e/6). It provides the lower side of (2) for p=alpha, c=e=t. Use the upper (1) and divide the two bounds by t^3. The cubic coefficient alpha/2 follows by squeezing. In particular the surplus of mixed-side over the one-sided optimal value is O(t^4) (a one-sided construction achieves the displayed lower bound). More generally if c and e have comparable positive sizes (both >=kappa*t for fixed kappa>0), the cubic negative term in (1) dominates the fourth-order remainder uniformly for sufficiently small t, so such P4 perturbations near the optimal bipartition are strictly suboptimal. Section 7 improves this to all perturbations for which min(c,e) is large relative to max(c,e)^2. No exclusion follows for completely arbitrary weight ratios.

## 7. Asymmetric remainder and additional exclusion region
The proof also gives a sharper, factorized error term without changing the constants. In section 1 use c instead of t in the left capacity u^2<=(x-P)^2+2Pc, so P<=4delta+u 1_{u<4c}, and P<=(1+20c)delta for u>=p/2. In the surplus D_L use min(e,Y) in place of min(t,Y). Its upper envelope becomes

D_L <= e*u*1_{u<4c} + 4eR*1_{S<12e,R>=Ke} +20ce R*1_{S<12e,R<Ke}.

The reflected envelope interchanges c,e. The own-side early integral is <=(64/3)e c^3, and the cross-event term e*u*v dv is paid by the same smoothing regret, since c,e<=t. The late sorting charge uses e instead of t in both pair-box arguments; all constant inequalities remain unchanged. The terminal bound for D_L is 20K(K+12)c e^3. Reflect to get the total remainder C1 ce(c^2+e^2) with C1=20K(K+12)+64/3. The same finite-to-continuum argument applies. This proves the sharpened version (1) stated in the theorem.

For any fixed kappa>0, if c,e are comparable (min(c,e)>=kappa*max(c,e)), the negative cubic penalty dominates this remainder for sufficiently small t. In fact it suffices to assume min(c,e)/(max(c,e)^2) tends to infinity, since min(pe,qc)>=(2/5)min(c,e). The explicit sufficient condition min(c,e)>5 C1(c^2+e^2) guarantees Phi<F(p)<=B, provided p lies in the stated interval and max(c,e)<=1/(100K). The constants are crude, so this is an asymptotic theorem, not a useful broad numerical exclusion threshold.

For fixed p<q and a ray c=s*t, e=r*t with fixed s,r>0 and p*r<=q*s, the anchor lower bound matches the cubic upper bound. The coefficient of F(p)-Phi divided by t^3 is exactly p*s*r^2/2, independent of whether the suffix mixes sides. If p*r>q*s, the two bounds do not necessarily match; one cannot claim the same exact coefficient there.

## 8. Verification and limits
`verify.py` checks exact rational inequalities for the constants, sample activation profiles and exact polynomial integrals on rational staircases (not a substitute for the proof). `anchor_verify.py` is the previously used Phase XVIII direct edgewise verifier, rerun here; the resulting CSV uses a finite shared completion, not an asserted optimal finite suffix. The new theorem concerns Q under a designated normal-form P4 prefix, not all graph sequences and not exact Betti values. Prior global asymptotic equivalence for unrestricted maxima does not by itself imply equivalence for every fixed prefix. No new global bound, external review, Lean formalization, novelty claim or GitHub modification.
