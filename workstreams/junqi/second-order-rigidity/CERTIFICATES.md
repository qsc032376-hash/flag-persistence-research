# Chronological optimization and replay

The finite solver treats arbitrary suffixes through the normal entry point of inserting one actual vertex pair. An incomplete rectangle may have any pattern of installed cells, any distribution of row and column degrees, and arbitrary internal graphs in each class at every step. This note also gives a uniformly convergent continuum hierarchy, including boundary faces, and a smaller fill-first upper grid used to certify a family where delay pays.

## 1. Exact finite recurrences

**PROVED — ANALYTICAL AND COMPUTER-ASSISTED, FINITE.** Let $H$ be the designated triangle-free original graph, $F$ a subset of the missing pairs with $H\cup F$ triangle-free, and $M=\binom{[n]}2\setminus E(H)$. For $I\subseteq M$, write $L(I)$ for the number of originals whose endpoints have disjoint neighborhoods in $H+I$, and $h=|E(H)|$. An arbitrary last-pair DP, initialized at zero, is
$$
 A(I)=L(I)+\max_{f\in I} A(I\setminus\{f\}).
$$
Add $h(h+1)/2$ for the original prefix. This gives the exact optimum even when a suffix edge creates no triangle. The constrained DP $C$ uses the same rule on states with $I\subseteq F$ or $F\subseteq I$, and admits only attainable predecessors. This is exactly the fill-first optimum. For an order $\pi$ let $\pi^+$ push all fills first and preserve the other relative order. The exact largest gain over one's *own* projection is given by a third recursion,
$$
 Z(I)=\max_{f\in I}\{Z(I\setminus\{f\})+L(I)
      -{\bf1}_{f\in F}\,h-{\bf1}_{f\notin F}L(I\cup F)\}.
$$
The fill steps pair with $h$ in the projection. Other steps pair with the same set of non-fill pairs in $I\cup F$. Decomposing an order by its last insertion proves the three recurrences and makes the equality cases replayable. In particular $Z(M)$ can greatly exceed $A(M)-C(M)$.

For each original edge and each possible third vertex its two incidences impose either a forbidden bit or a forbidden bit pair on the suffix mask if the original is to survive. The generator enumerates all compatible masks and increments their counts. Two vertices with identical marks (original, fill, other) toward every third vertex may be exchanged. Such exchanges generate every permutation within a twin class and preserve $I\mapsto I\cup F$, the three objective functions, and all predecessors up to relabeling. After evaluating the least integer representative of a state orbit, the implementation assigns its value throughout the orbit using adjacent transpositions. Every predecessor of the representative has lower integer index and has already been evaluated. This is an exact symmetry reduction. No ordering of vertices inside a class is prescribed. The full-state memory is exponential in $|M|$ and the program rejects inputs above its selected state budget.

The trace option reconstructs the three live original class counts at every actual event, the four internal activation counts, every hole row and column fill degree, and the per-event debit or saved credit. It checks the sums against the archived witness. The four-class rectangle uses two original sides $X\sqcup C$ and $Y\sqcup U$ with $F=X\times Y$. The same recurrence handles overlapping, nested, and disparate row masks, and original internal exceptional edges. In nonbipartite cases a specified triangle-free augmentation takes the role of $F$.

| Finite family | Cases | Arbitrary optimum exceeds fill-first | Some order beats its own projection |
|---|---:|---:|---:|
| All nondegenerate parameter rectangles through eight vertices ($p\le q$), plus nine specified larger rectangles | 51 | 0 | 33 |
| Every connected incomplete $3$-by-$4$ support modulo within-side relabeling | 33 | 2 | 26 |
| Additional overlapping, Ferrers and disjoint hole patterns | 7 | 0 | 7 |
| Five-cycle with two exceptional leaves, with two different candidate fill sets | 2 | 0 | 2 |

Some families overlap. Their rows are distinct test specifications. In the exhaustive $3$-by-$4$ row, enumerate sorted triples of four-bit missing-neighbor masks, reject disconnected graphs and the complete graph, and take the lexicographically least row triple over all column permutations. Sorting rows and minimizing over columns exhausts exactly the two group actions. The largest individual state space had $8{,}388{,}608$ masks; in total $1{,}888{,}160$ orbit representatives were evaluated. Every reported witness is played by direct neighborhood intersections. A separate forward labeled-state DP, with adjacency recomputed along a Gray code, verifies every case through seven vertices. All 51 single-rectangle fill-first maxima are also checked by the exact two-radius recurrence with hole endpoints activated first. The finite counterexamples and scores have no automatic implication for normalized blow-ups. [Witnesses](COUNTEREXAMPLES.md) · [Catalogue](rectangle_certificates.json)

## 2. Arbitrary-suffix approximation on weighted rectangles

**PROVED — ANALYTICAL, FINITE AND ASYMPTOTIC.** For class masses $w=(s,a-s,e,1-a-e)$ and $k_i\ge1$ slots in each class, write $u_s=w_i/k_i$ for a slot's mass. Use the unlooped finite complete blow-up on slots as the prefix, with all omitted slot pairs eligible as arbitrary events. Maximize $D^*(u)$, the total product $u_i u_j u_k u_l$ of every successful pair of **disjoint** slot edges. One is an original edge present and live after the other is inserted. Every order contributes each disjoint pair of originals exactly once during the prefix. One finite chronological DP uses the rest of the reward at the exact post-insertion state. Put
$$
 \epsilon(u)=\tfrac18\Pr[\text{at least two of four independent slot draws coincide,
 and pair }12\text{ or }34\text{ is original}].
$$
Then $D^*(u)\le q(w)\le D^*(u)+\epsilon(u)$, with $\epsilon(u)\le(3/4)\sum_i w_i^2/k_i$. In particular $\epsilon\le 3/(4k)$ with $k$ slots per type. All weights may be rational, and these assertions extend continuously to real weights. The same method applies to any finite triangle-free pattern of holes or internal originals.

For the lower bound, clone each slot, install each slot pair as a whole block in its order, and put within-slot edges last. Every triangle that could kill a credited disjoint edge would project to an already-present triangle. For the upper bound divide each class into equal slots, sample one vertex per slot, and restrict the actual order. A live original with four distinct endpoint slots remains live when its four endpoints are chosen. The reciprocal of that chance gives the product weight. Events on four distinct vertices with a slot collision are bounded by $\epsilon$, using eight descriptions of an unordered pair of unordered edges and at most one credited chronology. Thus the optimization allows every partial fill degree and internal activation pattern in the upper argument. The block order is used only as a feasible lower construction. Zero-mass slots may be deleted, or their suffix edges postponed to the end. Their originals alone cannot witness a triangle on a positive original. [Stratified proof](../global-structural-theory/WEIGHTED_TEMPLATE_THEOREMS.md) · [Weighted recurrence](../exceptional-vertex-rigidity/CERTIFICATES.md)

Here is an explicit finite rounding guarantee. Take the actual finite masses $w_i=n_i/n$ and let $K=\sum_i k_i$. Balanced integer slots differ in total variation from their ideal weights by at most $K/(2n)$. For two probability vectors at distance $\rho$, their common part has mass $1-\rho$. Products of four draws that extend beyond this common part have total mass at most $1-(1-\rho)^4$. A fixed order's disjoint score, and separately the collision allowance, change by at most this quantity divided by eight, hence by at most $\rho/2$. Taking maxima preserves this bound. At finite $n$ repeated actual vertices can add at most $h(2n-3)/n^4\le1/n$ to the upper count. The clone lower uses all choices in four distinct slots without error. Consequently
$$
 D^*(u)-K/(4n)\ \le\ Q^*(H_n)/n^4\
 \le D^*(u)+\epsilon(u)+(1+K/2)/n .
$$
Empty integer slots can be removed using the preceding extension argument. The bounds are uniform over all four masses, including sequences with widths tending to zero. Resolving a coefficient of $D^2$ this way would require $\epsilon=o(D^2)$ and $(K+1)/n=o(D^2)$, as well as an actual signed comparison of the finite optimum. Mere convergence gives no sign. The analytical arbitrary-order estimate handles the thin target directly. [Thin rectangles](DELAYED_FILL_CHARGING.md) · [Fixed widths](RECTANGLE_INTERLEAVING.md)

For a continuous parameter box, enclose its four masses componentwise between $l$ and $r$. Use the reference *unnormalized* masses at both corners, including in the fourfold sum defining the collision bound. Fixed disjoint-order scores are nonnegative polynomials, as is the collision error. This yields a lower bound at $l$ and an upper bound at $r$ without requiring the corner sums to be one. The weight-width difference in $D^*$ is at most $[(\sum r_i)^4-(\sum l_i)^4]/8$. Apply the same argument to a block-order lower bound. Fill-first values are monotone under padding each type: put all additional originals in the prefix and all additional fills in the fill epoch, then postpone new internal pairs until after the old order. The new vertices have only cross incidences and cannot witness an old cross original. Restriction gives the converse eligible-quartet error. The four archived boxes include the target and vanishing or almost complete neighborhoods. The small slot budgets do not establish the signed thin-rectangle estimate.

## 3. Fill-first grid, primal schedules, and continuous counterexamples

**PROVED — ANALYTICAL, RESTRICTED CLASS.** In unnormalized type units, put $h=ab-se$. The fill-first prefix and fill area is $h^2/2+hse$. On the internal clock let $x,y$ be the square roots of twice the installed edge masses in $A,B$. With all crosses present, a designated original survives precisely when both endpoints are internally inactive. At least $x,y$ class masses are active; choosing the active vertices from $X,Y$ first minimizes the remaining gap in the live rectangle. Thus the sharp simultaneous survivor upper is
$$
 L(x,y)=(a-x)(b-y)-(s-x)_+(e-y)_+ .
$$
At all checkpoints one can realize the bound by nested clique growth with hole vertices first on each side. This establishes the monotone path problem with reward $\int L(x,y)(x\,dx+y\,dy)$. The function is nonincreasing in both coordinates, and its coordinate Lipschitz constants are $b,a$. [Earlier fill-first theorem](../asymptotic-rigidity/COUNTEREXAMPLES.md)

Use $m$ equal radial slabs on each axis. A horizontal move out of $(i,j)$ represents the entire horizontal slab from $x_i=ia/m$ through $x_{i+1}$ and has event mass $(x_{i+1}^2-x_i^2)/2$. In the lower grid earn this mass times $L(x_{i+1},y_j)$, since the chosen full slab move with other coordinate fixed is feasible. In the upper grid charge it $L(x_i,y_{\max(0,j-1)})$. To see the upper, order all slabs by when the true path *starts* them. Once $j$ vertical slabs have started, at least $j-1$ have finished and their entire radius is installed. Throughout this horizontal slab the other radius therefore never falls below $y_{\max(0,j-1)}$. Simultaneous starts may be ordered arbitrarily. The vertical rule exchanges the roles. Maximizing by the two-predecessor recurrence includes the starting order of every continuous path, even if it interleaves the interiors of many slabs. For any one lattice order the difference of reward per unit event mass is at most $2ab/m$. The two optimized grids therefore bracket the complete fill-first optimum with width at most $ab(a^2+b^2)/m$.

The arbitrary-order bound also tries the earlier attainable whole-block constructions and retains their complete schedules. Those schedules are compared with the *upper* fill-first grid. The skew-aspect box is strictly separated even after accounting for all discretization and parameter uncertainty. The same interval upper-bounds arbitrary suffixes below $B_*$ by the independent slot test. [Closed counterexample box and its explicit schedule](COUNTEREXAMPLES.md) · [Machine certificate](four_class_certificates.json)

## Reproduction

From this directory use Python 3.10 or later and a C++20 compiler. The generating command compiles into a temporary directory; all inputs, absolute bounds, and witnesses are replayable without network access.

~~~sh
python -B rectangle_search.py
python -B verify_finite_orders.py
python -B rectangle_search.py --trace rect-4-6-1-1 --mode relative
python -B four_class_hierarchy.py four_class_boxes.json --check four_class_certificates.json
python -B verify_four_class.py
python -B verify_delayed_fill.py
~~~

The last command verifies rational comparisons and finite identities for the signed analytical proof. The two four-class replays use independent finite graph and forward/backward grid implementations; the closed strictly separated box also has a direct polynomial lower replay. Rational arithmetic or bounded integer arithmetic is used throughout. In the C++ program the state mask is at most 26 bits and $n\le30$. Every objective and the sums compared in its recurrence have absolute value at most $\binom{30}2^2$, safely within a signed 32-bit integer. Jumps in value under more general changes to non-step supports are outside the fixed-template weight bounds.

[Finite solver](finite_orders.cpp) · [Search driver](rectangle_search.py) · [Finite independent verifier](verify_finite_orders.py) · [Finite replay](rectangle_replay.log) · [Weighted solver](four_class_hierarchy.py) · [Continuous parameters](four_class_boxes.json) · [Independent box verifier](verify_four_class.py) · [Box replay](four_class_independent.log)

## Replays of the analytical thresholds and global bound

The cut-reassignment test exhausts all 6,227 labeled triangle-free graphs on two through six vertices and all 185,589 nontrivial cuts up to complementation on those graphs. It checks the neighborhood product, minority degree, number of vertices moved, new missing-edge count, and every new cross degree in integer units. The proof for arbitrary order is in the minimum-degree theorem. [Reassignment proof](MINIMUM_TOTAL_DEGREE.md) · [Exhaustive check](verify_reassignment.py) · [Output by graph order](reassignment_replay.log)

The patch arithmetic checks every numerical inequality at rational outer endpoints, including the aggregate charges incurred by a single late fill. The wider-patch verifier tests the simultaneous trim and its rectangular parameter boxes. The positive-column-degree verifier factors powers of the possibly vanishing degree $d$ before interval bounding. The multiscale and radial verifiers check their own continuous inequalities. The global driver recompiles both geometric box verifiers, supplies all certified caps, and integrates their rational time cells. [Patch arithmetic](verify_patch.py) · [Wider patches](verify_width_extension.py) · [Minimum column degree](verify_positive_column_degree.py) · [Global replay](verify_global_bridge.py) · [All commands](RESULTS.md)
