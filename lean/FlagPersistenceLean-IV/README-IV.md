# Lean-IV: joint order repair and class refinement

Scope: the objective in this report is the continuous block construction from Phase 93 and Lean-III. Every interclass nonedge is filled in a contiguous block, its internal activation schedule is optimized, and all same-class edges are inserted last. This is a realizable construction, not an upper bound for arbitrary interleaving. All weights in the certificates are positive and sum to one. The global extremal conjecture remains open in this project.

## Exact dynamic programming over all interclass block orders

Let H be a triangle-free template with at least three positive-weight classes. The missing interclass blocks form E0. For S subset E0, let L(S) be the original template edges which are still triangle-free in H+S, and write W(L)=sum_{ij in L} w_i*w_j. At block boundaries these are exactly the surviving original edge types in the blow-up. For f=ij not in S let a=w_i, b=w_j, and let A and B be the masses of original neighbors at i and j, respectively, killed by f. Every edge type dying at this block has an endpoint in f (a triangle completed by f contains f). Its death occurs when that endpoint is first activated by an edge of the block. Let I(a,b;A,B) be the optimized internal reward of Phase 89 / Lean-III (integral of max(A*x,B*y) on [0,a]x[0,b]). Then

    R(S,f)=a*b*W(L(S+f))+I(a,b;A,B).
    V(E0)=0,
    V(S)=max_{f not in S} (R(S,f)+V(S+f)).
    best block score = W(H)^2/2+V(empty).

The two sides of the recurrence are equal by induction on the number of unfilled blocks. All original edges are dead after the last interclass block because at least three positive classes exist. Internal edges appended at the end contribute zero. Thus the algorithm computes the exact maximum in this restricted family in O(m*2^m) transitions, m=|E0| (each reward requires additional finite template work). `order_dp.py` uses exact fractions, with triangle witnesses encoded as bitmasks. It compares the result to a separate simulation of the order with the previous `transfer.py` implementation. `transfer_reference.py` is that implementation, included to make this directory self-contained.

## Exchange identity

For two missing blocks f,g, define L0=L(S+f+g), X=W(L(S+g)\L0), Y=W(L(S+f)\L0), p=w_i*w_j for f, q for g. Let I_f(S) denote f's optimized internal reward at state S. The difference (f then g) minus (g then f) is exactly

    p*Y-q*X+I_f(S)+I_g(S+f)-I_g(S)-I_f(S+g).

This follows by expanding the two rewards and cancelling (p+q)*W(L0). It incorporates synergy of the two death-witness sets, since X and Y are determined by the joint final state. If the internal rewards are independent of the order, then p*Y>=q*X suffices for f-first. This is a criterion for the contiguous-block family, not an arbitrary suffix exchange theorem. It does not establish the existence of a beneficial exchange in every nonbipartite template.

## Repair of the Phase 93 local maximum

Template edges 01,04,05,12,23,34,35. Old order 02,13,14,24,03,15,25,45. The exact center weights are the Phase 93 rational vector with denominator 10^12. The new order is 02,13,24,14,03,45,25,15. Exact DP over 256 states gives old value 0.03599058093056629 and new value 0.036076361697036693. All 8! permutations independently match the DP maximum. See trap_certificate.txt for fractions.

The entire former certified neighborhood of radius 10^-6 in free coordinates is improved, not just its center. Every fixed-path construction has nonnegative quartic coefficients, so the reoptimized score for any fixed order is coordinatewise nondecreasing and degree-four homogeneous (it is a supremum of those fixed-path constructions). Write eta=1/40000. The first five coordinates of any point v in the old ball differ from the center w by at most 10^-6, and the sixth differs by at most 5*10^-6. Exact rational checks show these bounds are <=eta*w_i. Consequently

    G_new(v)-G_old(v) >= (1-eta)^4 G_new(w)-(1+eta)^4 G_old(w) > 78/10^6.

The last inequality is an exact fraction comparison, recorded in joint-verification-IV.txt. This rules out the former fixed-order stationary point as a local maximum of the envelope of all orders, even though it is a local maximum within its original order. More generally, an active branch of a locally maximal envelope is itself locally maximal on the same comparison region. The envelope may not be differentiable, so one cannot simply apply a single Hessian condition to it.

## Alternating optimization and class refinement

`joint_repair.py` alternates exact optimal order DP with SLSQP proposals for the weights. All accepted rationalized weight improvements are verified using Fraction; no global optimality or local stationary certificate is inferred from SLSQP. Two rounds were executed. The accepted value increased to 0.03642976046169706; the second round did not increase it above the stopping tolerance. Next `split_repair.py` bisects each of the six classes in turn into two twin classes with identical prefix neighbors, keeping total mass and the original blow-up prefix graph unchanged. This permits additional order flexibility. Each refined template is solved exactly by the same block-order DP. Four of six splits improve; splitting class 4 produces 0.0373678967874857, a gain of 0.000938136325788641 over the alternating result. The two remaining splits actually reduce the optimum in the restricted family; refinement is not guaranteed monotone when each refined block must be contiguous and internal edges remain last. This does not contradict monotonicity of the unrestricted objective, whose feasible filtrations are unchanged by relabeling the classes. The improved constructions are still below the existing bipartite benchmark. No global upper bound is improved.

## Lean source and reproducibility

Seven new theorem drafts in `FlagPersistence/JointOrder.lean` formalize the algebraic adjacent exchange, independent-block comparison, monotone repair chain, active branch property, uniform gap comparison, exact rational neighborhood arithmetic and rank-one quadratic correction. The graph-to-reward derivation, DP correctness, coordinatewise monotonicity, Hessian derivative identification, and graph construction are not yet connected to Lean. The project contains 28 named theorem drafts in total; no compiler is installed and `check.sh` again exited 127 (build-attempt-IV.txt). None are claimed as Lean-verified. No new GitHub repository or external review was performed.

Reproduce: install Python 3 and networkx, numpy, scipy; run

    python order_dp.py
    python joint_repair.py
    python split_repair.py

For Lean use the included lean-toolchain and lakefile.toml, then `lake update`, `lake exe cache get`, `bash check.sh`. Numerical optimization is only a candidate generator; verify all accepted scores with exact fractions. Logs and CSVs include all executed checks. This phase checked 40 independent small-template exhaustive permutation maxima, 2082 exact adjacent-exchange identities, all 40320 permutations of the six-class trap, and 20480 split-template DP states. These are separate from prior phase's tests.
