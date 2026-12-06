# Phase LIII–LIV — Exhaustive C5 suffixes and monotone activation-capacity certificates

Research draft. Two completed steps: (i) exact unrestricted suffix optimization for 26 representatives; (ii) a proved polynomial-state relaxation, used to certify all positive C5 integer blow-ups on 5–11 vertices against the best complete bipartite lifecycle score. Not a solution of the unrestricted asymptotic symmetric perturbation problem, nor a finite Betti-number theorem. No external or Lean review.

## 1. Exact exhaustive search

Let H be a C5 blow-up with five positive integer class sizes w_i, cyclic indices modulo 5. Let h=|E(H)|, M=binom(n,2)-h, and R be the M missing edges. H is maximal triangle-free: every missing edge already has a common neighbor in H. Thus no added edge can ever be live (live means contained in no triangle). Only original H edges contribute after the prefix. Let T(S) be the number of H edges live in H+S, for S subset R. With inclusive prefix-end convention, V(R)=0 and

    V(S)=T(S)+max_{f in R\S} V(S+f),
    Q_H=h(h-1)/2+V(empty).

The recurrence is exact by backward induction and includes all suffix orders. For each e=uv in H, a common neighbor w either forbids a single suffix edge (when the other edge to w is in H), or forbids the simultaneous presence of a pair of suffix edges. The allowed subsets are independent sets in the resulting conflict graph on the non-forbidden suffix edges. Enumerating these sets for each e gives exact T(S), without checking triangles afresh in every graph. States with T(S)=0 have V(S)=0 by monotonicity. `exact.cpp` scans masks in decreasing order; the dense state count includes zero-live states, on which no successor optimization is needed. Its 16-bit DP entries are safe for these n<=11 runs since Q<=binom(n,2)^2/2+binom(n,2)/2<2^16. Only positive compositions up to the dihedral symmetry are needed.

For K_{p,q}, every suffix edge is internal to one side and already triangular. With i internal edges on a side, at least k(i) vertices are active, where k(0)=0 and k(i)=min{k:binom(k,2)>=i} for i>0. Growing a single clique one vertex at a time attains the minimum at every i. Live cross edges are exactly the pairs of inactive vertices. Therefore the optimal suffix is an exact two-dimensional DP on i,j with live count (p-k(i))(q-k(j)), with prefix-end counted once. Maximizing over p gives the comparison value. This is a lifecycle calculation, independent of the finite Betti formula in Phase V.

`exact.csv` covers all 20 dihedral representatives n=5..9 plus five of the 16 at n=10 (missing-edge cap 25). `target11.csv` covers the single n=11 case not excluded by the new profile algorithm. Combined exact state spaces: 690,366,752 masks; 53,100,124 have a positive live count. All 26 exact optima lie below the best bipartite optimum, including the n=11 (1,1,1,4,4) instance 551<575. In the 26 cases, also below the best of the five canonical bipartite cuts. No claim that all n=10 or n=11 cases were solved exactly; the rest are covered by upper bounds below.

## 2. Monotone activation-capacity theorem (finite)

For each class i, let x_i count vertices incident to a suffix edge within class i or toward class i+2. Let y_i count vertices incident to a suffix edge within class i or toward class i-2. Both counts are nondecreasing. Write the profile z=(x_0,...,x_4,y_0,...,y_4). Let

    C(z)=sum_i x_i*y_{i+2} + sum_i binom(min(x_i,y_i),2),
    L(z)=sum_i (w_i-x_i)*(w_{i+1}-y_{i+1}).

At every state after j suffix edges, j<=C(z): each chord i,i+2 uses the corresponding activated sets, and every within-class edge has both endpoints in the intersection of the two activated sets. T<=L: for an original i,i+1 edge, an activation of its first endpoint in direction +2 or within its class, or of its second endpoint in direction -2 or within its class, creates a triangle using original edges. Other triangles may kill more, so L is an upper bound. C is nondecreasing and L nonincreasing in every coordinate.

Let P be a unit-step monotone lattice path from the zero profile to (w,w). Define its score W(P)=sum over steps z->z' of (C(z')-C(z))*L(z'). Then

    Q_H <= h(h+1)/2 + max_P W(P).                              (1)

Proof: take any real suffix and refine its profile sequence to a unit-step path, splitting simultaneous activations into arbitrary coordinate increments. At each path state assign C(z')-C(z) artificial slots, with score L(z'). There are exactly M slots because C(0)=0 and C(w,w)=M. The j-th actual edge insertion, whose post-insertion profile is z_j, has j<=C(z_j). Consequently the j-th artificial slot occurs no later on the refined path than z_j. Its score is at least L(z_j), which bounds the j-th actual live score. Sum over j, then add the inclusive prefix score. This argument also covers insertions with unchanged profiles. It does not assert that every artificial slot or profile corresponds to a legal graph event. QED.

The max is computed exactly by

    D(0)=0,
    D(z)=max_{i:z_i>0} [D(z-e_i)+(C(z)-C(z-e_i))*L(z)].

There are prod_i(w_i+1)^2 states, at most (n+1)^10, with ten predecessor choices. `activation.cpp` uses an exact integer increment formula for C. This improves on independent time-wise activation boxes by enforcing monotonicity, but remains a relaxation.

## 3. Certified finite coverage

`profile_grid.csv` enumerates all 347 positive dihedral representatives n=5..15. It evaluates 78,522,797 profile states, obtains 309 strict certificates. Combining with exact search certifies 311/347, including all 62 representatives n=5..11. There are 36 unresolved representatives n=12..15, not counterexamples. Additional hand-picked larger instances are in `profile.csv` (one n=25 balanced run is explicitly skipped, upper=-1). For example (4,4,4,4,4) on 20 vertices has upper 5844 < bipartite 6533; (7,8,3,3,3) on 24 vertices has upper 13402 < 13664. Near-degenerate tests (16,21,1,1,1) on 40 vertices have upper 109819 > 107851, so the method does not yet certify the small-t symmetric direction. This is a change of strategy from restricted exchange lemmas, not their unconditional completion.

## 4. Continuous-weight extension

Let positive rational masses w_i/W sum to one, where w_i are integers and W=sum w_i. Use the continuous capacity C_c with min^2/2 in place of binomial, in integer mass units. Use the same L. Round the real mass profile down coordinatewise to a grid state z; use U(z)=min(z+1,(w,w)) for the upper corner. Thus true capacity <=C_c(U(z)) and true live mass <=L(z). Along any rounded profile path, the same artificial-slot argument in continuous mass units applies (or, on n multiples of W, apply the capacity inequalities with an O(1/n^2) discretization of slot lengths). Put

    D_c(0)=C_c(U(0))*L(0),
    D_c(z)=max_i [D_c(z-e_i)+(C_c(U(z))-C_c(U(z-e_i)))*L(z)].

Then limsup Q_H/n^4 <= [h^2/2+D_c(w,w)]/W^4. For arbitrary integer sizes converging to the prescribed weights, rescale each profile coordinate by the ratio of its limiting class mass to its actual class mass. The normalized capacity and live errors are uniformly o(1), so at most o(n^2) event slots need extra mass and the normalized score changes by o(1). The proof does not require an actual finite graph realization for every profile. `continuum.cpp` doubles all capacities to use integers. At equal weights w=(5,5,5,5,5), the exact bound is 33902/781250=0.04339456<0.0437272, the previously certified complete bipartite lower bound (Phase VII). This is an independent verification route for equal weights, not an improvement on Phase XI's stronger equal-weight bound 0.041101953125. Other tested rational weights in `continuum_extra.csv` are not certified by this coarse grid. The continuous grid is a valid upper-bound method, not a proof for all weight vectors.

## 5. Reproduction

Run `bash reproduce.sh` in this directory. The target n=11 exact run uses about 1.5 GiB of array memory. Largest continuous grid uses about 230 MiB. `verify.py` independently recomputes direct adjacency subset DP for all five representatives n<=7, generic capacity DP for those same cases, and the resolution-2 continuum numerator. It verifies complete dihedral coverage n=5..15 and combines certificate sets with exact arithmetic. The run log is `verification.txt`. `profile.csv` and continuum inputs are explicitly reproduced by the script. No new global extremal interval, no proof for arbitrary symmetric C5 t->0, no GitHub update, no Lean certification or external review. The main remaining issue is sharpening the profile relaxation near two large adjacent classes (including two-chord triangle losses) and connecting that to the earlier local exchange approach.
