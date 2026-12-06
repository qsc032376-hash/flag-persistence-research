# XCIV continuation (Phase 90): whole-block obstruction and exact witness dominance

Scope: Q is the prefix-only original-edge lifetime objective, not finite Betti persistence. H is a triangle-free graph, all its edges inserted first, then any permutation of missing edges. Q=h(h+1)/2 + sum of live original edges after each suffix insertion. No global extremal bound is improved in this phase.

## 1. Whole-block scheduling is false

For a blow-up of a template F, a block consists of all missing edges between two classes, or all internal edges of one class. Consider the strongest whole-block restriction: any permutation of all nonempty blocks, with their internal orders optimized exactly.

At a boundary between blocks, every pair of classes is either completely joined or empty; each internal class is either a clique or independent. Consequently each original edge type is wholly live or wholly dead. A missing cross-class block between i,j can kill only original edges incident to i or j. Their killed neighbor sets are disjoint as edge types (ij is not an original type), and the number of lost edges per newly activated vertex on each side is constant throughout that block. The Phase 89 rectangle-expansion theorem thus computes the exact within-block reward: if the class sizes are a,b, the corresponding losses A,B, and the live count after the block L0, the reward is ab L0 plus the optimal sum of A(a-x)+B(b-y). For an internal block of size a, the corresponding exact optimum is binom(a,2)L0 + A sum_{r=2}^a (r-1)(a-r). To see this, s inserted internal edges require at least the least r with binom(r,2)>=s activated vertices, and clique expansion attains that bound simultaneously for all s. Internal blocks have no effect on original edge types not incident to their class. Therefore a subset DP over completed blocks, with these exact rewards, optimizes all possible whole-block schedules, including internal blocks anywhere in the order. The suffix can be omitted once no original edge survives.

`scan.py` compares this DP with the exact suffix-mask DP (previous phase C++ solver) on every ordered positive composition of n, for n=3..8 where applicable, for K2, P3, P4 and C5. It checks 209 profiles, 89 strict gaps (K2 6/27, P3 12/56, P4 41/70, C5 30/56), with 7982 block-subset states. This is not a scan of all triangle-free templates.

In particular for C5 weights (1,1,2,2,2), Q_block=138, Q_exact=142. Explicit witness with 0-based vertices and classes {0},{1},{2,3},{4,5},{6,7}: prefix is the blow-up of the five-cycle (13 edges, prefix reward 91). The suffix begins

    17,16,05,67,04,03,36,37,45,02,14,15,23,26,27

where ij denotes the edge {i,j}. The successive live counts are 11,10,8,6,6,3,3,3,1,0,0,0,0,0,0; they sum to 51. All 15 missing edges occur exactly once. The exact unrestricted optimum and block optimum are separately computed by the two DPs. The witness itself is independently scored by residual witnesses in dominance.py.

The obstruction persists asymptotically even for K2. Take equal masses p=q=1/2. Every whole-block suffix completes one side's internal clique before the other. Its normalized optimal value is 1/32 + q p^3/6 = 1/24. Instead expand a clique on 3p/4 of the first class, then complete the second class's clique, then complete the first. The prefix contribution is 1/32 and the normalized suffix contribution is

    q int_0^{3p/4} x(p-x) dx + (p/4) int_0^q y(q-y) dy
    = (1/16)(9/64+1/24).

The total is 131/3072, a strict increase of 1/1024. Choose sizes divisible by 8 or round the clique size; rounding and endpoint effects vanish asymptotically. Thus whole-block elimination cannot be a general proof strategy, even up to o(n^4). This does not disprove the complete-bipartite extremal conjecture or a more flexible interleaving theorem.

## 2. Exact residual witness dominance theorem

Let S be the set of already inserted suffix edges, U the remaining suffix edges, and L(S) the set of live original edges. An original edge uv dies exactly when some witness {uz,vz} minus H is fully inserted. Every witness contains at most two suffix edges. For distinct f,g in U, define f <=_S g to mean

    L(S union T union {f}) contains L(S union T union {g})
    for every T subset U minus {f,g}.

This is a *set inclusion*, not a cardinality comparison. It says f is no more destructive than g regardless of intervening insertions. Crucially, this condition is equivalent to testing only T empty and T={h} for all h in U minus {f,g}. Necessity is immediate. If sufficiency fails, some original e is dead after S+T+f but alive after S+T+g. Any witnessing triangle for its death must contain f, since it cannot already be dead after S+T. Its other missing edge, if any, is either already in S or some h in T. Restrict T to empty or {h}: the e death after f remains, and e remains live after g by monotonicity, contradicting one of the tests.

Exchange theorem: if f <=_S g and an order inserts g before f, exchange their two positions. At every step from the former position of g up to but excluding the former position of f, the inserted-edge set differs only by substituting f for g, and the live original edge set contains that of the old order. Before and after this interval the inserted-edge sets coincide. Hence score does not decrease. This remains true even when the two events are nonadjacent or belong to different class blocks.

The relation is a preorder (include reflexivity by definition). To prove transitivity for distinct f,g,h, suppose f <= g <= h. For T excluding f,h and not containing g, chain the comparisons of L(S+T+f), L(S+T+g), L(S+T+h). For T containing g, let R=T minus {g}. Use g <= h on the state with f added, then f <= g on the state with h added: L(S+R+f+g) contains L(S+R+f+h) contains L(S+R+g+h). Thus f <= h. All comparisons here are in the definition at the same S with allowed subsets T.

Collapse equivalence classes and retain a deterministic representative (e.g. the least edge index). A minimal class is one with no strictly safer class. There exists an optimal suffix whose first edge is a representative of a minimal class: if an optimal first edge is not minimal, choose a minimal edge safer than it and exchange positions. A representative equivalent to a minimal first edge can also be exchanged without cost. Apply recursively after each insertion. In particular it is exact to discard a candidate g if there is f distinct from g with f <= g and either g not <= f or f has smaller index. The comparison must be recomputed at the current state (the allowed suffix set and witnesses change). The DP only uses the next insertion reward |L(S+f)|. This yields an exact, rather than relaxed, suffix optimizer allowing all interleavings.

A special case: a missing edge absent from every residual witness of every live original edge is no more destructive than any other missing edge, so it can be inserted immediately. Merely causing no immediate death is not sufficient in general, because a later edge may complete a two-edge witness.

## 3. Verification

`dominance.py` independently computes live sets from triangle witnesses, uses the two small-subset comparisons, and tests all 88 connected triangle-free atlas graphs on 3..7 vertices against the previous exact C++ suffix-mask solver. Every optimum agrees. It visits 77973 states, checks 3295756 ordered dominance comparisons (including repeated comparisons), discards 463817 candidate branches at visited states and retains 200683. The full mask allocation sizes sum to 800870, which is not the actual unpruned state count. `ablation.py` therefore compares the *same Python DP* with dominance disabled and enabled: 635998 vs 77973 visited states, and 2283175 vs 200683 retained branches, all 88 scores identical. These counts include memoized terminal states and refer to the test family only; no general runtime speedup is asserted. The algorithm trades fewer recursion states for more local comparisons.

Reproduce with Python 3, NetworkX and a C++17 compiler:

    g++ -O3 -std=c++17 -shared -fPIC exact.cpp -o exact.so
    python scan.py
    python dominance.py
    python ablation.py

The prior `block_order.py` is included for its within-block schedule functions. CSV outputs and actual stdout are included. The whole-block proof and dominance theorem above are self-contained apart from the previously proven rectangle-expansion lemma (included in prior Phase 89). No independent academic review or Lean verification has been performed.

## 4. Open problem

This disproves an overly strong prospective reduction, and supplies a correct partial-order reduction for arbitrary interleaving. It does not prove that some strict improving vertex clone exists in every non-complete-bipartite graph. The next theoretical objective is to relate these exchange inequalities to the selective vertex-cloning inequality of Phase 88 (or develop a multivertex move), not to enforce contiguous blocks. The historical global upper/lower bounds are unchanged and not re-audited here.
