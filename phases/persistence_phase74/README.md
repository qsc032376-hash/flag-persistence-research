# LXI–LXX continuation: late mixed-isolate repair and second-order bookkeeping

Research draft. The unrestricted symmetric C5 negative quadratic term is **not proved**. This round proves a late-phase bound for the old-core isolate comparison and, using the earlier checkpoint and early-phase lemmas, improves the unrestricted upper remainder to O(t^2). The two-small-endpoint term is still not sharp enough to determine its sign. Dependencies: Phase V bipartite optimum and Phase XVII curvature bound; Phase 71–72 near-extremizer checkpoint; Phase 73 canonicalization, replication and early-phase lemma. All lifecycle scores count old edges after insertion; disjoint-pair scores differ by O(n^3). No external review, Lean verification or GitHub update.

## 1. Late-phase finite estimate

Let K_{p,q} be the old core, r replicated isolates, m=p+q. Use the canonical clique-block path and early connection counts of Phase 73. Assume p/q in [.74,.78], K=floor(2q/3)-O(1), r< K, and the late interval starts at B rank K with P>=Q, where P=p-x, Q=q-y are the untouched counts. Let a=u-x,b=v-y be the connected untouched counts. At a core step, the potential difference relative to pure A-first is r(a+b-P) times the baseline live drop. The actual isolate-insertion scores are at most their potential scores; subtract the old-core losses at core events. Split a simultaneous first activation into virtual ranks 1 and 2 with weights 0 and 1. No connections between these ranks; the potential splitting error is O(rm), and the core-event loss is exact. Subsequent activation rank i has weight i-1.

Call an A step bad if its post-step P<Q, and a B step bad if its pre-step P<Q. All other steps have pre-step P>=Q. On a good step b<=Q<=P, and P(a+b-P)<=ab because (P-a)(P-b)>=0. If a+b-P is positive, the A drop Q is also at most P; if nonpositive its gain is nonpositive. Thus the positive potential difference at a good step is at most r ab, with pre-step counts. A bad step has positive potential difference at most r Q^2, using pre-step Q. Each bad B step can be matched injectively to a preceding bad A step with no smaller Q: track the positive integer gap (Q-P)_+, which increases by one at bad A steps and decreases by one at bad B steps, starting at zero. Write S_A=sum Q^2 over bad A steps. The bad-step gain is at most 2r S_A.

For the good-step gain minus ALL late core-event losses, allocate r per pre-step overlapping connected untouched pair and subtract the block length per post-step overlapping pair. It is safe to allocate r even at bad steps in this particular majorant. Each pair has a contiguous overlap interval, ending at the first endpoint activation. Its terminal step contributes at most r, for total at most rpq. On nonterminal steps its debt increments are r-(i-1) for A rank i and at most r-K for B steps. Set

    S=r(r+1)/2, H=ceil(S/(K-r)).

The total positive debt from short A ranks i<=r is at most S per pair. Pairs whose A endpoint has activation rank <=2r+1 number at most (2r+1)q. For any other pair, if its overlap includes a short A step and persists through A rank 2r+1, the negative A increments from ranks r+1..2r+1 cancel the entire possible S. If its nonterminal net debt is positive, it must therefore end at a B activation before A rank 2r+1. It cannot survive H or more B steps during the overlap, since each costs at least K-r. At each short A step, the B endpoint of such a pair is among the next H+1 B activations. There are at most r short A steps and p A endpoints. Charging r per such occurrence gives

    E = rpq + (2r+1)q S + r^2 p(H+1).

Consequently the late potential difference minus late core-event loss is at most

    E + 2r S_A + O(rm).                                     (1)

For r/m=O(t), K/m bounded below, E/m^4=O(t^3+t^4)+o_n(1). This proof does not require the unproved uniform mixed-safe finite gap conjecture from Phase 73. It also does not claim a bound on mixed advantage for every fixed core order: the bad-region term is essential.

## 2. Pay the bad-region term with smoothed inversions

Compare the pure A-first schedule to a spanning K_{p,q+r} order. Move the r*p isolate-A connections into the prefix, start the B-side clique with all r clones, then extend that clique by the original B vertices in their canonical order. Keep the A blocks in their relative positions. The first original B block activates two B vertices; in the extended clique it is replaced by two successive single-vertex blocks (the old BB edge is in the second). This is a canonical block order on the extended graph. For r>=2 the clone clique makes all clone-A edges triangular before the old-core blocks, and the extended order scores at least the pure A-first old-core score, with the extra margin proved in Section 3. Let I_ext be the smoothed inversion sum of this extended order, using Phase 71 notation.

At a bad A block the post A untouched count is less than Q<=q/3+O(1). For large q the virtual first A rank cannot be bad (p/q>=.74). Write the continuous smoothed profile in remaining-count coordinates as H_s(z)=3s^2/16 for z>=s/4, and (s-z)z otherwise. The discrete g_s differs from H_s by O(m+r) uniformly. Since Q<=p/2+O(1), the A block score is at most (p-Q)Q+O(m+r). At least Q/10-O(1) remaining B blocks have post untouched count z in [.9Q,Q]. Their extended smoothed score is at least H_q(z)-O(m+r), since H_s(z) increases with s for fixed z. If Q<=q/4, H_q(z)>=(.9)(q-Q)Q, giving a gap >=.12qQ. If q/4<=Q<=q/3, H_q(z)>= (9/16)qQ, while (p-Q)Q<=.53qQ. Hence the gap is at least .0325qQ. The O(1) endpoint shifts cost only O(m+r) in these estimates. Each of the selected pairs is an inversion of the extended block order. Summing over distinct A blocks yields the conservative inequality

    I_ext >= (q/500) S_A - O((m+r)^3).                      (2)

This follows from .03*.1=.003>.002; the rounding errors per A block are O((m+r)^2). Combining (1) and (2), the late advantage is at most E+(1000r/q) I_ext+O((m+r)^3) for r/q bounded. The extended canonical score is at most its bipartite optimum minus I_ext+O((m+r)^3), by the Phase 71 smoothing inequality. Thus if 1000r/q<=1, the inversion loss pays the bad-region term in full. This is an asymptotic small-t condition, not a claim for every r. It is important that the comparison is to an optimized bipartite benchmark, not to a fixed core order.

## 3. Combined early and late isolate theorem, including quadratic margin

Let J_0 be the old-core score (including its original prefix), omitting isolate-isolate insertion events. The canonicalization and clone averaging in Phase 73 apply with the core path fixed after canonicalization. The early potential-minus-loss estimate from that phase is

    E_early <= 3rm^2 X + r(p-X)[(2r+2)(2r+3)/2+q],

where X is the A active count at B rank K, under the two explicit inequalities in that phase. They hold for p/q near alpha/(1-alpha), sufficiently small r/q, and X/m=o(t). At the same checkpoint P>=Q. The sum of early and late potential differences bounds the actual mixed score minus the pure A-first old-core score, because the telescoping potential formula counts all early connections and the ignored isolate-insertion losses are nonnegative. The interval split introduces at most O((m+r)^3) rounding errors.

The extended bipartite prefix adds rp edges. Relative to the old-core prefix plus the rp initial isolate-A insertions, its prefix score increases by (rp)(rp+1)/2. Its initial clone clique adds at least pq*binom(r,2) old-core score (none of the old core edges die there). The remaining extended blocks score at least the pure A-first core and isolate-B insertion scores: for ordinary B activations there are r additional internal edges to the clone clique, and for the first two B vertices the first one can be activated earlier, giving a no-smaller live count. A blocks are unchanged. The comparison counts all old-core scores and possibly additional live clone-A edges. Therefore the extended canonical score is at least

    J_safe,0 + (rp)(rp+1)/2 + pq*binom(r,2).

Combining the two intervals and paying the inversion term gives

    J_0 <= Q_opt(p,q+r) - (rp)(rp+1)/2 - pq*binom(r,2)
           + E_early + E + O((m+r)^3).                       (3)

For the symmetric C5 near-extremizer, use p/n->alpha-t, q/n->1-alpha-2t, r/n->3t. The Phase 72 checkpoint gives X/n=O(t^(4/3) log(1/t)^(1/3))=o(t) for any family scoring B-O(t^2). The Phase 73 canonicalization preserves this bound at B rank K=floor(2q/3)-O(1). For sufficiently small fixed t and n large the hypotheses of (3) hold. Taking n->infinity then t->0 gives E_early+E=o(t^2 n^4) in the iterated-limit sense. Thus the **late mixed-isolate comparison is resolved at quadratic scale for this near-extremizer application**. The full C5 score is not J_0.

## 4. Exact two-small-endpoint bookkeeping

Use p=|A|,q=|B|,c=|C|,d=|D|,e=|E|,r=c+d+e,m=p+q,h=pq. Let S2 count successful disjoint edge pairs with exactly two endpoints in C,D,E. In the triangle-free prefix its contribution is exactly

    S2_prefix = binom(c,2)q(q-1) + binom(e,2)p(p-1)
                + ce pq + pq(cd+de).                        (4)

Indeed the two prefix edges are either two CB/EA edges, or AB and CD/DE. A general upper bound counts all matchings with at least one prefix edge (necessary for a successful pair, since every suffix edge is triangular at insertion). For a pair of small vertices z,z', let d_z,d_z' be their prefix degrees into the core (q for C, zero for D, p for E), and I their number of common prefix core neighbors. The number of two small-core matchings with at least one prefix edge is

    (d_z+d_z')(m-1)-d_z d_z'+I.

For a small-small/core-core matching the total bound is binom(r,2)pq+(cd+de)[binom(p,2)+binom(q,2)]. Adding these counts yields an exact combinatorial upper bound, independent of order. In the symmetric limit, using p/n->alpha-t, q/n->1-alpha-2t and c=d=e~tn, it gives

    S2/n^4 <= [2.5(p/n+q/n)^2+4.5(p/n)(q/n)+(p/n)^2+(q/n)^2]t^2+o_n(1).

Pairs with >=3 small endpoints contribute O(t^3 n^4). The prefix formula has leading coefficient 1/2+2alpha(1-alpha). The upper coefficient at t=0 is 3.5+2.5alpha(1-alpha), about 4.114. This is sharper than the previous bound 27/4 on all >=2-small pairs but not sharp enough.

## 5. Improved unrestricted C5 upper bound

For a near-extremizing symmetric family, clone each individual small vertex to r copies as in Phase 71, averaging the zero- and one-small successful pairs. For C clones the spanning bipartite comparison has sides p+r,q; subtract at least binom(r,2)q(q-1) successful pairs with two clone endpoints (prefix alone). For E clones use p,q+r and subtract binom(r,2)p(p-1). For D clones use (3), omitting isolate-isolate events since these cannot correspond to zero- or one-small pairs. The clone projection preserves the zero- and one-small pair counts. Taking the large-n limit, averaging with weights 1/3, and writing a=alpha,b=1-alpha gives

    Phi(t) <= [F(a+2t)+2F(a-t)]/3
              - (3/2)(a^2+b^2+a)t^2 + S2/n^4 + o(t^2),      (5)

where S2/n^4 denotes the limiting upper contribution along the selected family. The O(t^3) terms and finite O(n^3) errors are included in the iterated-limit remainder. This formula is an upper bound for near-extremizing sequences, not an equality. Such sequences suffice for the optimum because Phase XXXIV gives a lower construction B-O(t^2); if a sequence has a larger deficit it cannot maximize. Inserting the general matching upper yields

    Phi(t) <= B + [2+(11/2)ab-(3/2)a]t^2 + o(t^2).

Using the earlier Phase XVII certified curvature F''<=-9/20 near alpha, the averaged F term is <=B-(9/20)t^2, since the shifts are 2t,-t,-t. Hence

    Phi(t) <= B + [2+(11/2)ab-(3/2)a-9/20]t^2+o(t^2)
           <= B+2.26 t^2+o(t^2).                            (6)

The last inequality follows from the rational bracket .432<a<.433 (the quadratic is decreasing on this bracket, so evaluate at .432). The existing construction gives Phi(t)>=B-a^2 t^2-O(t^3). This is a genuine improvement from the prior unrestricted O(t^(4/3)log^(1/3)) upper remainder to O(t^2), conditional on the stated prior draft dependencies. It does not prove the sign.

### Why just bounding S2 by the margin in (5) cannot close the proof

With the certified curvature, the negative margin in (5) is M=(3/2)(a^2+b^2+a)+9/20, approximately 1.86251. The early-block construction of Phase XXXIV itself has a larger two-small contribution. To see this, use CE then rowwise AD then DD,EE, followed by the optimal K_{a,b} larger-side plateau with D+E first and C last on the smaller side. The prefix gives coefficient 1/2+2ab. The CE,DD,EE events paired with AB give 2ab; AD paired with CB gives ab, and AD paired with surviving AE gives a^2/2. During the first larger-side plateau, B vertices are connected to D+E before the remaining clique edges, while all other untouched B vertices still have their CB edges live. The 2tn connections per B vertex, each scoring at least c times the remaining B count, give coefficient (15/16)b^2, by integrating from 0 to 3b/4. All counts here are disjoint up to O(n^3), and the plateau length shifts by O(tn), changing only O(t^3 n^4). Therefore this construction has

    liminf S2/(t^2 n^4) >= 1/2+5ab+a^2/2+(15/16)b^2 > 2.1.

The strict inequality follows by rational bounds on a,b. Thus a universal bound S2<=M t^2 is false. To close the sign, one must retain more of the C/E clone comparison slack or directly compare two-small contributions with the corresponding bipartite events; the crude independent subtraction of only the clone-prefix contributions is inadequate. This is not a counterexample to the extremal conjecture or to the negative quadratic coefficient.

## 6. Executed checks

`python verify.py` checks 764 late paths including structured long A runs (per-pair debt, aggregate gain, and bad-region matching), 12,300 exact rational profile inequalities, 300 independent brute four-vertex matching enumerations, and 1,001 rational coefficient grid checks. `python construction.py` executes 12 explicit early-block constructions on 100,200,400,800 vertices with t=.01,.02,.04, scoring actual Q and S2 using incremental bitset triangle detection. These are checks, not exhaustive proofs of the asymptotic statement. See verification.txt, late_tests.csv, construction.csv and construction_log.txt. The finite tests do not certify the prior checkpoint/early lemma or the homological transfer independently. The remaining two-small comparison and negative coefficient remain OPEN; no global interval improvement.
