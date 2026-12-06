# Phase XV — Single-interval optimality and controlled premature death

Research draft. We study an isolate appended after a prescribed complete bipartite core prefix. Only old core edges are scored. The general global conjecture remains open.

## 1. Exact single-interval theorem
Let (a_i,b_i) be any coordinatewise nonincreasing integer active-count path ending at (0,0), with one coordinate changing per step. Define baseline increments dP_A=(a_i-a_{i+1})a_{i+1}b_{i+1} and dP_B=(b_i-b_{i+1})a_{i+1}b_{i+1}. Let lambda=1 for disjoint edge-pair contributions and lambda=0 for all old-core edge contributions. For a block from (a,b) to (c,d), A-block gain is (a-c)(a-lambda)b minus its P_A increment; B-block gain is (b-d)a(b-lambda) minus its P_B increment. The Phase XIV no-premature-death DP takes the maximum sum of such block gains or zero idle gains.

The optimal total reward (baseline included) is exactly max[a(a-lambda)b+P_B, ab(b-lambda)+P_A], where P_A,P_B are the total baselines. Thus one block suffices and evaluation is linear in path length.

Proof: induct on the remaining number of states. A first A-block followed by an optimal A-suffix is bounded by the full A-block because (c-lambda)d <= (a-lambda)b whenever c>0 (and c=0 contributes zero). Idle blocks cannot improve this bound: any nonempty early block of either side has nonnegative gain, by the baseline bound per vertex at its death, and an idle first block can be replaced by either side. A first A-block followed by a B-suffix gives total reward
R=(a-c)(a-lambda)b+P_B^pre+cd(d-lambda)+P_A^suf.
If R <= full A, done. Otherwise c>0 and
(a-lambda)b < d(d-lambda)+(P_A^suf-P_B^suf)/c <= d(d-lambda)+d(c-1)/2,
using P_A^suf <= d*c(c-1)/2 (right endpoint sums dominated by unit decreases). Also P_A^pre >= dc(a-c), and P_B^pre <= a(b-d)(b+d-1)/2. Substituting in R-full B yields
R-full B <= a/2*[d(d-2lambda+1)-b(b-2lambda+1)] - (a-c)d(c+1)/2 <= 0.
The last inequality uses 0<=d<=b and lambda in {0,1}. The symmetric B-first case follows by interchanging coordinates. Zero active counts give zero remaining rewards. This completes the induction. The DP decomposition is the lossless active-neighbor interval model of Phase XIV; the theorem above establishes the DP identity without any assumption about the order of the core activation events.

## 2. Premature death: an asymptotic repair theorem for a prescribed clique-block core
Fix p+q=m, p,q>=2. Start with K_{p,q} and a single isolated z. Fix any core suffix made of whole clique-expansion blocks on each side (arbitrary interleaving), as in Phase V. Allow arbitrary insertion of z's m incident edges after the core prefix. Score only the old pq cross edges, counting all pairs (lambda=0). Let I_any be the best increase over the fixed core-only score, and I_safe the best increase among extensions without premature core-edge death. Then uniformly over such cores,

    0 <= I_any-I_safe = O(m^(23/8)).

Proof: At core step t, let A_t,B_t be the internally untouched vertices. Core-only survival is a_t*b_t. Let k be the maximum over all states of min(number of active z-neighbors on A, number on B), using the optimal unrestricted extension. At each core insertion the premature loss is the product of these two active-neighbor counts. The total such loss L<=m*pq: the unrestricted optimum is at least the core score (all z edges at the end), and there are just m new insertion steps, each scoring at most pq.

For k>=16, from a state attaining k there are at least H=floor(k^2/128) further core insertions: the k untouched vertices on either side alone have binom(k,2) missing internal edges. In H consecutive core insertions each side can activate at most 2+sqrt(2H) vertices. Indeed if l>=3 activate, at least l-2 complete clique-expansion blocks intervene before the final activation; their lengths are distinct positive integers. The first block can activate two vertices, all subsequent blocks one. Thus H >= (l-2)(l-1)/2, giving the stated bound. Both z-neighbor active counts therefore stay >= k/2 throughout these H steps. Since H>=k^2/256, L>=k^4/1024. Consequently k<=max(16,4*m^(3/4)).

Round every early z-edge insertion forward to the next boundary in a partition of the activation events into blocks of h=ceil(m^(7/8)) events (or its own endpoint death, if earlier). Insert originally inactive connections at their death. For each boundary at most 2h vertices have activated since the preceding boundary, so the total decrease in the sum of potential rewards a_t*b_t over all z insertions is at most 2m^2*h. At a boundary the active z-neighbor sets of the rounded schedule are subsets of the original sets after all z insertions at that state. Mark all members of the smaller set (<=k vertices), and change each marked vertex's connection time permanently to its death. Across O(m/h+1) boundaries, this costs at most O(k*(m/h+1)*m^2). The marked changes only remove active-neighbor intervals; between boundaries no new early interval starts. Hence the repaired schedule is safe. It has no premature core losses. The unrestricted increase is at most the sum of its original potential rewards (ignore all premature loss), while the repaired increase equals the sum of its repaired potential rewards. The total potential decrease is O(m^2*h+k*(m/h+1)*m^2)=O(m^(23/8)), as required.

This result is not valid as stated for arbitrary core orders without the clique-block spacing estimate. Nor is it a uniform many-isolate bound; the proof uses exactly one z. It is a subcubic error bound, not an exact safe-order theorem. For disjoint-pair scores the potential at z insertions differs by at most m per insertion, but core loss counting differs too; the theorem is stated only for the all-pair score.

## 3. Fixed optimal core: no positive first-order excess (relative to the Phase V constant)
Assume the Phase V continuous restricted optimum formula. Write x+y=1, x<y, with x at the interior maximizing ratio. The homogeneous restricted objective is W(x,y)=(xy)^2/2+max_gamma int (x-u)(y-v)(u du+v dv), over monotone paths from (0,0) to (x,y). At this optimum W=B and its two partial derivatives equal 4B (homogeneity and the interior stationarity condition).

The limiting optimal block merge path first grows v from 0 to v0=(y+sqrt(y^2-3*x^2/4))/2, then grows u to 3x/4, then follows u(x-u)=v(y-v) on the decreasing branches. Set PA=int (x-u)(y-v) du, PB=int (x-u)(y-v) dv. By section 1, the limiting safe increase per m^3 is max(x^2*y+PB, x*y^2+PA). These integrals follow by Riemann summation for the Phase V block-merge schedule. For a positive perturbation of x or y, extend the original path by a final segment along the completed opposite side (zero contribution there). The resulting feasible path gives the derivative lower bounds
W_x >= xy^2+int (y-v)(u du+v dv),
W_y >= x^2*y+int (x-u)(u du+v dv).
By integration by parts the extra integrals minus PA and PB respectively equal y^3/6-int u(x-u) dv and x^3/6-int v(y-v) du. The first is nonnegative since u=0 during the initial B growth and scores match afterwards. The second is zero: during the A plateau, v(y-v)=3x^2/16 and its integral over the first 3x/4 of u equals int_0^(3x/4) u(x-u) du; scores match afterwards. Thus both safe coefficients are <=4B. Combined with section 2, limsup I_any/m^3 <=4B for this fixed core family. This does NOT establish stability for an arbitrary near-optimal core order or a positive-density isolated set, nor prove the exact equality of the limiting coefficient with 4B. Numeric values are illustrative only.

## 4. Reproduction
Run `python verify.py` in this directory. Checks both single-interval variants against the quadratic DP for all clique-block interleavings through 16 core vertices (32738 schedules for each lambda) and 3000 seeded monotone paths for each lambda. Independent subset DP over all isolate connection orders and all insertion positions for a selected core order at m=4..14 gives the exact unrestricted gains in results.csv. In each of these 11 cases unrestricted gain strictly exceeds safe gain. This is evidence against any finite exact lossless reduction, not against the subcubic theorem.

No global bound improvement, general isolated-set stability, Lean certification, novelty review, external review, or GitHub update in this phase.
