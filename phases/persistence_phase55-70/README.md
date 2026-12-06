# Phase LV–LXX work package — complete finite certificates and a sharper unrestricted local bound

**Status.** The assigned LV–LX finite target is complete: all 347 positive integer C5 blow-up compositions on 5–15 vertices, up to dihedral symmetry, have strict lifecycle-score certificates against the best complete bipartite prefix. The assigned LXI–LXX target (unrestricted symmetric C5 quadratic stability) remains OPEN. We prove a stronger unrestricted first-order remainder, not the quadratic coefficient. No global extremal constant improvement, external review, Lean certification, or GitHub update. All results are for the lifecycle objective; the earlier fixed-prefix homological transfer is a separate dependency if applied to Betti persistence.

## 1. Conventions and finite coverage

Let H be a complete positive C5 blow-up with cyclic class sizes w_i, h=sum_i w_i w_{i+1}, n=sum_i w_i, M=binom(n,2)-h. Q sums the number of nontriangular edges after each insertion. All missing edges have a triangle witness already in H, so only H edges can be live in the suffix. The inclusive prefix score is h(h+1)/2. For the complete bipartite comparison, the exact suffix DP uses the minimum active count k(i)=min{k:binom(k,2)>=i} for i>0 and k(0)=0; growing one clique on each side attains the pointwise live bound (p-k(i))(q-k(j)). The benchmark is the maximum over all integer p+q=n.

The prior Phase LIII–LIV tables in `prior/` supply 311 certificates (including 26 exact suffix optima). The missing 36 representatives are `targets.txt`. Recomputed intersection-profile bounds certify 15 of them (28,113,904 states). One tracked common neighbor in class 1 certifies another 20 (90,077,680 states over 21 inputs). Tracking a second common-neighbor class for the last case (1,3,4,4,3) certifies it with upper 1959 < 2023, 24,010,000 states. Total 142,201,584 recomputed profile states. The independent capacity-deficit algorithm in section 3 certifies ALL 36 again, with 111,587,394 feasible time-profile visits and minimum gap 24. These counts are relaxed states, not distinct real graphs. The earlier exact graph search is not rerun here.

## 2. Intersection and tracked-neighbor refinements

Let X_i be the set of vertices incident to a suffix edge within class i or toward i+2, and Y_i the corresponding set for i-2. Write x_i=|X_i|, y_i=|Y_i|, z_i=|X_i intersect Y_i|. Each vertex is in one of four categories (neither, X only, Y only, both), and can move only by acquiring flags. Thus z_i ranges from max(0,x_i+y_i-w_i) to min(x_i,y_i). The capacity and initial live upper bounds are

    C = sum_i [x_i y_{i+2} + binom(z_i,2)],
    L0 = sum_i (w_i-x_i)(w_{i+1}-y_{i+1}).

Every real profile is bounded by C and L0 as in Phase LIII–LIV. For original edge class i,i+1, a pair with endpoints in Y_i\X_i and X_{i+1}\Y_{i+1} has a common neighbor if both have a suffix edge to the same vertex in class i+3. If w_{i+3}=1, every such pair is dead, so subtract (y_i-z_i)(x_{i+1}-z_{i+1}) from L0. Different original edge classes are disjoint. This is `intersection.cpp`.

For a non-singleton witness class R, track one fixed vertex r in it. On each of the two endpoint classes, use the flags K (kills the original edge class in question) and O (opposite direction, toward R). Refine the O-only category by whether it has a tracked neighbor. An O-only vertex with tracked bit m in {0,1} can have at most m+|R|-1 neighbors in R; a both-flags vertex is given full capacity. Thus, if t vertices of R are activated toward this endpoint class, the chord capacity is at most

    cap(t) = z*t + sum_{v in O\K} min(t, m_v+|R|-1).

Use the minimum of the ordinary product bound and any applicable endpoint cap. For the original edge class, subtract the product of the two counts of O-only vertices with tracked bit 1. This is a valid lower bound on the number of extra dead edges. `masks.cpp` uses endpoint classes 3,4 and witness class 1; `double.cpp` also uses endpoint classes 1,2 and witness class 4. In the latter the shared chord 4,1 uses the minimum of both caps. The delivered runs use one tracked vertex and witness classes of size >=2, so no singleton subtraction is double counted. The source supports additional masks, but only the specified input sets and tracked=1 are used for the certificate.

Refinement of any actual suffix trajectory: split each event's flag acquisitions into one-vertex category transitions; a vertex may acquire O, a tracked bit, or K, and a vertex with both flags can be treated as absorbing. A direct transition from neither to both can be refined through K-only. An O-only untracked vertex may acquire the tracked bit; on acquisition of K its bit may be forgotten because its corresponding original edges are already excluded by K. All such moves are present in the code. The cap is nondecreasing under these transitions: adding a tracked bit or upgrading to both only increases allowed chord capacity, and the number of available opposite endpoints never decreases. The live bound is nonincreasing: realize the category transitions on labeled vertices; each counted pair either loses a kill flag test or gains a common tracked neighbor. Forgetting a bit when K is acquired cannot restore any counted pair. The same argument applies to the singleton subtraction. These properties hold even for relaxed profiles that are not realizable as graphs. At the final all-both profile C=M and L=0.

For any refined monotone path, assign C(z')-C(z) artificial slots at each transition z->z', each scoring L(z'). The j-th real insertion has j<=C(z_j), so the j-th artificial slot occurs no later than z_j and has score >= L(z_j)>=T_j. Summing proves the path upper bound. Maximize by the acyclic recurrence D(z')=max_pred[D(z)+(C(z')-C(z))*L(z')]. The C++ arrays use 16-bit integers only for n<=15, where the maximum possible score is below 2^16. This proves the finite certificates independently of any early-block normalization.

## 3. New capacity-deficit theorem (independent second certificate)

Use only the ten original activation counts x_i,y_i, and set

    C=sum_i [x_i*y_{i+2}+binom(min(x_i,y_i),2)],
    L0=sum_i (w_i-x_i)(w_{i+1}-y_{i+1}),
    Delta=C-j,

where j is the actual suffix edge count. For original edge class i,i+1 let

    P=max(0,y_i-x_i), Q=max(0,x_{i+1}-y_{i+1}),
    Z=max(0,x_{i+3}+y_{i+3}-w_{i+3}).

If Z>0, then at least

    D_i=max(0, P*Q-floor(max(P,Q)*Delta/Z))

of the pairs counted by L0 in this original edge class are already triangular. Consequently T<=L0-sum_i D_i (take D_i=0 for Z=0).

Proof. Choose P vertices in Y_i\X_i, Q in X_{i+1}\Y_{i+1}, and Z vertices in X_{i+3} intersect Y_{i+3}. These subsets exist by the elementary cardinality bounds. All P*Z and Q*Z potential chord edges are counted in the capacity C. The total number of missing such edges is <=Delta: C is a sum of upper bounds for the disjoint suffix edge classes, and the chord bounds count exactly their activated-set products. If a pair of selected endpoints has no common neighbor in the Z set, for each of the Z vertices at least one of the two corresponding chord edges is missing. A missing edge is counted at most max(P,Q) times. Thus the number of selected pairs without a common neighbor is <=floor(max(P,Q)*Delta/Z). Subtract from P*Q, and sum over disjoint original edge classes. QED.

Unlike section 2, this bound depends on the actual time j, and need not be monotone as a function of the profile at fixed j. Use a time-profile DP. At j=0 allow every profile with score 0 (a relaxation). For j>=1, discard profiles with C<j. At every other profile z, put

    F_j(z)=max(F_{j-1}(z)+L_j(z), max_{k:z_k>0} F_j(z-e_k)),
    L_j(z)=max(0,L0(z)-sum_i D_i(z,j)).

The second transition advances the profile without consuming an edge. By induction over j and the profile order, every real suffix is bounded: move the previous profile to the current one at no cost, then count the j-th event. This argument needs only the monotonicity of actual profiles and of C, not of L_j. The final full profile yields a rigorous upper after adding the prefix score. `deficit.cpp` implements this recurrence in integer arithmetic, with two time layers. Complexity O(M*prod_i(w_i+1)^2) with fixed ten predecessor choices.

Results: all 36 remaining cases independently certified; the last case has improved upper 1920<2023. Additional near-degenerate examples (8,9,1,1,1), (12,15,1,1,1), (16,21,1,1,1) on 20,30,40 vertices respectively have gaps 80,168,288. These are selected examples, NOT all partitions through n=40. The attempted n=50 run was stopped by the execution time limit; no result for it is reported. The 40-vertex run completed before the timeout and its CSV row is complete.

### Continuous extension (rigorous algorithm, not a completed local certificate)

For real masses use C_c with min(x,y)^2/2 instead of the binomial, and omit floors in D_i. The same counting argument holds in the limit, with the loss set to zero if Z=0. For a grid box, take the upper corner for C, lower corner for L0, and lower bounds P=max(0,y_i^lo-x_i^hi), Q=max(0,x_{i+1}^lo-y_{i+1}^hi), Z=max(0,x_{i+3}^lo+y_{i+3}^lo-w_{i+3}). At the left endpoint s of a time bin use Delta=C_c(hi)-s; discard boxes with Delta<0. These P,Q,Z are lower bounds on actual set sizes, so choose subsets of those sizes before applying the same counting argument. With these values the expression L0(lo)-sum D_i is a valid upper on the live mass at time s. Actual live mass is nonincreasing in time, so the left-endpoint bound times the bin length bounds the bin integral. The time-profile DP with free forward box moves bounds the integral over any actual monotone path. This yields a rigorous continuous upper algorithm with explicit grid error from the boxes; no convergence rate near t=0 or successful quadratic certificate is claimed here.

## 4. Improved unrestricted many-isolate repair (LXI–LXX partial progress)

This is an independent strengthening of the Phase XVI many-isolate error estimate. Start with a core K_{p,q}, p,q>=2, m=p+q, and r<=m isolates. Only old core edges are scored. Let J be the best such prefix-only lifetime score, and J_bip(n) the best spanning complete bipartite lifetime score on n=m+r vertices. Put t=r/m. We prove

    limsup [J-J_bip(m+r)]/m^4 <= 5 t^(4/3) (1+log(1/t))^(1/3)       (A)

for fixed limiting t in (0,1] as m->infinity. This replaces the earlier O(t^(9/8)) remainder. The proof is unrestricted in the isolate insertion order.

### Canonical core and loss budget

Ignore isolate-isolate insertion scores (at most pq*binom(r,2)); these edges cannot affect the lifetime of a core edge. Relabel each core side by its first internal-edge incidence. Replace its i-th internal edge by the i-th edge of a clique expansion, keeping its insertion slot and the isolate connections. The internally untouched set in the replacement contains the original one at every slot, so every old live core edge remains live. Pack each clique expansion block immediately after its first edge: all remaining edges in that block have already activated endpoints, do not change old core lifetimes, and score no less if moved earlier. Hence it suffices to use whole core blocks, with isolate insertions between them.

Let K<=m be the number of blocks, lengths ell_j (each integer 1..p-1 and 1..q-1 occurs once on its own side). Let W_j be the baseline live core count after j blocks, 0<=j<=K. It is nonincreasing. Each block activates at most two vertices, so W_j-W_{j+1}<=2m. For isolate z let a_z(j),b_z(j) be its numbers of neighbors on the two internally untouched sides after all its insertions at state j, before the next block. Put k_z(j)=min(a_z(j),b_z(j)). Let L be the total premature core-edge loss at core insertion events (relative to the core-only order), and L_z the loss from the single isolate z at those events. At each event the union of all losses contains each individual loss, so sum_z L_z<=r L. In block j+1 at most two active neighbors disappear, and no isolate insertions occur. Therefore

    sum_{j=0}^{K-1} ell_{j+1}*(k_z(j)-2)_+^2 <= L_z.

For eta in (0,1], the number of blocks of length <eta*m is <=2eta*m. The reciprocal sum over the other blocks is <=2(1+log(1/eta)) by the harmonic-sum integral bound (also when eta*m<1). Apply Cauchy-Schwarz on the long blocks and then average over z. This gives

    (1/r) sum_z sum_j k_z(j)
       <= 2m+2eta*m^2+sqrt(2(1+log(1/eta))*L).                 (B)

### Random-offset repair

Choose an integer H>=1 and a residue offset uniformly from 1,...,H. Use the positive block indices in that residue class as boundaries, plus K. No initial boundary at 0 is required. Move each isolate-core insertion to the next boundary or its endpoint's internal activation, whichever comes first; originally late insertions may be moved to their endpoint's activation. The loss in total potential reward (sum of W at isolate insertion times) is at most 2rm^2 H, since the delay crosses at most H blocks. At each boundary the rounded active-neighbor sets are subsets of the original ones. For each isolate mark all vertices on the smaller of its two active-neighbor sides. Permanently move every marked insertion to its endpoint's activation. The expected number of distinct marks is at most (1/H) sum_z sum_{j=1}^{K-1} k_z(j), because each positive nonterminal block index is selected with probability 1/H. Each marked insertion costs at most m^2 in potential. Thus some offset has repair cost at most

    2rm^2 H + (rm^2/H)*(2m+2eta*m^2+sqrt(2(1+log(1/eta))*L)).   (C)

The repaired schedule is safe: at every boundary one active-neighbor side is empty for each isolate, and between boundaries no early connection starts. Connections at a vertex's own activation cannot cause premature core death. The original score, after ignoring isolate-isolate events, is at most the core baseline plus original potential minus L; the repaired score is exactly baseline plus repaired potential. Subtract L in (C), rather than discarding this budget.

### Safe schedule comparison (proof included)

For a fixed core path, a safe schedule for one isolate has disjoint intervals of early connections to the two sides: if a vertex dies at its internal activation, its early interval runs from insertion until that activation. Late connections can be moved to their activation. Let P_A,P_B be the sums of W at the activations on each side. The best safe reward is max(a^2 b+P_B, a b^2+P_A) when the current untouched counts are a,b. To see this, decompose the schedule into consecutive one-side intervals (with idle gaps), connect all eligible vertices dying within each interval at its start, and induct on the remaining activation states. An initial A interval from (a,b) to (c,d) followed by an optimal A suffix is dominated by the full A choice, since c^2 d <= c a b. If followed by a full B suffix, its reward is R=(a-c)ab+P_B^pre+cd^2+P_A^suf. If R exceeds the full A choice and c>0, then ab<d^2+(P_A^suf-P_B^suf)/c<=d^2+dc/2. Also P_B^pre<=a(b^2-d^2)/2 and P_A^pre>=dc(a-c). Substitution yields R-full B <= -a(b^2-d^2)/2-(a-c)dc/2<=0. If c=0, R is dominated by full A. The symmetric case follows by swapping sides; idle intervals may be absorbed into a subsequent one-side interval, since W is nonincreasing. The activation sums use post-activation counts, so the integral upper bounds hold even for simultaneous activation of two vertices. This proves the identity. Choose the better full-side schedule for every isolate (the same choice is possible for all). Move all its first-side edges into the prefix immediately after the old core, giving a spanning complete bipartite prefix. Retained isolate connections are at the internal activation of their endpoint, so no old core edge dies earlier than in the safe schedule. This comparison counts at least the repaired old-core score. Thus the repaired score <=J_bip(n).

### Optimize the loss term

Using -L+A sqrt(L)<=A^2/4 in (C), and restoring the ignored isolate-isolate events, proves the finite bound

    J <= J_bip(n) + pq*binom(r,2) + 2rm^2 H
         + (rm^2/H)*(2m+2eta*m^2)
         + (r^2*m^4/(2H^2))*(1+log(1/eta)).                    (D)

Set delta=[t(1+log(1/t))]^(1/3)<=1, H=ceil(m delta), eta=delta^2. Divide (D) by m^4. The limiting first two repair terms are at most 4t delta, the last at most (1/2)t delta since 1+2log(1/delta)<=1+log(1/t), and the ignored events at most t^2/8<=t delta/8. This proves (A) with conservative constant 5. The result also applies to sequences r/m converging to a fixed positive t by continuity. No numerical approximation is used in the proof.

## 5. Consequence for arbitrary C5 suffixes

Use normalized masses w=(a,b,c,d,e) in cyclic order, epsilon=c+d+e<=1/2. We can count successful disjoint edge pairs instead of all lifetime contributions, with a uniform O(n^3) difference: intersecting edge pairs number O(n^3). Partition contributions by the number of small-class endpoints among the four vertices. For each small vertex z, restrict the order to A,B,z, then clone z to r=c_n+d_n+e_n vertices, inserting each clone-edge block in the original relative order and clone-clone edges at the end. Every successful pair with zero small endpoints remains successful in the clone order, and every successful pair with exactly one small endpoint gives r successful copies for that choice of z. This follows because the clone neighbors at any corresponding insertion are a subset of the original z-neighbors and no clone-clone edge has yet been inserted. Average over the r choices of z. For z in C or E the cloned prefix is a spanning complete bipartite graph, and for z in D it is the core plus isolates. The remaining contributions are at most 3[binom(r,2)binom(n-r,2)+binom(r,3)(n-r)+binom(r,4)], since a four-set has only three matchings and only the earlier edge can be the scored edge. After normalization this is <=3epsilon^2/4. Applying (A), the Phase V restricted bipartite limit B, and (m/n)^4<=1 in the appropriate scaling gives the explicit unrestricted bound

    Phi_C5(w) <= B + 5*d*epsilon^(1/3)*(1+log(1/epsilon))^(1/3)
                       + 3*epsilon^2/4.                       (E)

More precisely, the isolate error before simplifying is 5*d*epsilon^(1/3)*(1-epsilon)^(8/3)*(1+log((1-epsilon)/epsilon))^(1/3), which is no larger than the term in (E). This is a limsup bound for integer sizes approaching the stated positive masses; no assumption of existence of the unrestricted limit is needed.

For the symmetric path w_t=(alpha-t,1-alpha-2t,t,t,t), (E) gives Phi(t)<=B+O(t^(4/3)(log(1/t))^(1/3)). The earlier Phase XXXIV explicit construction supplies Phi(t)>=B-alpha^2 t^2-alpha t^3/3+t^4/2. The two bounds imply first-order stationarity and improve the previous upper remainder O(t^(9/8)), but do NOT determine the sign of the quadratic term. The remaining LXI–LXX objective is still open. Finite singleton-class examples with t=1/n do not establish the double limit (first n->infinity for fixed t, then t->0). Do not infer global exclusion from these results.

## 6. Reproduction and verification

Run `bash reproduce.sh` (C++17, Python 3 standard library). The 40-vertex deficit run is the slowest; it can be skipped by setting SKIP_LARGE=1, retaining the supplied completed CSV. `verify.py` independently reconstructs the 347 dihedral representatives and all bipartite benchmarks through n=40; checks coverage and gaps; tests 22,517 real graph states with three profile variants per state; checks five small cases with a direct exact adjacency subset DP; and tests 500 canonical isolate schedules, 5,269 random-offset repair choices, and 500 exact lossless interval DPs. These are sanity checks of the proved inequalities, not exhaustive proof of the continuum result. The actual log is `verification.txt`.
