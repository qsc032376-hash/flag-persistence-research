# Lean-XXXVIII — Exact live-support quotient for prefix lifetime optimization

Scope: arbitrary triangle-free prefix H, arbitrary suffix, prefix-only lifetime objective Q*. This is an exact finite reduction, not a new global asymptotic upper bound or an exact Betti-persistence algorithm. It is independent of the restricted optimum and transfer theorem. It complements XXXVII's inexact block-path relaxation.

## 1. Inert-edge saturation

At any suffix state J let L be the set of original H edges still in no triangle in J; U is the union of their endpoints and W=V minus U. Future live sets are subsets of L. A missing pair f with both endpoints in W cannot belong to any triangle containing an edge in L, because two different edges of a triangle must share a vertex. Therefore moving f to the beginning of the remaining suffix does not change the live set at any retained event: the only additional edge present is f and it cannot create a triangle containing any currently or subsequently live original edge. Its own reward weakly increases, since the live count is nonincreasing. Repeating the move shows that all missing W-W pairs can be inserted immediately, before any next relevant event, in some optimal continuation. These insertions each earn |L|. Apply this exchange again whenever U shrinks. Hence there is an optimal order saturated after each relevant event: all pairs among vertices outside the current live support are present. At L empty the remaining reward is zero.

## 2. Exact quotient state

At a saturated state keep (s,G,L,c), where s=|U|, G=J[U], L is the protected original live graph on U, and c(T) counts inactive vertices whose neighborhood in U is exactly T, for T subset U. Order the active vertices and relabel them consecutively on restriction. Every inactive vertex has a neighborhood independent in L, or it would witness a triangle containing a live edge. The sum of c(T) is n-s. All inactive-inactive pairs are present by saturation. No other original H data is needed: an original edge that has died never becomes live again, and an edge not in H never earns prefix-only reward.

Only two kinds of insertion remain:
  (i) an absent pair within U, inserted in G;
  (ii) a vertex u in U and a type T not containing u with c(T)>0. Decrement c(T) and increment c(T union {u}).
Every representative of a type gives the same future quotient state. Given updated (G',c'), L' consists of edges in L with no common neighbor in G' and no type T of positive multiplicity containing both endpoints. This determines the live set exactly: every possible witness is either active or inactive.

Let U' be the support of L' and Z=U minus U'. Before restriction the newly inert missing pair count is
 F = number of missing pairs within Z in G' + sum_T c'(T)*|Z minus T|.
These are all newly inert omissions: old inactive pairs already form a clique. Saturate them for reward F*|L'|, without killing any live edge. Restrict G' and L' to U', project every old type to T intersect U', and add for each z in Z one inactive vertex with type N_G'(z) intersect U'. Relabel the new active vertices consecutively. This gives the next quotient state q'.

## 3. Exact Bellman equation

For quotient state q, define V(q) as optimal residual reward from this saturated state. If L is empty put V(q)=0. Otherwise
 V(q)=max over the above admissible moves of [(1+F)*|L'| + V(q')].
The +1 is the relevant insertion, F is the saturated inert batch, and the post-insertion live count is used throughout. The recurrence terminates because the number of missing pairs strictly decreases (it is recoverable from G and c). To prove exactness, induct on this number. By section 1, an optimal continuation can start with one relevant insertion followed by all newly inert insertions. All choices of relevant insertion are represented, and section 2 gives their exact rewards and new states; induction gives the upper inequality. Conversely, every transition lifts to an actual missing pair, every inert batch can be inserted, and the induction hypothesis supplies a realizing continuation. Thus the maximum is attained. In particular if the initial triangle-free H has h edges and r isolated vertices,
 Q*(H)=h(h+1)/2 + h*binom(r,2) + V(q_H),
 where q_H is the quotient after initially saturating the isolates. The empty prefix has zero score. There is no restriction that suffix edges must create triangles.

## 4. State count and matching-sensitive parameterization

Let s0 be the number of initially nonisolated vertices; s never exceeds s0. A labeled active pair has at most three statuses (absent, present and not live, live). For each possible active graph pair (G,L), let I(L) be the number of independent sets of L, including the empty set. The inactive histogram is a weak composition of n-s into I(L) bins. Therefore an upper bound for the number of quotient states, even when memoizing across all initial prefixes of size n, is
 sum_{s=0}^{s0} 3^{binom(s,2)} * binom(n-s+2^s-1,2^s-1).
This is crude and includes impossible states. For fixed s0 the algorithm is polynomial in n, with degree potentially exponential in s0, not a fixed-parameter tractable (FPT) running time claim. More precisely at a fixed (G,L) the histogram count is at most binom(n-s+I(L)-1,I(L)-1). If L has a matching of size nu, at most three choices are possible on each matched pair in an independent set, and two on each remaining vertex, hence I(L)<=3^nu*2^(s-2nu). This refines the histogram bound. For dense prefixes s0 can be n, so neither estimate is a polynomial bound uniformly in n.

This compression is exact even with macroscopically concentrated missing rectangles, arbitrary internal original edges, or isolated vertices. It is not a proof that such prefixes are asymptotically suboptimal. It is also not a finite reduction of Betti persistence, since triangles can carry nontrivial homology in the residual graph even when the original live count is zero.

## 5. Executed exhaustive and sampled comparisons

Ran the companion Python standard-library verifier against independently implemented labeled full-suffix subset DP. Counts include the initial and terminal memoized states; quotient memoization cleared for each prefix. No isomorphism elimination among prefixes. Every nonempty labeled triangle-free H on n=3,4,5, and all labeled triangle-free H on n=6 with at least 6 edges, were tested.

n | graphs | raw subset states | quotient states
3 | 6 | 18 | 18
4 | 40 | 572 | 234
5 | 387 | 42144 | 8395
6 | 2335 | 981760 | 126527
Total | 2768 | 1024494 | 135174

All optimum values agreed. The overall state reduction is 86.805779%, factor 7.5791. This is a state-count comparison, not a wall-clock speedup claim. The largest compression ratio in the exhaustive sample was 512/11 for a single-edge H on five vertices; among the dense six-vertex cases it reached 128/4. In addition, the seeded larger-graph script greedily constructs maximal triangle-free H, rejects duplicates or too-sparse prefixes, and compares both solvers for 24 labeled seven-vertex and 12 labeled eight-vertex graphs:
7 | 24 | 42496 | 1512
8 | 12 | 462848 | 7209
All 36 sampled optima agreed. The largest observed ratios in these two samples were 2048/13 and 4096/19, respectively. These are deterministic samples, not exhaustive enumerations for n>=7. Actual console outputs are in results.txt. Tests supplement the analytic proof; the quotient recurrence does not depend on numerical evidence.

## 6. Remaining work

This is an exact finite algorithm and a rigorous memory reduction by exchange and symmetry, not a global leading coefficient proof. Need exploit the histogram and support dynamics at normalized scale; a direct enumeration of active graphs still has exponential cost. The inactive-neighborhood type constraint is a potential route for sharpening continuous multistage upper envelopes. No claim that Q_n/n^4 is bounded by B*, no improved unconditional asymptotic constant, no Lean kernel verification, no peer review or originality certification. Main only; collaborator branches untouched.
