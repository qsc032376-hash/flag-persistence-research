# Lean-VI (research continuation): nested death-time capacities

Scope: arbitrary finite triangle-free prefix H, prefix-only lifecycle score Q, no assumption of complete or contiguous suffix blocks. This is a structural optimization theorem, not the global bipartite comparison. The earlier asymptotic identification with degree-one total persistence is a separate dependency, not audited here. The original published finite balanced conjecture was already contradicted in Phase III; the target now is the proposed unrestricted complete-bipartite asymptotic optimum B.

## 1. Layer-cake representation

Let E=E(H), m=|E|, R=E(K_n)\E, M=|R|. Let L(S) be the subset of original edges still in no triangle after S subset R has been inserted. L is antitone. For a suffix order with prefix sets S_j (0<=j<=M), define t_k=max{j: |L(S_j)|>=k}, k=1,...,m. The maximum exists because S_0 is empty. Then

    Q = m(m+1)/2 + sum_{k=1}^m t_k.

Indeed, by monotonicity the number of positive suffix indices j with at least k live edges equals t_k. The t_k are nonincreasing in k. This holds even if some suffix edges are initially nontriangular, because the objective counts only original edges.

For a prescribed live subset A of E, let c(A)=max{|S|: A subset L(S)}. For nested targets A superset B, define

    J(A,B)=max{|S|+|T|: S subset T subset R, A subset L(S), B subset L(T)}.

Trivially J(A,B)<=c(A)+c(B). It retains genuine temporal compatibility unlike independent static capacities.

## 2. Exact adjacent-level formula

Suppose A=B union {e}, e=uv outside B. For each z outside {u,v}, define the witness W_z={uz,vz}\E. Each W_z has one or two members and distinct z give disjoint nonempty W_z. Let d_e(T)=#{z: W_z subset T}. For fixed T preserving B, the largest subset S of T preserving e as well has size |T|-d_e(T). Necessity: one must remove at least one edge per completed witness, and the witnesses are disjoint. Sufficiency: remove exactly one edge per completed witness; no new witness becomes complete. Preservation of B follows by deletion monotonicity. Thus

    J(B+e,B)=max_{T: B subset L(T)} [2|T|-d_e(T)].

In particular c(A)+c(B)-J(A,B) is between zero and n-2, by evaluating at a maximizer for c(B) and using c(A)<=c(B). This upper bound matters: pairing only adjacent death levels can improve the full score bound by at most floor(m/2)(n-2)=O(n^3), hence cannot alone improve the leading n^4 constant.

## 3. Chain pairing upper bound

For any real order, choose the nested live targets A_k (size k) by sorting original edges in decreasing lifetime and breaking ties arbitrarily; A_k is contained in L(S_{t_k}). For any partition of the descending k=m,...,1 into singleton and adjacent-pair groups, bound the corresponding sum of t_k by the sum of c(A_k) and J(A_k,A_{k-1}) across groups. Maximize over full nested target chains. This is an upper bound for every order. For the partition taking pairs first, the recurrence on live subset A is

    F(empty)=0,
    F({e})=c({e}),
    F(A)=max_{e,f in A, e!=f}[J(A,A-e)+F(A-{e,f})].

The shifted partition takes one singleton first, then pairs, giving c(A)+max_e F(A-e). Take the smaller of the two global upper bounds. Add the prefix m(m+1)/2. Independent suffix-mask DP provides the exact reference. These relaxations need not be exact (see extended tests).

## 4. Multi-stage exact capacity via weighted independent set

Fix nested live targets A_1 superset ... superset A_r, listed in chronological order, and nonnegative stage weights w_i. Optimize sum_i w_i |S_i| over nested suffix sets S_1 subset ... subset S_r with A_i subset L(S_i). Construct a finite conflict graph: vertices are options (f,j), meaning suffix edge f first enters at stage j. At most one option per f, enforced by a clique. Omit an option if there exists a stage i>=j at which a singleton witness {f} of a required edge e in A_i would be completed. Connect two options (f,j),(g,l) if for some stage i>=max(j,l) a two-edge witness {f,g} belongs to a required edge e in A_i. Give (f,j) weight sum_{i>=j} w_i. Unchosen edges enter after all stages. The weight of a feasible independent set equals the stage score; all constraints are exactly the forbidden triangle witnesses. Conversely a nested feasible sequence selects these options and no conflicts. This proves exact equality with maximum weighted independent set. It is not a polynomial-time algorithm, and selecting the live target chain remains a combinatorial optimization problem.

## 5. Quantitative snapshot theorem

For 1<=r<=m partition the levels 1,...,m into r consecutive nonempty bins [a_j,b_j], widths w_j=b_j-a_j+1, maximum width W=ceil(m/r). For each actual suffix order, the lower sum sum_j w_j*t_{b_j} and upper sum sum_j w_j*t_{a_j} bracket the layer-cake sum. The two endpoint sums need not coincide.

Define U_r and L_r as the maxima of the upper and lower sums over all suffix orders. Both are exactly computable by maximizing the weighted sizes of r nested suffix sets with live-count thresholds respectively a_j or b_j (in descending order). For any suffix order use S_{t_k} as feasible snapshots; conversely any nested feasible snapshots can be realized by inserting successive differences, then appending remaining edges. The resulting t_k is at least |S_k|, proving equality of optima. For a single bin, the upper sum minus the actual sum is <=(w_j-1)(t_{a_j}-t_{b_j}); the actual sum minus the lower sum is bounded by the same quantity. The sum of the endpoint differences across disjoint bins is <=M by monotonicity. Taking maxima yields, writing q*=Q^*-m(m+1)/2,

    L_r <= q* <= U_r,
    U_r-q* <= (W-1)M,
    q*-L_r <= (W-1)M,
    U_r-L_r <= W*M.

The last bound follows because U(order)-L(order)<=W*M for every order and thus max U - max L <= W*M. Also U_r-L_r<=2(W-1)M. For r=m, all bins are singletons, and both optima equal q*. For m=0 the score is zero. The code uses equal-as-possible bins and computes both optima via subset-maximum transforms over the suffix mask universe: transition from T to S superset T at each stage. This costs O(r M 2^M) time and O(2^M) memory, excluding live-mask preprocessing. It is intended as a proof bridge and structural reformulation, not a computational acceleration over the usual exact suffix DP.

Normalized one-sided errors obey

    (W-1)M/n^4 <= mM/(r n^4) <= 1/(16r),

because W-1<m/r and mM<= (m+M)^2/4 <= n^4/16. Consequently r>1/(16 epsilon) suffices for a one-sided normalized approximation error below epsilon, uniformly in n. The result avoids contiguous-block assumptions and retains temporal interactions between macroscopically separated states. It gives no new numerical global upper bound unless the snapshot optimization is itself bounded uniformly across prefixes.

## 6. Executed tests

- `temporal_pairs.py`: 462 earlier cases from Phase 87 (labeled small graphs, random cases, named examples). Exact old static chain on 432, paired upper exact on 462; 30 strict improvements. 176,270 suffix states, 89,698 live-subset states, 3,797,120 candidate updates, 818 strict local pair improvements, 4,440 independent nested-state inequality checks; exact pair capacity independently enumerated for all n<=4 in the corpus. These are cases, not necessarily nonisomorphic distinct graphs.
- `extended_temporal.py`: 88 connected nonisomorphic graphs on 3–7 vertices plus 15 eight-vertex connected graphs with >=13 prefix edges. 103 cases; old upper exact on 75, paired upper exact on 79, strict improvement on 5; 24 residual gaps. 1,165,414 suffix states, 279,380 live states, 25,902,311 candidate updates. This explicitly refutes general exactness of the two-stage relaxation. Example graph6 E`EG, exact 38, paired upper 39. Existing exact references were independently reproduced.
- `snapshot.py`: 15 cases, 52 bracket comparisons, 15 full-stage equalities. The tested cases also happened to satisfy the stronger empirical gap <=(W-1)M; this is not claimed as a general theorem. Use the proven per-side bound in subsequent work.

The source data from earlier phases are included. No coverage rescan, GitHub update, external academic review or improved global extremal constant.

## 7. Lean status

Six new draft arithmetic lemmas in `FlagPersistence/Temporal.lean`; total 41 named theorem drafts. They do not formalize the graph-to-independent-set equivalence, the witness matching argument, or the optimization over chains. Local `bash check.sh` failed with exit 127: Lake unavailable. No kernel certification. Reproduce the tests with `python temporal_pairs.py`, `python extended_temporal.py` (NetworkX), `python snapshot.py` (NetworkX). For Lean, use the existing pinned toolchain and build instructions.
