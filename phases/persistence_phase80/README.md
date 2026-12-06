# Phase LXXX — capped death capacity and a balanced intermediate-scale exclusion

Research draft. Section 1 is an elementary new statewise bound using the Phase 79 death-capacity inequality; its numerical certificates additionally use the previously derived static envelope and density exclusion. Section 2 is a conditional extension of the Phase 27, 71, 74, 75 and 78–79 proofs. Those earlier analytic dependencies are not independently audited in this phase. No global conjecture proof, full simplex covering, explicit uniform radial cutoff, external review, formal certification or repository update is claimed. Scores are the old-prefix-edge lifecycle objective; for fixed positive C5 blow-ups the prior Phase 30 asymptotic transfer is separate.

## 1. Capped quadratic capacity

For cyclic positive masses w and prefix edge density h, let D_i count dead original edges on classes i,i+1 (normalized by n^2), L=sum D_i, and s be the suffix insertion density. From Phase 79,

    s <= sum_i k_i D_{i-1}D_i,
    k_i = 1/w_i^2 + 1/(2 w_{i-1}w_{i+1}).

The additional bounds 0<=D_i<=w_i*w_{i+1} are immediate. Define M(L) as the maximum of the displayed weighted quadratic on the capped simplex with sum L. Then s<=M(L)<=L^2 max_i k_i/4. The second inequality is weighted Motzkin–Straus on C5 as in Phase 79.

**Exact capped optimization lemma.** For arbitrary positive coefficients and nonnegative coordinate caps, some maximizing vector has at most two free coordinates, and if two, they are adjacent on the cycle. Indeed, if two free nonadjacent coordinates exist, shifting mass between them while holding all other coordinates fixed makes the quadratic affine. One may shift to an endpoint of the permitted interval without lowering its value. This decreases the number of free coordinates. Iterate; the remaining free coordinates form a clique, which on C5 has size at most two. To include zero or one free coordinate choose an adjacent pair containing it (or any adjacent pair if none). The other three coordinates are each zero or at cap. Enumerating five adjacent pairs and eight binary assignments yields 40 cases. For each case put R=L minus the fixed mass, x the first free coordinate, y=R-x, and restrict max(0,R-cap_y)<=x<=min(cap_x,R). The objective is A+B*x-k*x^2 with k>0, so its maximum occurs at the clipped stationary point B/(2k). No numerical optimizer is needed. Because coefficients are positive, M is nondecreasing on its domain: extend any feasible vector of mass L to a greater mass by adding to available capacities. In particular the same M(L) bounds all states with at most L dead mass.

### Cell integral certificate

For a full weight cell b_i/D<=w_i<=(b_i+1)/D, sum w_i=1, all b_i>0, let H>=max h on that cell. Use coordinate upper caps (b_i+1)(b_{i+1}+1)/D^2 and coefficient upper bounds from the lower corners. Let M_cell be the resulting capped quadratic maximum. For t>=H (total edge density), a live density T>=H-L implies actual dead mass h-T<=L, so t<=H+M_cell(L). It also implies E(t)>=H-L by the inherited static envelope. For t<=H use T<=t. Hence the layer-cake formula bounds the total lifecycle integral by

    H^2/2 + integral_0^H min(1/2-H, M_cell(L), t_E(H-L)-H)_+ dL,

where t_E(y) is the largest t>=H allowed by the static envelope at level y (use H if none). In the implementation t_E is conservatively rounded UP using the inherited decreasing envelope for t>=1/4, and 1/4 is always allowed as an upper endpoint for t<=1/4. The integrand is nondecreasing in L. Right Riemann sums are rigorous upper bounds. H is computed by the Phase 76 exact vertex/adjacent-midpoint maximization and rounded up in units of 1/10000. On D=50 the upper caps are integers in those units. Coefficients are rounded upward to a multiple of 1/10000. The candidate quadratic at an interior stationary point is evaluated as A+ceil(B^2/(4k)), in its integer polynomial units (128-bit intermediate). The capacity is then rounded upward in units 1/10^8. The whole certificate is compared in integer arithmetic with 437272/10^7, the previous constructive rational lower benchmark. Steps 40,10,2 in L units are tried. The algorithm stops a failed integral early only when its accumulated nonnegative upper sum already exceeds the benchmark. This can fail to certify a cell, not falsely certify one.

Run `g++ -O3 -std=c++17 capped.cpp -o capped; ./capped 50 > scan.csv; ./capped 200 union > union.csv`. The first scan skips cells already certified by Phase 79 and cells touching a zero lower coordinate. It tests 14,566 dihedral representatives and certifies 124 further representatives, weighted volume 7,635/50^4. New D50 coverage 4,653,505/50^4 = 74.45608%. In the second scan each D200 cell lies in its D50 parent cell, determined by floor(b_i/4); it is counted as new only if old D200 certification failed and its parent's dihedral representative is in extra.csv. This avoids double counting. The resulting volume is 1,262,907,980/200^4=63,145,399/80,000,000 = 78.93174875%; only 39,850 weighted D200 units were new after deduplication. This is a geometric volume lower bound, not a proof completion percentage. 21.06825125% remains outside this certified union. Most of the new coarse certificates overlap the earlier fine-grid coverage.

## 2. Conditional intermediate-scale exclusion, including balanced C,E

Write a,b,c,d,e for the cyclic masses, with a->alpha, b->1-alpha, 0.432<alpha<0.433. Put s=c+e, r=s+d. In this section s denotes small-class mass, not suffix density. Consider sequences with r->0, d/s->0, and x=c/s in [0,17/25], with all masses positive at each step. The following conditional draft bound is stronger than the Phase 79 thin strip:

    limsup (Phi(w)-B)/(d*s) <= -1/400.                    (T)

In particular this covers r^3 << d << r with balanced c,e, and also thinner scales in the stated directional range. There is no explicit radial cutoff. To prove (T), it is enough to consider a violating subsequence of filtrations with normalized score Q>=B-O(ds). All finite errors are made o(ds) by taking graph-size limits first for each mass vector (in particular arbitrarily small d is not rounded to zero). All counts below are normalized successful disjoint edge-pair counts. Their difference from inclusive lifecycle scores is O(1/n). Rational clone amplifications and the preservation of pairs use the previous Phase 76 construction. We use the Phase 75 effective-activation and strict early D-delay estimates as dependencies, not as new unconditional assertions.

### 2.1 Weighted deficit amplification

Delete D and clone C,E by lambda=r/s; denote by P0 the sum of amplified successes from original pairs without D, with factor lambda^j for a pair with j small endpoints. Let P be the actual old-edge P4 score of that clone, or of any safe relocation preserving all those successes. Let J_z be the D-isolate comparison of Phase 74: retain core A,B and one z in D, clone it to mass r, and count old core edges. Write J=average_z J_z and D0=Q0+(r/d)Q_D1, where Q0 counts core-only pairs and Q_D1 exactly one D endpoint. Then P>=P0 and J>=D0. Let M_D be the original count containing D and at least two small endpoints. It is O(dr) by the four-set bound. With weights s/r,d/r the sum of P0,D0 covers Q-M_D, with additional nonnegative surplus from the no-D categories with at least two small endpoints. Both P0 and D0 are at most B for sufficiently small r: the Phase 78 arbitrary-order old-edge P4 comparison and the Phase 74 cubic isolate bound give this. Thus

    (s/r)(B-P0)+(d/r)(B-D0)<=B-Q+M_D=O(dr).

Since s/r->1, this proves B-P0=O(ds) and B-D0=O(r^2), even when d/r->0. In particular P-P0<=O(ds)=o(s^2) for every score-preserving P4 relocation, and B-J=O(r^2). This is the crucial improvement over a crude O(r^2) total deficit: it supplies the small D average deficit without assuming d/r bounded below. The separate C,E,D comparisons of Phase 77 also give a weighted sum of deficits O(r^2); hence the spanning complete-bipartite C comparison has deficit O(r^2) whenever c/s has a positive limiting lower bound. We may pass to a subsequence where x converges. If its limit is zero, terms of order ce in the forthcoming recovery are o(s^2) and the C comparison is unnecessary.

### 2.2 Recovering existing no-D two-small contributions

We prove a lower bound on the ORIGINAL Q_noD,2, not just on additional pairs in an improved clone. That distinction is important because the final amplification factor lambda-1=d/s can be arbitrarily small. First, the prefix gives (bc+ae)^2/2. We show three further disjoint categories in the original have lower bounds

    AB versus CE:    ab ce - o(s^2),
    AB versus EE:    ab e^2/2 - o(s^2),
    BC versus BE:    (4/9)b^2 ce - o(s^2).                 (R)

The little-oh statements are in the successive graph-size and mass limits; fixed small checkpoints below can then tend to zero. To see the first, retain the missing-event penalty in the Phase 78 P4 comparison. In Phase 27 section 3 all nonterminal positive internal-event errors are paid by canonical regret except R0=(32768/3)c'^2 e'^2(c'+e')=O(r^5), where c'=lambda*c,e'=lambda*e. At a terminal event the unused missing-event penalty h'-T is at least 1/5. The terminal surplus bound 8(K+12)tau W_* is <W_*/10 for tau=10^-8,K=65536. Thus at most half the total missing-event penalty is needed to pay terminal surplus. For arbitrary CE insertion order, the proof yields

    P <= F(a+c') - (c'e')^2/2 + R0
                   - (1/2) integral_CE (h'-T).

Here h'=ab+bc'+ae', and the integral is over missing cross-edge insertion events. Since P>=P0>=B-O(ds), F<=B, the integral is O(ds+r^5)=o(s^2). Consequently almost all potential prefix-vs-CE score is retained up to o(s^2); restricting the old edge to AB loses at most O(r)c'e'=O(r^3). This supplies the first bound in the clone. The category is disjoint from all other amplified original successes. Since P-P0=O(ds)=o(s^2), amplified ORIGINAL AB/CE successes must be at least the clone count minus o(s^2), proving the first assertion in (R).

For the other two assertions, use the Phase 75 strict early D-delay and early B-connection estimates. Their proofs use the O(r^2) average individual D deficit, now established even for d/s->0, and the o(1) core effective-activation rigidity, which follows from Q0>=B-O(r). At cut 1 (canonical BB activation rank eta*n/2 for fixed small eta), almost all D vertices have all but o(n) A neighbors and at least one B neighbor. In particular some D vertex has a-o(1) A neighbor mass, killing original EA edges on those A endpoints for ALL E vertices by cut 1. At cut 2 (canonical BB activation eta*n), effective A count is o(n), effective B count is at most eta*n+o(n). Core live AB counts at such fixed checkpoints are within o(n^2) of their canonical bound: if a fixed positive gap persisted, monotonicity of original live edges and the bound k(j+L)-k(j)<=sqrt(2L)+2 for canonical activation counts would give a positive gap over a fixed positive fraction of subsequent core events. This contradicts the o(n^4) total core canonicalization gap of Phase 75. In particular AB live density at cut 2 is >=ab-O(eta)-o(1).

Call an E vertex good if internally touched on B union E by cut 2 (BE or EE). In the P4 clone, every bad E copy retains its EA edges to internally untouched A vertices throughout the BB events between cuts 1 and 2; a CE edge alone cannot form a triangle with these untouched endpoints. In the original those edges were already dead for a-o(1) of the A mass. Therefore each bad E vertex creates a positive constant (depending on eta) times n^3 extra disjoint one-small pairs in the clone. Since P-P0=O(ds) and e>=8s/25, the bad E mass is O_eta(ds)=o(e). Both endpoints of an EE edge between good vertices have already lost all their old EA edges by cut 2. Move each such still missing EE edge to cut 2. This cannot kill any additional prefix edge (a triangle using a new EE edge and a prefix edge must have an E endpoint); moving earlier preserves all old successes. The new score has AB/EE category at least (ab-O(eta)-o(1))*lambda^2 e^2/2. The same deficit argument forces the original AB/EE category to be at least ab e^2/2-o(s^2) on sending eta->0. The argument includes within-original-vertex copy edges where needed; excluding them only changes the fixed-mass graph-size limit by o(1).

For BC versus BE, suppose x has a positive limiting lower bound. Apply Phase 71's (2),(3) finite rigidity inequalities to the full C clone with deficit O(r^2), at B internal-edge checkpoints corresponding to canonical activation fractions 2/3 and, say, 7/10 of B. The larger B plateau ends at 3/4, so there is a uniform positive remaining plateau fraction and profile gap. Inequality (2) gives O(r^2)n started left canonical blocks at the later checkpoint; inequality (3) gives O(r^2)n actually touched left vertices at the earlier checkpoint. Thus only o(c*n) original C vertices are internally touched (AC or CC) through the 2/3 checkpoint. In the P4 clone their BC prefix edges survive whenever the B endpoint has not been BB- or BE-touched. The Phase 75 core effective-count argument yields Y_B<=k(j_B)+o(n) uniformly through that checkpoint: both remaining canonical core masses are linear there, and the smaller core canonical count is o(n) by the plateau inversion argument. For each good E copy and B vertex BB-touched by the 2/3 checkpoint, move any missing BE edge to the later of cut 2 and that B vertex's BB activation. This is safe: the E endpoint's old edges have died, and a BB-touched B endpoint has already lost all AB and BC prefix edges. It neither newly activates a B vertex nor kills any remaining BC prefix edge. An already inserted BE edge saw at least the subsequent live set. Enumerating the B activations after cut 2 up to rank 2b*n/3, the number of untouched B endpoints available for pairing is at least b*n minus the current rank minus o(n), uniformly. Actual BB activation count differs from the canonical rank by o(n) in this interval, by the same capacity-gap rigidity. Summing, or integrating, the BC/BE successes in the modified clone gives at least

    lambda^2 ce * integral_0^(2b/3) (b-v) dv
                  - O(eta)*s^2 - o_eta(s^2)
      = lambda^2 ce * (4/9)b^2 - O(eta)*s^2 - o_eta(s^2).

The omission of activations before cut 2 only costs O(eta)s^2. Since all moves preserve old successes, P-P0=O(ds) again implies the third bound of (R) in the original. If x->0 this bound is trivial because ce=o(s^2). Thus (R) holds along all subsequences with x in the stated range. This recovery is conditional on the earlier draft rigidity and isolate repair; the algebraic checks do not prove those dependencies.

### 2.3 D mixed-pair upper bound

Use the same D good-vertex estimates with cut 1. The CD/AA and DE/BB categories are o(ds) by Phase 75 section 4's death-time argument (send eta->0). The three-edge-star bound gives at most cd*b^2/2 for CD/BB and de*a^2/2 for DE/AA. The AB/CD and AB/DE prefix matchings contribute ab*d*s; BC/AD contributes at most ab*cd. We can now bound the other potential AB mixed matching EA/BD by o(ds), rather than ab*de. Indeed for every good D vertex with a-o(1) A-neighbor mass by cut 1, its B-neighbor mass by that cut is O(eta)+o(1). Otherwise the product of its A and B neighbor masses would already kill a fixed fraction of AB edges, contradicting the core live lower bound at cut 1 given above. Except for these early B neighbors and the o(1) missing A neighbors, AD necessarily precedes BD, so EA is killed by AD before the BD event. Bad D vertices are o(d), so their whole contribution is o(ds). DD/AB is O(d^2)=o(ds), and all pairs containing D and at least three small endpoints total O(dr^2)=o(ds). Therefore

    M_D <= d*(c*b^2/2+e*a^2/2+ab*(s+c)) + o(ds).        (M)

### 2.4 Final weighted comparison and exact sign

The amplified no-D two-small surplus is at least (lambda-1)*Q_noD,2=(d/s)*Q_noD,2. By (R) and the prefix count,

    Q_noD,2 >= (bc+ae)^2/2 + ab*ce + ab*e^2/2
                           + (4/9)b^2*ce - o(s^2).

The weighted P4 bound is <=(s/r)F(a+lambda*c) (we may drop its nonnegative quartic penalty); the weighted D bound is <=(d/r)F(a) - (dr/2)(a^2+ab)+O(dr^2). The weighted quadratic curvature identity from Phase 17 gives

    (s/r)F(a+lambda*c)+(d/r)F(a)
     <= B-(9/40)[(a+c-alpha)^2+d*c^2/s].

Combining these with (M), using r/s->1 and dropping the mean shift square yields Q<=B+ds*K(x)+o(ds), where a,b in the following coefficient have limiting values alpha,1-alpha and y=1-x:

    K(x) = (x*b^2+y*a^2-(bx+ay)^2)/2
           + ab*(1+x) - (a^2+ab)/2 - (9/40)x^2
           - ab*x*y - ab*y^2/2 - (4/9)b^2*x*y
         = ab*(1+x)^2/2 - a/2 - (9/40)x^2
           + [(b-a)^2/2-(4/9)b^2]*x*(1-x).

The rational conservative upper is

    R(x) = (245511/2000000)*(1+x)^2 - 216/1000
            -(9/40)*x^2 -(33409/250000)*x*(1-x).

R is convex (quadratic coefficient 62783/2000000>0). On [0,17/25] its two endpoint values are -186489/2000000 and -829397/312500000; both strictly less than -1/400. On [1/3,2/3] the maximum is -84769/18000000 < -1/250. This contradicts any violation of (T), by taking the graph-size limit then small masses and then eta->0. The proof may retain the earlier P4 quartic gap as a further nonpositive term, but that is not needed for the displayed claim. This establishes a conditional sequential exclusion of the previously unresolved balanced intermediate scale, not all d=o(s) directions: the strongly c-dominant range x>17/25 is still outside this theorem. It also does not extend the Phase 78 compact direction theorem to all directions with d/r positive.

## 3. Executed checks and reproduction

Run `python verify.py` with Python standard library after the two C++ scans. Actual execution checked 400 random capped-simplex instances against exhaustive integer lattices (the continuous optimum can exceed the integer optimum by at most the maximal quadratic coefficient divided by 4, plus rounding), reproduced all 124 exact integral certificates independently, checked the D200 union counts against Phase 79, and verified 10,000 exact rational comparisons for the local coefficient plus the strict endpoint inequalities. `verification.txt` records the outputs. `extra.csv` contains the certified cells and exact upper numerators; `scan.csv`, `union.csv`, `thresholds.csv` and `symmetry.csv` contain the scan and inherited inputs. A reproduction script is included. The computations verify the new capacity certificates and local coefficient algebra, NOT the whole chain of analytic dependencies. The independent academic audit, Lean proof, explicit uniform radial radius, strongly C-dominant intermediate directions, other nonnegative local directions, full positive weight simplex, and general-graph conjecture remain open.
