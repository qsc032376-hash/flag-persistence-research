# Rectangle repair XIX — connected macroscopic obstruction and death-clock release

Scope: Q*(H) is the prefix-only lifetime objective from XVIII, not the original total Betti persistence conjecture. No new unconditional global bound or Lean kernel certification. Source: ../rectangle-repair-XVIII/PROOF.md.

## 1. Connected blow-ups refute fixed-cut monotonicity even asymptotically

Let H be the blow-up of A-B-C-E, with positive integer class sizes a,b,c,e. Its original cut is (A union C, B union E). Let J be K_{p,q}, p=a+c, q=b+e, and h=ab+c(b+e).

An explicit suffix for H first inserts all B-E edges and all E-E edges, and then the remaining suffix arbitrarily. Every original A-B edge stays triangle-free throughout these first be+binom(e,2) events: its A endpoint still has neighbors only in B, while its B endpoint has no neighbors in B. Therefore

  Q*(H) >= binom(h+1,2)+ab[be+binom(e,2)].                  (1)

For J, a vertex incident to an internal edge immediately loses all its original cross edges. At the j-th internal insertion within the p-side, at least k vertices have been activated, where k is the least integer with binom(k,2)>=j. Hence its reward is at most q(p-k), independent of the interleaving with the other side. Sum over the two sides, using sum_{k=2}^p (k-1)(p-k)=binom(p,3), to get

  Q*(J) <= binom(pq+1,2)+q binom(p,3)+p binom(q,3).        (2)

These bounds are exact inequalities for finite graphs; no assumption of contiguous blocks or conjectured bipartite optimal schedule is needed.

Set (a,b,c,e)=(25,487,1,487)r for any positive integer r. Subtraction of (2) from (1) gives

  Q*(H)-Q*(J) >= 487 r^2 (1111246 r^2+119475 r-283)/6 > 0.

The coefficient after division by n^4 and r->infinity is 270588401/3000000000000 > 0.00009019. Both graphs are connected, and all four classes have fixed strictly positive limiting proportions. This is not a counterexample to the conjectured best complete bipartite extremizer. It rules out a general fixed-original-cut comparison, including any universally nonnegative same-cut minimum-cut repair certificate from XVIII.

More generally in normalized masses let a=x, c=epsilon*x, b=e=(1-(1+epsilon)*x)/2. The limit of (1) divided by n^4 is h^2/2+ab(be+e^2/2), and (2) gives (pq)^2/2+(q p^3+p q^3)/6, with h,p,q interpreted as normalized masses. Their difference has derivative at x=0 equal to 3/16-(1+epsilon)/6=(1-8epsilon)/48. Consequently for every fixed 0<epsilon<1/8 there exists x0(epsilon)>0 such that all 0<x<x0 produce a strict asymptotic obstruction. Rational approximations and integer rounding change neither strict inequality in the limit.

The explicit family is easily handled by a DIFFERENT cut: take K' with sides A union B and C union E, of sizes 512r and 488r. The trivial bound Q*(H)<=h binom(n,2) holds since no event scores more than h. The prefix alone of K' exceeds this bound by 24639510368 r^4+6574500 r^3+124928 r^2>0. Thus the example motivates repartitioning, but does not obstruct the best-cut statement. It is low-density (h/n^2=0.013149), so it is not a candidate near the previously claimed global maximum.

## 2. Death-clock release theorem

Let H subset J be triangle-free prefixes, P=J minus H, D=|P|, and pi be a full original suffix. Denote its length m and original rank t(f) (1-based). L(k) is the number of original H edges live after k insertions, L(0)=h. Let d(e) be the first original suffix rank at which e in H dies, or m+1 if it never dies. For each f outside J define W_f to contain every e in H for which e,f,p form a triangle with some p in P. Choose any protected subset U of H. Assign

  r(f) = max({t(f)} union {d(e): e in W_f intersect U}).

Promote P into the prefix, and sort the remaining events by increasing r(f), breaking ties by original rank. A threatened edge cannot survive to m+1 since its witness is present in the final complete graph, so all release ranks are at most m.

Claim: after processing event f at release rank k, every e in U with d(e)>k remains live. Indeed all inserted non-J edges have original ranks at most k. If a new triangle killed e but did not exist originally at time k, one of its other edges must be a promoted patch edge. Both cannot be in J, by triangle-freeness of J. The other is an inserted non-J event g with e in W_g; then r(g)>=d(e)>k, a contradiction. Original triangles cannot kill an originally live edge either. This argument applies even in the middle of a tied release group.

Write Z=sum_{p in P}(h-L(t(p))). Let N=sum_{f outside J} L(t(f)) and B_P be the actual sum of live promoted edges after each repaired suffix event. The constructed score satisfies

  Q(J,repair)-Q(H,pi) >= D(D+1)/2 + Z - N
                           + sum_{f outside J} |{e in U : d(e)>r(f)}|
                           + B_P.                         (3)

The prefix gain minus removed patch-event rewards is D(D+1)/2+Z, exactly as in XVIII; the guaranteed protected old-edge rewards follow from the claim, and the promoted-edge rewards are disjoint additional contributions. Unprotected and resurrected old-edge rewards are nonnegative and are not counted. B_P can be computed directly, or omitted for a cheaper lower bound.

For U=H the old-pair delay cost is exactly sum_f [L(t(f))-L(r(f))]. Unlike the retain-then-append scheme in XVIII, this permits releasing each event as soon as all threatened protected edges have originally died, not just at the end. Choosing U=empty replays the unpatched events in their original order. One can greedily remove edges from U when the actual constructed score improves; this is a heuristic, not a global optimization theorem. Always retain the best of the old and new repairs, because neither dominates the other pointwise.

## 3. Executed independent checks

The local Python/NetworkX run of release.py using previous.py (a copy of the XVIII verifier) reported:

- 300 seeded random patch instances; all release guarantees and score inequalities passed.
- All-protected release lower bound strictly exceeded XVIII minimum-cut lower bound in 211 cases; constructed actual gain was strictly higher in 71.
- Greedy protection removal improved actual gain in 17 cases.
- One nonpositive previous lower certificate became positive; one nonpositive previous constructed gain became positive after the new method.
- All 35 ordered positive P4 compositions on 4..7 vertices independently optimized via exact subset DP. Release certificates strictly positive in all 35; 10 stronger lower bounds than minimum cut, but zero strictly better actual gains.
- No assertion failures. These are finite tests, not an arbitrary-weight proof.

The explicit obstruction is certified by (1)-(2), not by extrapolating tests. obstruction.py checks its exact integer arithmetic at several scales and reports the exact limiting rational gap.

## 4. Remaining goal

The unrestricted same-cut inequality is false, even for connected positive-weight P4 blow-ups. The appropriate remaining task is to establish some alternative complete bipartite cut/structural comparison for every candidate extremal prefix (or a direct global inequality), with special attention to the high-density regime. Neither the release certificate nor the old min-cut certificate has been proved universally sufficient after optimizing over cuts. No resolution of XCIV/XCV or of the homological reduction is claimed.
