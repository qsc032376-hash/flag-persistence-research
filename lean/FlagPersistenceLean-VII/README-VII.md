# Lean-VII — macroscopic incompatibility of nested capacities

Scope: prefix-only lifecycle objective, arbitrary suffix orders. This is a theorem about prescribed live-target chains, not a universal bound on the optimal chain or the original persistent homology problem. No earlier analytical constants are needed for the following lifting theorem.

## 1. Exact lifting theorem for full-block targets
Let F be a triangle-free template on k vertices, with positive integer part sizes n_i. Let H be its complete blow-up, and let A_1 ⊇ ... ⊇ A_r be subsets of E(F). The target in the blow-up at stage j is the union of the full edge blocks corresponding to A_j. Let λ_j ≥ 0. Optimize the weighted sum of suffix edge counts over nested suffix states preserving each target. Write J_F^w for the analogous optimization on the base template, weighting each nonedge ij by n_i n_j. Then the exact optimum in H is

    J_H = J_F^w + sum_j λ_j sum_{i isolated in A_j} binom(n_i,2).

Proof: for an arbitrary feasible sequence, choose independently and uniformly one representative per part, using the same representatives at every stage. The induced cross-part sequence is feasible on F: if a selected template edge belongs to A_j, its representatives form an original live edge, which remains live on deleting other vertices. The expected weighted count of selected cross-part edges is the actual cross-part count, since each selected edge ij has probability 1/(n_i n_j) of being sampled. Thus the expected objective is bounded by J_F^w. An internal suffix edge in a part incident to a full live target block is forbidden: either endpoint together with any vertex of that adjacent part would make a triangle on a target edge. All other internal edges can contribute at most the displayed binomial sum. Conversely, take an optimal base sequence, insert all cross-part blocks chosen in that sequence, and insert every internal edge as soon as its part is isolated in the nested live targets. This is feasible: a triangle on a live edge with a witness in a third part would violate base feasibility; a witness in one of its own two endpoint parts would require a forbidden internal edge. The constructed sequence attains both terms simultaneously. QED.

This handles any number of prescribed macro snapshots and unequal part sizes. It is a finite exact theorem; no assumption that the unrestricted optimum has full-block targets is made.

## 2. A strict macroscopic gap on a path
Use template edges 01,04,12,23 (a P5 in order 4-0-1-2-3). Let A={01,04,23}, B={01,04}. The inclusion-maximal feasible cross-part suffix sets at A are {03,24} and {34}; at B they are {03,24} and {13,24,34}. This follows by checking all three possible third vertices for each live edge, or directly: at A, 02,13,14 are prohibited and 34 conflicts with both 03 and 24; at B, 02,14 are prohibited and 03 conflicts with 13 and 34. All listed maximal sets are feasible.

For equal part sizes r, static cross capacities are 2r^2 and 3r^2. At A every part is incident to a target, while at B parts 2 and 3 are isolated, adding 2 binom(r,2) = r^2-r internal edges. The two maximal nested alternatives have cross sizes (2,2)r^2 or (1,3)r^2. By the lifting theorem, for nonnegative λ,μ,

    C(A)=2r^2, C(B)=4r^2-r,
    J(λ,μ)=(2λ+3μ-min(λ,μ))r^2+μ(r^2-r),
    λ C(A)+μ C(B)-J(λ,μ)=min(λ,μ)r^2.

For λ=μ=r^2 and n=5r the loss is r^4=n^4/625. These weights are counts of order n^2, as in grouped snapshot objectives, not claims that the two stages are optimal death levels of the unrestricted filtration.

### Robustness under removing live requirements
Suppose A'⊆A_expanded, B'⊆B_expanded are nested, and D_A,D_B are their respective numbers of missing required original edges; write D=D_A+D_B. Sample one representative per part. The probability that any sampled full target edge at either stage is missing from its respective partial target is at most D/r^2 by the union bound. On the complement the base pair is feasible for the original full targets; on the bad event the unweighted cross-part count over both stages is at most 12. With λ=μ=r^2 the cross objective is therefore at most the full-target cross optimum plus 12 D r^2.

For each part incident to a full target at a given stage, choose an incident target block. A vertex with no partial-target edge incident has all r edges to that chosen neighbor missing. If z_i counts such vertices, sum_i r z_i ≤ 2 D_stage, since missing edges can be charged at most twice. An internal suffix edge is possible only between two such vertices, hence its excess capacity is at most sum_i binom(z_i,2) ≤ sum_i r z_i/2 ≤ D_stage. Parts originally isolated already had their full internal capacity. Across both stages the additional weighted internal objective is at most D r^2. Thus J_partial ≤ J_full+13 D r^2. Static capacities for partial targets are at least the full-target capacities, by monotonicity. It follows that the partial-target incompatibility gap is at least r^4-13 D r^2, and is at least r^4/2=n^4/1250 whenever D≤r^2/26. This is a robust region of prescribed targets, not an assertion about all possible live chains.

## 3. High-density unequal-part witnesses
Put part sizes (a,b,c,d,e), cross weights x=ad, y=ce, z=de, v=bd. Suppose x+y>z and v+z>x. Then the static cross capacities are x+y and v+y+z. The best joint value is the larger of (λ+μ)(x+y) and λ max(y,z)+μ(v+y+z); add the same internal term as for the separate static capacities. The exact gap is

    min(μ(v+z-x), λ(x+y-max(y,z))).

Choose λ=cd, μ=a(b+e), the difference in target sizes and the smaller target size, respectively. For (a,b,c,d,e)=r*(6,19,21,13,1), n=60r, the prefix density is 792/3600=11/50. Here x=78r², y=21r², z=13r², v=247r², λ=273r² and μ=120r². The gap is min(21840,21294)r^4=21294r^4, or 1183/720000≈0.00164305556 after dividing by n^4. This illustrates the scale of possible macro temporal improvements even above the previously reported necessary prefix density 0.1945. It does not improve the global upper bound, because we have not proved that an extremal schedule must pass through these targets or a comparable incompatible chain.

The exact integer scan of all 455126 positive ordered compositions of 60 found 264259 satisfying the two strict incompatibility conditions. The five density-threshold witnesses in dense_macro.csv maximize this particular gap formula over those compositions, with the stated λ,μ, not over all graphs or schedules. Each witness and 735 additional random qualifying weight/scale combinations were independently checked by nested suffix-mask DP on the base graph.

## 4. More general pair repair formula
For arbitrary nested targets A⊇B and a fixed later state T preserving B, form the family of completed singleton/two-edge witnesses of A in T. Let U be all singleton witnesses, and let K be the graph on T\U with edges the completed two-edge witnesses not intersecting U. The minimum number of deletions to restore A is |U|+τ(K), where τ is the minimum vertex-cover number: every singleton is mandatory, and after deleting them precisely the remaining pairs need a hitting endpoint. Removing this minimum set preserves B automatically. Thus

    J_{λ,μ}(A,B)=max_{T preserving B} [(λ+μ)|T|-λ(|U|+τ(K))].

The earlier adjacent-level formula is the case of one added original target edge, whose witnesses are disjoint. For a macroscopic difference A\B, the repair cost can be quadratic. The P5 example certifies a loss even after maximizing over T, which a repair cost bound for just one T would not establish.

## 5. Executed checks and status
- macro_capacity.py: 100 independent full-graph DP versus exact weighted base lifting checks, 1,309,262 stage-mask evaluations, 700 exact path weight/scale checks; no failures.
- dense_macro.py: 455,126 compositions, 264,259 qualifying; five exact density witnesses and 735 random exact weighted base comparisons; no failures.
- Robustness and arbitrary pair repair are proved above; no separate exhaustive test is claimed for these two statements.
- Five arithmetic Lean draft theorems added in Macro.lean (46 cumulative drafts). Graph lifting, repair and robustness are not yet formalized. `bash check.sh` was attempted and failed with exit 127 (lake not installed); zero new Lean kernel certifications. No external academic review, GitHub update, or coverage rescan. No numerical global upper-bound improvement is claimed.
