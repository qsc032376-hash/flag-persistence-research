# Phase LXXXIX–XC — Effective template approximation and universal activation bounds

Research draft, 2026-12-06. These results concern the prefix-only nontriangular-edge lifetime objective. They improve the Phase LXXXVII–LXXXVIII approximation theorem, and generalize the Phase LIII activation-capacity model from C5 to every finite triangle-free template. They do not prove complete bipartite optimality, a fixed-small-template classification, or all remaining C5 inequalities. No external review, formal Lean verification, or GitHub update.

## II. Explicit finite-template approximation

Use the global limit C and the prefix-only bounded-template limit C_K as defined in Phases VI, VIII, and LXXXVII–LXXXVIII. The earlier normal-form argument ensures an extremizing complete edge ordering can begin with a triangle-free H and subsequently have no new nontriangular edges. Write Q^dis for its successful disjoint ordered edge pairs. Then Q^dis=Q+O(n^3). The Phase VIII sampling hierarchy already uses induced subgraph restriction for Q^dis; the new point here is applying it to C_K and retaining the prefix wedge and self-block contributions.

Fix K>=4. For a uniformly sampled K-subset S of an n-vertex near-extremizing ordering, keep the original edge order. The sampled prefix H[S] is triangle-free, and every original successful disjoint pair supported on S remains successful after restriction (vertex deletion cannot create triangles). Let D_S count just these retained pairs, W_S count unordered pairs of prefix edges sharing one vertex, and H_S denote the number of prefix edges. All W_S wedge pairs contribute once, since the prefix is triangle-free. Each of the H_S edges contributes its self-pair as well. All three classes of contributions are disjoint.

Replace each sampled vertex by s independent clones and each cross-class edge insertion by a consecutive block of s^2 edges. The initial H[S] blocks form a complete triangle-free template blow-up. Append all within-class edges at the end. Every successful pair of distinct template edges contributes s^4 to the score even if the template edges share a vertex: a triangle involving a clone edge would project to a triangle of three distinct template types while no within-class edges exist. Each template prefix edge's own block contributes s^2(s^2+1)/2. Thus the limiting normalized prefix-only score is at least

    (D_S+W_S+H_S/2)/K^4.

In particular it is at most C_K. Sampling probabilities for prescribed distinct 4-, 3-, and 2-element supports are respectively (K)_r/(n)_r, r=4,3,2. With h=e(H)/n^2, Cauchy–Schwarz gives

    W = sum_v binom(deg(v),2) >= 2 h^2 n^3 - h n^2.

For extremizing sequences h>=h0-o(1), h0=389/2000, by Phase X's necessary density bound. Take expectations and let n tend to infinity:

    C_K >= C (K)_4/K^4 + 2 h0^2 (K)_3/K^4 + (h0/2)(K)_2/K^4.    (1)

Dropping the last two nonnegative terms yields the simpler explicit replacement for the regularity lemma: C-C_K<=6C/K. Using U=45378/10^6 > C, from Phase VI, yields the strengthened bound

    C-C_K <= U(1-(K)_4/K^4) - 2h0^2(K)_3/K^4 - (h0/2)(K)_2/K^4
           < (6U-2h0^2)/K = (78643/400000)/K = .1966075/K.        (2)

For clarity the difference between the first line and (6U-2h0^2)/K is

    (-11U+6h0^2-h0/2)/K^2 + (6U-4h0^2+h0/2)/K^3.

The coefficients are -.3694265 and .218197 respectively, so the difference is negative for K>=4. Equation (2) improves the earlier .272268/K crude constant by 27.8%. For errors 1e-3,1e-4,1e-5,1e-6, sufficient K are respectively 197,1967,19661,196608. These are sufficient theoretical template sizes, not completed searches. The argument controls approximation in score, not graph edit distance or exact template classification. If a fixed near-extremizing finite order is sampled rather than an entire sequence, the same finite double-counting relations hold before taking the limit.

## III. A general activation-capacity theorem

Let F be an arbitrary finite simple triangle-free template on k types, with positive integer class sizes w_i. Let H be its complete independent-class blow-up; m=e(H). Consider any suffix adding missing edges, and count only original H-edge lifetimes (no normality or maximality assumption). For each oriented template edge i->j define an activation set X_ij: vertices of class i that have acquired a suffix neighbor in a type adjacent to j in F. This includes suffix edges within i. Every vertex in X_ij has all its original H-edges toward class j in triangles, since each suffix neighbor in a type adjacent to j has all original edges to class j. Set x_ij=|X_ij|. The x coordinates never decrease.

For missing distinct types i,j, put A_ij=min_{l in N_F(i) intersect N_F(j)} x_il, using w_i for empty minima. Set A_ii=min_{l in N_F(i)} x_il, again w_i if empty. Every added edge from i to j must have its endpoints in all the indicated activation sets: for each common-neighbor type l, an inserted edge from i to j activates its i-endpoint toward l, and likewise its j-endpoint. Thus there can be at most A_ij*A_ji inserted edges of that type. Within-class edges use two different vertices in the intersection of all activation sets for that class. Their number is at most binom(A_ii,2). Define

    C(x) = sum_{i<j,ij not in E(F)} A_ij A_ji + sum_i binom(A_ii,2),
    L(x) = sum_{ij in E(F)} (w_i-x_ij)(w_j-x_ji).

For each real suffix state after s insertions, s<=C(x) and T(H+suffix)<=L(x) for the number T of original live edges. Both facts are valid even if some suffix edges initially make no triangle. Extra deaths through two suffix edges are ignored. C is coordinatewise nondecreasing and L nonincreasing. At the all-maximal profile C equals the total number of missing edges. C(0) can be positive when some types have no common-neighbor constraints.

Refine any actual nondecreasing activation sequence to a unit-step path from 0 to the all-maximal profile (extend to the endpoint if needed). At the initial profile assign C(0) artificial event slots valued at L(0); at each step x->x' assign C(x')-C(x) slots valued at L(x'). For the j-th real suffix event, the j-th artificial slot must occur at or before its post-event activation profile, since C(x_j)>=j. Its reward is at least L(x_j), hence at least the actual original live-edge count. Summing proves the following exact integer relaxation bound:

    Q_H <= m(m+1)/2 + D(x_max),
    D(0)=C(0)L(0),
    D(x)=max_{r:x_r>0} [D(x-e_r)+(C(x)-C(x-e_r))L(x)].           (3)

The inclusive prefix sum is m(m+1)/2. The DP has product_i (w_i+1)^deg_F(i) states and at most 2|E(F)| predecessors per state. If several oriented activations at a fixed class have identical defining sets of suffix-neighbor types, they may optionally be identified (not used in the implementation). (3) is a relaxation, not a realizability assertion. For F=C5 the definitions reduce to the Phase LIII two-direction model. For F=K2 the minimum-activated-vertices schedule gives the exact value. All arithmetic is integer.

Continuous extension: for rational masses w_i/W use the same C with A_ii^2/2 in place of binom(A_ii,2), then divide rewards by W^4. At grid state z use upper corner U(z)=min(z+1,x_max) componentwise for the capacity, and lower corner z for L. The artificial slot argument with nonnegative real slot lengths gives the upper bound [m^2/2+D_c(x_max)]/W^4, using m=sum_{ij in E(F)} w_i w_j and replacing C by C_cont(U(z)) in the recurrence. In a blow-up of sizes s*w_i, real capacities divided by s^2 are at most the continuous capacities; the inclusive prefix correction vanishes as s tends to infinity. Rounding class sizes to nearby limiting ratios changes these finitely many normalized capacities and rewards by o(1). This is a rigorous grid certificate procedure for arbitrary rational positive template weights, not a uniform proof that its output is always < B. The finite-state test code below does not implement or benchmark this continuous extension.

## III-A. Uniform exclusion of nearly balanced sparse templates

For any fixed triangle-free template F with k types and weights w summing to one, let u be uniform, z=w-u, tau=(1/2)sum_i|z_i|. Define h(w)=sum_{ij in E(F)}w_i w_j, d_i=deg_F(i), Delta=max d_i and delta=min d_i. Expanding,

    h(w) = |E(F)|/k^2 + (1/k)sum_i d_i z_i + h(z).

The linear term is at most ((Delta-delta)/k)tau since positive and negative parts of z each sum to tau. The cross term between z^+ and z^- in h(z) is nonpositive. Motzkin–Straus for triangle-free F gives h(z^+),h(z^-)<=tau^2/4 each (trivial if tau=0). Consequently

    h(w) <= |E(F)|/k^2 + ((Delta-delta)/k)tau + tau^2/2.           (4)

This directly eliminates every weight region where the RHS is strictly below .1945, conditional only on the earlier global necessary prefix density threshold. For an r-regular Andrasfai template Gamma_r on 3r-1 types, r>=3, |E|/k^2=r/[2(3r-1)]<=3/16=.1875. Therefore tau<=.118 implies h(w)<=.194462<.1945, simultaneously excluding all nearly uniform weights of every r>=3. For the 3-regular Petersen graph on 10 types, tau<=.298 implies h(w)<=.194402<.1945. These are exclusions of weight neighborhoods of these template families, not exclusions of all their weights. Equation (4) also handles irregular templates whenever their uniform density and degree variation permit the inequality. No numerical coverage fraction was calculated.

## Computations actually performed

* `python verify.py`: 107 template/weight cases; 106 exact independent suffix-subset comparisons; 83,570 activation states and 20,447 exact suffix masks. All comparisons passed. Every nonempty labeled triangle-free template through four vertices is included; five-vertex templates are a seeded sample, plus selected weighted instances. One C5 blow-up on 10 vertices uses only the activation upper bound, not exact suffix enumeration.
* `g++ -O3 -std=c++17 andrasfai3.cpp -o andrasfai3 && ./andrasfai3`: all 2^24=16,777,216 activation profiles of the eight-vertex Gamma3. Upper bound 137. The independent exact subset program returns 129 (65,536 suffix states). Exact K4,4 prefix-only optimum 156 (4,096 suffix states). This particular finite Gamma3 is strictly suboptimal; no claim of all weighted Gamma3 cases.
* `python sampling_check.py`: 289 sampling double-count identities, 5,234 induced restrictions, 100 explicit two-clone graphs, exact rational checks of improved gap for K=4..10000. All assertions passed. The algebraic proof above establishes the bound for all K>=4, not just the tested range.

Reproduction: Python 3 standard library and a C++17 compiler. Run `bash reproduce.sh` in this folder. The Gamma3 C++ calculation uses around 50 MiB of principal DP arrays. The scripts and logs are included; no new global upper or lower constant is established, no C5 coverage scan, no independent peer review or Lean proof. Next research goal: strengthen (3) using joint activation-set intersections and temporal constraints until a uniform comparison with the complete bipartite optimum is possible, or find a competing construction. Exact low-degree vertex elimination and small-template classification remain open.
