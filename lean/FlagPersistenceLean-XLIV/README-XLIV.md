# Lean-XLIV — Two-suffix triangle constraints and strengthened closure dual

Scope: arbitrary triangle-free prefix H, arbitrary suffix, prefix-only Q*. All finite statements below are unconditional. Template integral comparisons import the earlier static envelope and XLI degree-profile bound. No new unrestricted leading constant.

## 1. Exact integer state formulation

Let M be the original nonedges and E the original edges of H. For a state J containing H, let x_f indicate f in J for f in M, and y_e indicate that e in E lies in at least one triangle of J. Put j=sum x_f, q=sum y_e. A triangle of J has at most two original edges. If two are original e,e' and f is missing originally, impose x_f<=y_e and x_f<=y_e'. If just e is original and f,g are missing originally, impose x_f+x_g-y_e<=1. A triangle with no original edges imposes nothing. For binary x,y these constraints are equivalent to y containing all original deaths in the graph defined by x: each completed triangle containing an original edge forces that edge's indicator to one, and every such death has a witness among these constraints. Hence for lambda>0, maximizing sum x-lambda sum y over binary feasible vectors gives exactly max_J (j-lambda*q), because unnecessary death indicators can be removed without violating any constraint. Every J is reachable by arbitrary suffix insertions.

## 2. Uniform weighted closure certificate

Relax all indicators to [0,1]. Write K for the polytope of the first (two-original-edge) inequalities and box constraints. It is integral: for any z in K and a uniformly chosen threshold t in (0,1], select variables with value at least t. Every threshold set respects the closure implications, and its expectation is z. Conversely every closed indicator satisfies the inequalities. Thus linear optimization over K is a maximum-weight closure, including arbitrary signed vertex weights.

For every one-original-edge triangle T=(e;f,g), take a nonnegative rational multiplier mu_T. Subtract mu_T*(x_f+x_g-y_e-1) from the objective. For all feasible states this only increases the objective. Therefore
 j-lambda*q <= sum_T mu_T + max_{(x,y) in K} [sum_f (1-sum_{T containing f}mu_T)x_f + sum_e(-lambda+sum_{T with original edge e}mu_T)y_e].
The right-hand maximum is exactly a min-cut computation: use source arcs for positive weights, sink arcs for negative weights, and implication arcs f->e for the two-original-edge witnesses, of capacity larger than the sum of absolute weights. Choosing all mu=0 recovers XLIII. Minimizing over nonnegative multipliers gives exactly the strengthened LP optimum by linear programming duality (or the dual of the LP with these inequalities dualized); this assertion is about the LP, not integrality of the enlarged polytope. Every fixed rational multiplier vector gives a valid bound, without any assumption about a cut, protection chain, or symmetry. If its value is U(lambda), then q>=max(0,ceil((j-U(lambda))/lambda)). One can combine multiple prices and the earlier lower bounds by maximum, not addition.

A simple explicit uniform choice illustrates the link with XLII: let Sigma count induced triples with one original edge, s_e=n-d_H(u)-d_H(v) for e=uv, and delta_f=|N_H(u) symmetric difference N_H(v)| for nonedge f=uv. There are s_e one-original-edge triangle constraints using e and delta_f using f. Choosing every mu_T=1/n gives the uniform bound
 j-lambda*q <= Sigma/n + max_K [sum_f(1-delta_f/n)x_f + sum_e(-lambda+s_e/n)y_e].
This is still a graph-dependent weighted closure, not a universal scalar estimate below B*. The identities follow directly by counting vertices adjacent to neither endpoint of e or exactly one endpoint of f. No numerical improvement from this particular uniform multiplier is claimed.

## 3. Exact symmetry reduction of the LP

Let H be a complete blow-up of a fixed triangle-free template T, with nonempty class sizes n_i. The full LP is invariant under independent permutations within each class. Averaging an optimal LP vector over this finite group preserves feasibility and objective by convexity. Therefore there is an optimum constant on each original edge type and missing pair type. Conversely a type-constant feasible vector lifts to the full LP if and only if it satisfies the inequalities for every realizable multiset of three class labels (three distinct underlying vertices). Use all such multisets, including repeated classes when class sizes permit. This yields an LP with O(|V(T)|^2) variables and O(|V(T)|^3) inequalities. This averaging is for the fractional LP only: no symmetry of an integer optimal state or order is asserted.

For positive fixed masses p_i summing to one, the normalized objective has coefficients w_ij=p_i*p_j for missing cross-class pairs, w_ii=p_i^2/2 for within-class pairs, and -lambda*p_i*p_j for original edge types. For all sufficiently large n with n_i/n->p_i, the same finite constraint matrix applies and objectives converge uniformly on the compact box, so LP optima converge. With exact class masses the missing within-class coefficient is a finite upper bound, so the asymptotic coefficients even bound the normalized finite objective. Let A v<=b denote these triangle constraints. Every nonnegative rational z gives the directly checkable upper bound
 U(lambda)=b^T z + sum_i max(0,c_i-(A^T z)_i),
 since each v_i lies in [0,1]. This formula needs no trust in an LP solver: the solver merely proposes z. Even rounding its multipliers cannot invalidate the certificate provided they remain nonnegative and the residual positive terms are included.

## 4. Integration and actual certificates

Combine the new death lower bounds (u-U(lambda))/lambda, the XLIII closure lines, zero, and the XLI death envelope by taking their maximum. Here u is normalized suffix insertion count. For normalized prefix density h, use live(x)=max(0,h-death(x-h)); the bound is h^2/2 plus the integral of live on [h,1/4], and min(live,E_static) on [1/4,1/2]. The static envelope is the one used in XLIII; its parametrization is t(v)=(v^4-v^2+2v)/(2(1+v^2)^2) and E_static(t(v))=v/(1+v^2)^2 for v>=1. The integrands are nonincreasing. Use left endpoint upper sums, lower square-root enclosures in the XLI lower death bound, and the static tail bound beyond v=20. For the old relaxation lower sum use right endpoints, upper square-root enclosures, and zero for the tail. This lower sum is a lower bound on the OLD RELAXATION ONLY, not on actual persistence. All computations in the integral certificate use exact fractions and directed rounding. The grid is 5000 early cells and 19000 parameter cells of width 1/1000; square roots rounded outward at scale 10^10 and cell integrals at 10^15. Comparisons use the certified B* interval and B0=.0437272.

Two families certified:
P3 plus isolate, weights (6,13,18,3)/40, h=39/200: old lower .043745124196618, new upper .043688040390835.
P5, weights (11,13,12,1,3)/40, h=157/800: old lower .043808127077342, new upper .043631225491676.
Both strict separations are from the combined XLIII/XLI relaxation. Both are bipartite but not spanning complete bipartite graphs, with macroscopic missing cross blocks under suitable cuts. The first has a nonzero isolate class. The float search considered path and cycle templates, and suggested a third candidate, but its fine integration timed out; it is not counted. No claim of novelty of exclusion relative to all earlier phases. The supplied sparse multiplier certificate retains the supporting lines that attained the maximum over a positive-length interval in the original price list, with old lines included. These give the same continuous envelope by continuity. The rational verifier uses only these retained multipliers; original completed outputs are recorded in results.txt.

## 5. Actual finite comparison

Ran verify.py for all nonempty labeled triangle-free H on 3..5 vertices, every supergraph J, and five prices 1/2,1,3/2,2,3. Checked triangle constraints directly against the actual dead edge set. For each H and price computed the true state dual by enumerating all J, the XLIII closure dual by enumerating original dead subsets, and a rational upper bound using nonnegative LP multipliers and exact residual evaluation. Cumulative:
 n graphs states price_checks strict_new_vs_old largest_gain
 3 6 18 30 15 1
 4 46 590 230 108 2
 5 433 42734 2165 1103 4
All assertions passed. At n=5 H mask 20 (lexicographic edge indexing), lambda=2, old closure 8, new upper 4, true state dual 4. Not a Q* optimization or general LP integrality result.

## 6. Remaining obstacle

The two-suffix constraints cover all local ways original edges die, and the binary model is exact, but the state LP still relaxes binary structure and temporal compatibility. The weighted min-cut formula is uniform in H yet still depends on H; no scalar bound on the weighted closure that settles all near-extremizers has been proved. The unrestricted leading constant is unchanged. Next combine the one-original-edge constraint weights with macroscopic missing rectangles and degree/slack budgets. No Lean kernel certification or peer review. Main only; collaborators' branches unchanged.
