# Phase XVI — Canonical core reduction and many-isolate first-order stability

Research draft, not peer reviewed or formally verified. This phase bypasses near-optimal core rigidity: for the **prefix-only lifetime objective**, arbitrary internal core orders can be replaced without loss. Combined with a many-isolate repair argument, it gives a one-sided first-order local stability result for all C5 perturbations of a two-class complete bipartite core. It does not prove full C5 exclusion or global optimality.

## 1. Objective and canonical core reduction
Let A,B,Z partition n=m+r vertices, with |A|=p, |B|=q, p+q=m, p,q>=2, |Z|=r. Fix the triangle-free prefix H=K_{p,q} plus r isolates. At each insertion score only the old edges of H that are present and nontriangular, counting all edge pairs, including intersecting pairs. Let J(H) denote the maximum sum. Let J_bip(n) denote the maximum over spanning complete bipartite prefixes of the same objective (with every edge of that prefix scored). For each fixed order, changing to disjoint edge-pair counting changes the score by O(n^3), uniformly. By Phase V and XII, J_bip(n)/n^4 -> B=max F, approximately 0.0437272942214.

After the prefix, a core edge uv with u in A, v in B is live if and only if (i) u and v are internally untouched on their respective sides, and (ii) there is no z in Z adjacent to both. Edges within Z cannot enter a triangle containing a core edge. The prefix score is fixed, h(h+1)/2 with h=pq.

**Canonical reduction theorem.** There exists an optimum for J(H) whose A and B internal edges occur as complete clique-expansion blocks, interleaved with isolate edges and blocks on the opposite side, with each individual block uninterrupted.

Proof. Relabel the vertices on each side in order of first internal-edge incidence (ties arbitrary). After i>0 internal insertions at least k(i)=min{k: binom(k,2)>=i} vertices have been touched. The canonical internal order (add vertex j to all earlier vertices, j=2,...,p or q) touches exactly the first k(i) vertices. At i=0 none is touched. Keep each original internal insertion slot, replace its edge by the next edge in this canonical order, and keep the relabeled isolate incident edges in their original slots. At every slot the new internally untouched sets contain the old sets; the isolate adjacency to each relabeled core vertex is unchanged. Therefore every old core edge live originally is live after replacement. Next move the remaining edges of each clique-expansion block immediately after its first edge. Each of these remaining edges joins two already touched vertices, so it cannot change any core edge's live status. It can cross other insertions without affecting the score at those insertions (relative to their identity); its own score can only increase because the live core edge set is monotone decreasing after the prefix. This packs every block without decreasing the score. QED.

The theorem applies to any r and every order, not just a near-optimal core. It asserts existence of a canonical replacement, not rigidity or closeness of the original order. It is NOT a theorem for arbitrary finite Betti persistence.

## 2. Many-isolate repair theorem
For 1<=r<=m and p,q>=2,

    J(H) <= J_bip(m+r) + O(r*m^3*(r/m)^(1/8)),

with an absolute implied constant. In particular the error is o(epsilon*n^4) in the joint local limit epsilon=r/n ->0, n->infinity.

Proof. Temporarily ignore the scores at insertions of the binom(r,2) edges internal to Z; this changes the maximum by at most pq*binom(r,2), and those edges cannot affect any other score. Optimize the remaining score and apply the canonical reduction. Let a_t,b_t be the active (internally untouched) counts after t core suffix insertions, and let S0 be the score of the prescribed core order without isolates, including the prefix. At a core insertion, define the premature loss as a_t*b_t minus the actual count of live core edges. Let L be the sum of such losses over core suffix insertions. The optimized score is at least S0 (all isolate edges can be added after the core), and there are rm core-to-isolate insertions, each scoring at most pq. Consequently L<=rm*pq.

For each z and state let k_z(state) be the smaller of the numbers of its neighbors on the two internally untouched sides, and let k be the maximum over all z and states. At a state attaining k>=16, at least H0=floor(k^2/128) core insertions remain, since the active vertices on a side alone have binom(k,2) missing internal edges. During any H0 consecutive core insertions at most 2+sqrt(2H0) vertices on either side can be newly touched: between successive activations on one side there are distinct increasing whole clique-block lengths, except the possible first double activation and last incomplete block. More explicitly if l>=3 vertices are touched, at least l-2 intervening completed block lengths, distinct positive integers, occur in that window, so H0>=(l-2)(l-1)/2. Hence at each of these next H0 core insertions both active neighbor counts of the selected z remain >=k/2. Their Cartesian product consists of prematurely dead core edges. Losses from other z may overlap but do not reduce this lower bound. Therefore L>=k^4/1024, and

    k <= max(16,4*(r*m^3)^(1/4)).

Compress the core time line to activation events (at most m events, each touches <=2 vertices). Partition into groups of h=ceil(m*(r/m)^(1/8)) events, with boundaries including initial and terminal states. For each z, move each incident insertion that was before its endpoint's internal activation forward to the next boundary or its endpoint's activation, whichever is earlier. Move each initially late insertion to its endpoint's activation. Such late moves cannot cause premature death. Ignoring premature death, an insertion at state t has potential reward a_t*b_t. The decrease due to rounding across at most h events is at most 2*m*h per incident edge (each newly touched vertex removes at most m potential core edges). Thus the total decrease is at most 2*r*m^2*h.

At each boundary, and separately for each z, the rounded active-neighbor sets are subsets of the original sets at that core state after all z insertions there. Mark the smaller side (at most k vertices) and move all those insertions permanently to the activation/death of their own endpoints. Each such move costs at most m^2 in potential reward. There are at most ceil(m/h)+2 boundaries, hence this costs at most r*k*m^2*(ceil(m/h)+2). These changes remove active-neighbor intervals only; between boundaries no new early interval begins. Therefore the repaired order has no premature core-edge deaths, simultaneously for all z. The actual original score was at most S0 plus its total potential reward; the repaired score equals S0 plus the repaired potential reward. This proves the stated error up to the comparison with J_bip.

Use the all-pair version (lambda=0) of Phase XV's single-interval DP identity separately on every repaired z. The two candidate safe schedules connect z to all of A (respectively B) at core time zero, then to every vertex of the other side at that vertex's internal activation. The optimal safe reward equals max(p^2*q+P_B,p*q^2+P_A), where P_A and P_B are sums of a_t*b_t at the activation of each vertex in A and B. Each z's safe optimal schedule can be realized jointly with all the others because a triangle containing a core edge has only one third vertex, and each z individually introduces none before its core death. Put z into the partition opposite its first side. Move all new cross-partition edges (including across Z) into the prefix just after the old H edges, leaving other edges in their relative order. The resulting prefix is spanning complete bipartite; no old core edge dies earlier relative to the retained core steps or retained isolate insertions, and moved edges now score pq old core edges at their insertion. Thus the new complete bipartite order preserves or increases the repaired old-core score, and its objective also counts the newly added prefix edges. It is bounded by J_bip(n).

Combining the estimates gives the explicit finite bound

    J(H) <= J_bip(n) + pq*binom(r,2)
                     + 2*r*m^2*h + r*k*m^2*(ceil(m/h)+2).

With t=r/m<=1, k<=20*m*t^(1/4), h<=m*t^(1/8)+1, and m*t^(1/8)>=1. The right-side error is O(r*m^3*t^(1/8)); for example 110 is a conservative absolute constant. Indeed ceil(m/h)+2<=t^(-1/8)+3, the rounding term is <=4*r*m^3*t^(1/8), the marking term <=80*r*m^3*t^(1/8), and the Z term <=r*m^3*t^(1/8). QED.

For fixed positive isolate mass epsilon<=1/2, taking n->infinity along integer counts gives Phi_iso(a,b,d) <= B+C*epsilon^(9/8), where a+b=1-epsilon, d=epsilon, and C is absolute (use r*m^3*(r/m)^(1/8)/n^4=epsilon^(9/8)*(1-epsilon)^(23/8)). The bound is uniform over core proportions with p,q>=2. It is one-sided, not exact equality. In the r=1 case the error reduces to O(m^(23/8)), now with arbitrary core orders allowed.

## 3. Consequence for every local C5 direction
Write w=(a,b,c,d,e) in cyclic order, epsilon=c+d+e<=1/2. Let Phi(w) be Phase XII's prefix-only disjoint-pair limit. Apply the finite cloning inequality of Phase XIII: partition disjoint edge-pair contributions according to zero, one, or at least two small-class endpoints. For each small vertex z restrict to A,B,z and clone it r times. Averaging over z bounds the first two types by a weighted average of three prefix optima: K_{a+epsilon,b}, K_{a,b+epsilon}, and K_{a,b} plus isolates of mass epsilon, with weights c/epsilon,e/epsilon,d/epsilon. Each four-set contributes at most 3 disjoint matching pairs, so the remaining normalized contribution is <=R(epsilon)=(6epsilon^2-8epsilon^3+3epsilon^4)/8<=3epsilon^2/4. The two bipartite terms are <=B; section 2 bounds the isolate term. Hence

    Phi(w) <= B + C*d*epsilon^(1/8) + 3*epsilon^2/4.

In particular, for all local paths towards the optimal adjacent pair (alpha,1-alpha,0,0,0),

    limsup_{epsilon->0+} (Phi(w)-B)/epsilon <= 0.

This proves no positive first-order excess, including the formerly unresolved isolated-class direction. It does not imply pointwise Phi<=B near the boundary, nor does it rule out positive smaller-order excess, nor prove a lower bound matching the upper derivative for d>0. The asymptotic claim uses Phase V and XII's restricted limit and Phase XIII's cloning lemma, as well as the Phase XV safe scheduling identity. Those arguments are research drafts. The bound is not numerically tight for moderate epsilon. No new global constant bound or universal odd-cycle theorem follows.

## 4. Reproduction and next step
Run `python verify.py` (standard library only). The program uses direct triangle tests on 530 seeded random full suffixes with 1–5 isolates and core sizes 4–22, checks pointwise canonical replacement, checks total nondecrease under clique-block packing, independently implements rounding and marking with a test-specific block length, verifies safety and potential-loss bounds, compares to the two segregated schedules, then explicitly completes the spanning bipartite prefix. These are sanity checks, not exhaustive optimization or formal proof. `results.csv` and `verification.txt` contain actual run output. No GitHub modification, Lean 4 certification, external review or originality certification.

Next: tighten the many-isolate error to a signed second-order comparison, especially the P4 face where all first-order contributions vanish. A positive term of order epsilon^2 or epsilon^(9/8) remains compatible with the present theorem.
