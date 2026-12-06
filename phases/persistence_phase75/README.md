# Phase LXXV — negative quadratic upper bound for the unrestricted symmetric C5 direction

Research draft, not independently reviewed or formally verified. This note proves a negative second-order **upper** bound, conditional on the previous-draft bipartite extremal formula and curvature bound and the cubic isolate-repair proof (Phase 74, including its canonicalization and early/late charges). It does not determine the exact second-order coefficient, give an explicit exclusion radius, cover all nonsymmetric directions, or prove the global conjecture. The transfer from lifecycle score to asymptotic H1 total persistence for a fixed positive maximal-triangle-free template is a separate Phase 30 audit dependency.

## 1. Statement and notation

Let F(x) be the limiting normalized optimum for spanning complete bipartite prefixes, alpha its smaller maximizing mass, B=F(alpha). We use 0.432<alpha<0.433 and F''<=-9/20 on [17/40,11/25] (Phases 5, 17, 71). For the cyclic five-part masses (alpha-t,1-alpha-2t,t,t,t), let Phi(t) be the limiting normalized optimum old-edge lifecycle score over all suffixes. Then

    limsup_{t->0+} (Phi(t)-B)/t^2
       <= 3 alpha - 5 alpha^2 - 9/20
       <= -1089/12500 = -0.08712.                         (T)

In particular there exists t0>0 such that Phi(t)<B for 0<t<t0. The previously proved lower construction gives liminf of the same quotient >= -alpha^2. Neither bound is asserted to be the exact coefficient.

Use A,B,C,D,E for the classes, p=|A|, q=|B|, c=|C|=|D|=|E|, r=3c, n=p+q+r. To avoid confusing the class B with the constant B, the latter is always written as the scalar in formulas. Write a=p/n, b=q/n, t=c/n when discussing integer instances. Scores count successful disjoint edge pairs: the earlier edge is a prefix edge, still nontriangular after the later insertion. For two prefix edges their pair always succeeds. This differs from inclusive lifecycle scoring by O(n^3), since intersecting pairs have at most three endpoints. Every suffix edge of the positive C5 blow-up closes a triangle immediately. A four-set has at most three successful matchings. All comparisons below preserve successful disjoint pairs, and their upper bounds may use inclusive lifecycle scores.

We prove the assertion along any diagonal t->0, n->infinity with n*t^3->infinity, class proportions approaching the indicated weights with errors o(t^2), and normalized score >= B-K*t^2 for a fixed K. This suffices for (T): if it failed, select t_j->0 and arbitrarily large n_j approximating the limiting optimum to o(t_j^2). The previous lower construction guarantees near-optimal sequences satisfy such a lower bound. For each fixed t, rounding unequal small class sizes to equal sizes by embedding into a larger blow-up changes n by o(n); the old prefix pairs survive (extra vertices have only prefix edges during the old suffix, and cannot witness a triangle on an old prefix edge). Thus exact equal small sizes cause no loss in the asymptotic upper argument. All o(1) below refer to this diagonal, with any auxiliary positive cutoff eta held fixed until the final limit.

## 2. Comparison deficits and core effective activation rigidity

Let Q0 count zero-small pairs, Q_Z1 count pairs with exactly one small vertex in Z, and Q_ZW count pairs with exactly two small vertices in the indicated classes. Split Q_EE into Q_EE^ss (the matching EE versus AB) and Q_EE^other. Use the Phase 74 comparisons:

    X_C = Q0+3 Q_C1+9 Q_CC <= U_C=Qopt(p+r,q),
    X_E = Q0+3 Q_E1+9 Q_EE <= U_E=Qopt(p,q+r),
    X_D = Q0+3 Q_D1 <= average_z J_z <= U_D+E_n,
    U_D=U_E-M, M=pr(pr+1)/2+pq*binom(r,2),
    E_n=O(r^3 n+r n^2), chosen nonnegative.                (1)

Here J_z is the inclusive old-core score obtained by retaining A,B and a single D vertex z, cloning z r times, omitting copy-copy events, and preserving the order of its incident edge blocks and core events. The C/E comparisons retain the entire corresponding class and clone each vertex three times. A successful pair with distinct original endpoints gives 3^j successful pairs when it has j cloned endpoints. Within-original-vertex copy edges are postponed. The D bound is Phase 74's cubic isolate repair theorem, valid for sufficiently small t. All comparisons have n vertices.

Since all pairs with >=2 small endpoints contribute O(t^2 n^4), the sum X_C+X_E+X_D is at least 3Q-O(t^2 n^4). The three nonnegative deficits U_C-X_C, U_E-X_E, U_D+E_n-average J_z therefore have sum O(t^2 n^4), by the near-optimal hypothesis, the uniform bipartite asymptotic bound U_C,U_E<=B n^4+O(n^3), and E_n=o(t^2 n^4). In particular each deficit is O(t^2 n^4). This also bounds the extra score of the actual E clone above X_E, and the average nonnegative individual deficit U_D+E_n-J_z. Constants in E_n may be enlarged uniformly to include the strengthened repair estimates below.

### Effective activation lemma

At any suffix state let j_A,j_B be the numbers of AA,BB insertions. Set k(j)=min{k: binom(k,2)>=j} for j>0, k(0)=0. Let X_A,X_B be the internally touched core vertex counts. Define effective counts Y_A,Y_B by also including A vertices with a C neighbor and B vertices with an E neighbor, respectively. Each effective vertex kills all incident AB prefix edges: for an internal edge use the other endpoint as witness, for AC use C's prefix adjacency to B, for BE use E's prefix adjacency to A. Thus

    T_AB <= (p-Y_A)(q-Y_B),
    Y_A>=X_A>=k(j_A), Y_B>=X_B>=k(j_B).                    (2)

The score Q0 is at least B n^4-O(t n^4), because the number of matchings with any small endpoint is O(t n^4). Retain the core side-choice order, replace the internal edges by clique expansions, and score W=(p-k(j_A))(q-k(j_B)) at core events. Its score is at most the optimal bipartite core score, <=B n^4+O(n^3). Consequently the total pointwise gap W-T_AB over core internal events is O(t n^4+n^3)=o(n^4). Packing clique blocks only improves the canonical score and preserves the order of block starts. Its smoothed inversion loss I_core is o(n^4) by Phase 71's finite sorting-regret inequality (also derived in Phase 74). The prefix scores agree up to O(n^3), which is harmless here.

We claim, uniformly at every suffix state,

    Y_A-X_A=o(n), Y_B-X_B=o(n).                            (3)

First, if both canonical remaining counts p-k(j_A),q-k(j_B) are >=epsilon*n for fixed epsilon>0, then Y_A-k(j_A)=o(n) and Y_B-k(j_B)=o(n), uniformly. Otherwise, suppose one excess is >=delta*n for fixed delta>0. The integer capacity bound k(j+L)-k(j)<=sqrt(2L)+2 follows from binom(k+d,2)>=binom(k,2)+binom(d,2). Choose L=floor(c0*n^2), with c0>0 sufficiently small depending only on epsilon,delta. There are at least L future core events (both canonical remaining counts are linear). During those events the two k counts grow by at most min(epsilon,delta)*n/2, whereas effective counts never decrease. Equation (2) gives W-T_AB>=delta*epsilon*n^2/4 at each event, contradicting the o(n^4) total gap.

Second, for every fixed epsilon>0 there is eta0>0 such that no state has one canonical remaining count <=eta0*n and the other >=epsilon*n, for all sufficiently far along the diagonal. Indeed the smoothed block profile in remaining-vertex coordinates is H_s(z)=z(s-z) for z<=s/4 and 3s^2/16 otherwise, with finite error O(n) for s=p,q. It is positive uniformly on z/n>=epsilon/2 and s/n in the fixed core-size intervals, and tends uniformly to zero as z/n->0. Choose eta0 small enough that blocks of the first side with remaining count in [eta0*n,2eta0*n] have a profile smaller by a fixed positive multiple of n^2 than blocks of the other side with remaining count in [epsilon*n/2,epsilon*n]. The former have already started, the latter have not, up to O(1) boundary blocks. They create Omega(n^4) inversions, a contradiction. This works in either direction, and applies to the original side-choice sequence because packing preserves block starts.

Combining these facts, if X_A leaves >=epsilon*n untouched vertices, its canonical remaining count is at least epsilon*n and the other canonical remaining count is bounded below by eta0*n. Hence Y_A-X_A<=Y_A-k(j_A)=o(n). Otherwise Y_A-X_A<=epsilon*n. Let epsilon->0; this proves (3), and likewise for B.

At any early checkpoint j_B<=floor((eta*n)^2/2), with fixed sufficiently small eta>0, the canonical A count is o(n), by the plateau inversion argument: every started A block precedes a positive fraction of B's high plateau, with a positive profile gap of order n^2. The same argument holds at the checkpoint where canonical B rank first reaches K0=floor(2q/3). At the early checkpoint both canonical remaining counts are linear, so (2) and the capacity-gap argument give Y_A=o(n), Y_B<=eta*n+o(n). In particular actual AA events up to this point are o(n^2). The packed canonical core order used for every D clone has X=o(n) A vertices activated at rank K0, since the order of core block starts is unchanged by cloning, canonicalization, and moving connections. No assumption of canonical order in the original C5 filtration has been made.

## 3. D vertices: early A connections and an early B connection

We strengthen the early part of Phase 74's isolate repair proof, keeping a strictly negative delay term. For a canonical D clone, let X be the number of A vertices internally activated by the B rank K0=floor(2q/3), p0=p-X, H=2r+2. For each of the p0 A witnesses untouched throughout this phase let k_v be the B rank at which its D connection is made, truncated at K0. Since X=o(n), p/n->alpha, q/n->1-alpha and r/n->0, the following two strict inequalities hold eventually:

    p0 - q/2 - H - 1/2 >= n/100,
    p0 - K0(2q-K0+1)/(2(K0-H)) >= n/100.                  (4)

The limiting margins are alpha-(1-alpha)/2 and alpha-2(1-alpha)/3, both >0.01 by the rational alpha bracket. The early charging proof in Phase 73/74 distributes the B-connection bonuses across A witnesses. For witness v, subtract its delay cost r*p0*k_v. When k_v+H<K0, the short endpoints have total bonus/r at most (k_v+H)(k_v+H+1)/2, so by (4) the net short bonus/r is at most H(H+1)/2-n*k_v/100. The long endpoints are paid by the same overlap-loss argument of Phase 73, leaving at most rq per witness. When k_v+H>=K0, the total bonus/r is at most K0(2q-K0+1)/2, which by (4) leaves at most -n*k_v/100 after the delay cost. The early error bound of Phase 74 thus improves by the term -(r*n/100)*sum_v k_v, with all other terms unchanged. Its late charges and absorption of the sorting regret into the enlarged bipartite deficit are unchanged. In the notation of that proof, I_ext<=Delta_K+O(n^3), and the charge coefficient 200250*r/n is eventually <1; the O(n^3) error multiplied by this coefficient is O(r n^2). We obtain

    J_can <= U_D+E_n - (r*n/100)*sum_v k_v.                (5)

Here J_can is the canonicalized score, at least J_z, and E_n may be enlarged by an absolute constant factor. This is a strict delay estimate, not just the old cubic repair bound. All terms are inclusive scores, as in Phase 74.

Fix eta in (0,0.1). Let cut 1 be the original state at BB count floor((eta*n/2)^2/2), cut 2 at BB count floor((eta*n)^2/2). Let k=k(j_B at cut 1)=eta*n/2+O(1). In canonicalization the core side-choice sequence is first retained, then trailing clique-block edges are moved earlier; no BB edge moves later relative to a D connection. Relabeling D endpoints in internal-activation order does not change the number of A/B connections at any event. Moving safe late connections to their endpoint activation can bring at most X A connections into the early phase from later times, since only those A endpoints have activated by K0. Thus if m_z A connections of the original D vertex are missing at cut 1, at least max(0,m_z-X) of the witnesses in (5) have delay rank >=k-O(1). (A connection after the original cut is after the corresponding k-rank block start before safe relocation.) Averaging (5), and using the O(t^2 n^4) average deficit in (1), yields

    average_z m_z <= X+O(t^2 n^4/(r*n*(k-O(1))))=o(n)     (6)

for fixed eta. In particular at least one D vertex has connections to p-o(n) A vertices by cut 1. Since every D-E edge is a prefix edge, all original EA edges incident to those A vertices have died by cut 1, simultaneously for every E vertex.

We also need an early B connection for almost every D vertex. Suppose z has no B connection by cut 1. After replacing/packing the core order and relabeling the D endpoints, but before safe relocation, it still has no B connection before at least k-O(1) B activations. Move the first floor(k/2) B connection blocks to their endpoint activation. This is safe: the B endpoint is internally activated, so the move cannot kill any additional old AB edge. At the new insertion times there are no premature B connections (only the previously moved safe ones), so the live count is at least (p-X)*(q-k/2-O(1)). At the old times it is at most p*(q-k+O(1)). Each r-copy block gains at least r*(p*k/2-X*q-O(n)), which is positive and of order r*n^2. There are floor(k/2)=Theta(n) such blocks, giving a total gain >=c_eta*r*n^3 for some fixed c_eta>0. All other safe moves and canonicalizations are nondecreasing. The final score is bounded by U_D+E_n by (5) (or Phase 74). Thus every such z has individual deficit at least c_eta*r*n^3. The average deficit bound in (1) implies the fraction of these z is O(t^2*n^4/(r*n^3))=O_eta(t)=o(1). Consequently all but o(c) D vertices have a B connection by cut 1. Their CD prefix edges have all died by then, since C is adjacent to B in the prefix.

The above assertions use only fixed positive eta and the limit t->0; no explicit finite cutoff t0 is obtained.

## 4. Joint two-small-endpoint bound

All estimates below are on unnormalized successful pair counts; terms are divided by n^4 at the end. Three or four small endpoints contribute O(t^3 n^4).

* CD with AA: only the matching CD versus AA can contribute. For all but o(c) D vertices, CD has died by cut 1; there are only o(n^2) AA events before cut 1. Hence this contribution is o(t^2 n^4).
* DE with BB: only DE versus BB can contribute. All but o(c) D vertices have at least one A connection by cut 1 by (6); DE is then dead. The BB count at cut 1 is O(eta^2 n^2). Hence this contribution is O(eta^2 t^2 n^4)+o(t^2 n^4).
* CD with BB and DE with AA: the three-edge star on these four vertices has at most one successful matching. The first added leaf-leaf edge kills two spokes; the next kills the remaining spoke. These contributions are at most c^2*binom(q,2) and c^2*binom(p,2), respectively.
* CE with two same-side core vertices: for each fixed C,E pair, AA and BB successes are mutually exclusive. An AC insertion kills all BC edges incident to that C, and a BE insertion kills all AE edges incident to that E. A successful AE versus AC requires AC before any BE at that E, whereas BC versus BE requires BE before any AC at that C. Both cannot occur. For BB, at most one success per unordered pair of B vertices except for double successes. In a double success, at the later of the two BE insertions the earlier B endpoint must still be internally untouched (its BC edge is alive), yet is effectively touched via the earlier BE. By (3), at most o(n) earlier endpoints are possible at each later insertion, uniformly over all states. There are at most q later insertions for this E, so at most o(n^2) double successes per C,E pair. Thus BB contributes at most binom(q,2)+o(n^2) per pair; the AA argument is identical with A,C interchanged with B,E. Exclusivity and q>p imply the combined bound c^2*(binom(q,2)+o(n^2)).
* CD,CE,DE with AB: for each tuple (A,B,C,D,E) of one vertex from each class, at most five of the six candidate matchings succeed. The three prefix pairs AB/CD, AB/DE, BC/EA always succeed. The possible suffix pairs BC/AD and EA/BD are incompatible: AD kills EA via D, and BD kills BC via D, so the former requires AD before BD and the latter BD before AD. The third suffix pair AB/CE can contribute at most once. Summing over tuples and dividing by c (each mixed small-class pair with AB is counted c times) gives at most 5*p*q*c^2.
* DD: only AB versus DD is possible, at most p*q*binom(c,2).

Summing and taking t->0 for fixed eta, then eta->0, gives

    (Q_CD+Q_CE+Q_DE+Q_DD)/n^4
       <= [a^2/2+b^2+(11/2)ab] t^2+o(t^2)                (7)

in the limsup sense. More explicitly the error for fixed eta is O(eta^2 t^2)+o_eta(t^2). This is a joint bound, not a sum of independent four-set maxima. The elementary five-vertex argument is also independently enumerated in verify.py.

## 5. Recovering the missing E-clone quadratic contribution

Consider the actual E comparison from (1), on A,B and three copies of each E vertex. Its prefix is spanning K_{p,q+r}. Call an original E vertex good if by cut 2 it has an internal edge on the enlarged right side, i.e. an original BE or EE edge. All three copies of a good vertex are internally touched by cut 2, since the edge blocks are complete by that cut. For a bad E vertex, all its copies remain untouched throughout the BB events between cuts 1 and 2. At each such event their EA edges in the clone survive for all internally untouched A vertices (the clone is bipartite prefix, so this is the exact criterion). The original A internal count at cut 2 is o(n), whereas by (6) the original EA edges are dead on p-o(n) A vertices at cut 1. Thus each bad E vertex yields at least 3*(p-o(n))*(j_B(cut2)-j_B(cut1)) additional successful disjoint pairs in the clone, not among the pairs amplified from the original. These are distinct pairs with exactly one small endpoint. The E comparison deficit U_E-X_E=O(t^2 n^4) bounds all these gains. Since the number of BB events in the interval is Theta_eta(n^2), the number of bad E vertices is O_eta(t^2 n)=o(c). There are therefore g=3c-o(c) good copies.

Move every still missing edge between two good copies to immediately after cut 2. This is a legal suffix reordering in the spanning bipartite clone. Both endpoints are already internally touched; adding such an edge cannot kill any further prefix edge, because all prefix edges incident to either endpoint have already died and any triangle on a prefix edge would need one of those endpoints. Moving these edges earlier preserves every previously successful disjoint pair: retained events see no additional deaths, and moved events see at least their former live prefix set. Edges between good copies already present at cut 2 also saw at least the live set at that cut. At cut 2 the clone has at least W_cut=(p-o(n))*(q-eta*n-o(n)) live AB edges, by the effective-count bound in section 2 (clone B activations are contained in original Y_B). Consequently the modified clone has at least binom(g,2)*W_cut successful pairs of the form EE versus AB. They are disjoint from the amplified zero-small, one-small, and EE-other pair categories. Thus

    Q0+3 Q_E1+9 Q_EE^other+binom(g,2)*W_cut <= U_E.        (8)

No double counting: we deliberately omit the old amplified EE-versus-AB pairs from (8). The original Q_EE^ss<=p*q*binom(c,2), while Q_EE^other>=2*binom(p,2)*binom(c,2) from prefix matchings alone. Likewise Q_CC>=2*binom(q,2)*binom(c,2). After dividing (8) by three and subtracting from the original score, the net EE contribution is at most

    -2 Q_EE^other + Q_EE^ss - binom(g,2)*W_cut/3
       <= [-a^2-ab+O(eta)] t^2 n^4+o_eta(t^2 n^4).        (9)

This is the missing negative term in the previous comparison. It uses a safe reordering of the clone, not an unsupported claim that the original C5 suffix can be reordered without loss.

## 6. Final combination and exact sign

Average the C and D inequalities (1) and the strengthened E inequality (8), then add the remaining original pair contributions. Apply (7), (9), the CC prefix lower bound, and the O(t^3 n^4) higher-endpoint error. The explicit D subtraction M/3 contributes (3/2)*(a^2+ab)*t^2 n^4+o(t^2 n^4). Thus, after normalizing,

    Q/n^4 <= [F(alpha+2t)+2F(alpha-t)]/3
      + [a^2/2+b^2+(11/2)ab - b^2 - a^2 - ab
                                   -(3/2)(a^2+ab)] t^2
      + O(eta*t^2)+o_eta(t^2).

The bracket simplifies exactly to 3ab-2a^2, tending to 3alpha-5alpha^2. By F'(alpha)=0 and the curvature bound F''<=-9/20, the average F term is <=B-(9/20)t^2. First take the diagonal limit t->0, then eta->0. This proves the first inequality in (T). The function 3x-5x^2-9/20 is decreasing on [0.432,0.433], so its maximum there is the exact rational value at x=54/125:

    3*(54/125)-5*(54/125)^2-9/20 = -1089/12500.

This proves (T). It is a negative quadratic upper bound for all suffix orders along the specified symmetric direction. It does not assert Phi(t)=B-alpha^2*t^2+o(t^2); the remaining coefficient interval is [-alpha^2, 3alpha-5alpha^2-9/20]. Nor does the diagonal argument provide an explicit positive radius. For the original persistence objective the prior asymptotic transfer must be applied separately at each fixed positive t.

## 7. Reproduction and scope

Run `python verify.py` with Python 3 standard library. The actual run checked 1,560 five-vertex suffix orders, 24,647 random full-graph local constraints, 11,084 CE double-pair charging checks (79 actual double successes), 180 actual clone expansions and safe moves (146 with nonempty moved sets), 20,000 integer capacity increment inequalities, 27,000 strict early-delay/long-endpoint inequalities, 240 safe-relocation gain examples, and the exact rational coefficient. All assertions passed. Phase 74 and Phase 17 verification programs were also rerun successfully, with logs in phase74_recheck.txt and phase17_recheck.txt. These finite tests check the component inequalities and are not a substitute for the limiting proof. In particular no exhaustive search over arbitrary large C5 graphs is claimed. The analytic proof is dependent on earlier drafts, especially Phase 74's cubic repair and Phase 5/17's bipartite results; the dependencies are included for review. No Lean, independent referee review, GitHub update, explicit radius, nonsymmetric neighborhood exclusion, or global result has been obtained.

The preceding Phase 74 README already had a stronger positive upper coefficient +1.01 than the +2.26 reported in its chat summary; this note uses the actual archived proof and supersedes both positive upper bounds for the symmetric direction.
