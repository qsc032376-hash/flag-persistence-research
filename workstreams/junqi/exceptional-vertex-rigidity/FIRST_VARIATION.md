# Exceptional gain over a complete bipartite core

**PROVED — ANALYTICAL.** Normalize the core to mass one, with sides of masses $a\le b=1-a$. An exceptional set of total mass $e$ has mass $t=e/(1-e)$ in core units. Counts of pairs are unordered. Write $V(t)$ for the optimal designated-original lifetime in core units. The score in whole-graph units is $(1-e)^4 V(t)$, and the exceptional gain is $\Delta_E=(1-e)^4[V(t)-F(a)]$. The suffix is arbitrary.

## The tangent at the optimal split

Let $a=\alpha_*$ and $b=1-a$. The larger side $B$ starts clique growth first. On a complete core an exceptional vertex has original neighbors on at most one side. Specify the side **containing its neighbors** and its degree $d$ in core units. Define
$$
 g(d)=a^2d-ad^2/2-d^3/6,\qquad
 \lambda(A,d)=0,\qquad \lambda(B,d)=\min\{g(d),(b-d)^3/6\}.       \tag{1}
$$
At degree zero both conventions give zero. For one homogeneous independent exceptional type with a fixed **binary** neighborhood of mass $d$, the exact right derivative is
$$
 V'(0+)=4B_*-\lambda(S,d).                                      \tag{2}
$$
More generally (2) is the upper envelope over profiles of that degree on that side, including fractional profiles as limits of finite graphs. For arbitrary exceptional types, even with original edges between them, the upper tangent is at most $4B_*-\int\lambda(S_z,d_z)\,d\nu(z)$, where $\nu$ is their conditional law.

Positive exceptional mass with degrees on $B$ bounded away from zero and $b$ gives a uniform strict linear deficit. Every single binary neighborhood on $A$, including the empty set, maximizes the first-order gain. The full neighborhood on $B$ is the only additional maximizing binary direction. The proof includes both schedules that attain the envelope. [Chronological optimization](EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

For a general population the maximal value $4B_*$ is attained exactly when the exceptional mass lies on those zero-loss directions, by the joint construction (J). For independent binary exceptional populations a common-rank criterion characterizes attainment of the integrated upper even when that upper is strictly smaller than $4B_*$. [Common-order formula](JOINT_PROFILES.md) · [Compatibility criterion](COMPATIBLE_PROFILES.md)

## Differentiating the optimized order

Use three atomless populations with *reference* probabilities $1/3$ each. A dissociated exchangeable marked array records originality, birth $b_{ij}$ and credited death $d_{ij}$. Rank births in the reference law, making the unconditional birth marginal uniform. All originals precede the suffix and form a triangle-free graph. On almost every sampled triple, each original satisfies $b_{ij}\le d_{ij}\le\max(b_{ij},b_{iz},b_{jz})$. A suffix pair has death equal to birth. Sort the core originals before all exceptional originals. This preserves the full prefix area and all suffix states. Two clock thresholds record this convention.

The feasible laws are compact in finite sample distributions, including their thresholds. A diagonal subsequence gives consistent restrictions. Closed triangle constraints and independence on disjoint sets pass to limits. Threshold equality has zero birth mass. Fixed typed unmarked graphon laws are specified by their finite patterns. Conversely finite samples sorted by birth realize every credited disjoint pair. Overlap counting bounds the variance of each sampled pattern by $O(1/n)$. These are the compactness and sampling proofs for ordered graphons with three extra discrete vertex labels. Reweighting the three populations by positive constants preserves null sets and relative order; the birth clock can be ranked again. [Earlier compact representation](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)

For four independent vertices let $K$ indicate that 12 is original and $b_{12}<b_{34}<d_{12}$. Both equality boundaries have zero probability by disjoint-edge independence and atomless event birth, also after conditioning on labels of positive probability. Thus its integrals on the finitely many label patterns are continuous. Use the unnormalized sum of core measure and $t\nu$ and divide the integral by four for two unordered pairs. The polynomial is
$$
 P(t)=P_0+tJ+t^2P_2+t^3P_3+t^4P_4,\qquad
 0\le P_j\le \tfrac14{4\choose j}\quad(j=2,3,4).
$$
$P_0$ counts core original/event pairs, retaining triangle constraints through exceptional witnesses. $J$ counts successes with exactly one exceptional endpoint. The discarded explicit terms are bounded by $(6t^2+4t^3+t^4)/4$ uniformly in profiles and orders. Feasibility of the tags can still depend on exceptional-to-exceptional originals. At finite $n$ repeated vertices contribute $O(1/n)$ in whole-graph units. Blowing up each vertex independently, playing the old pair blocks in order, and appending within-copy edges preserves every disjoint success. Thus the envelope provides a finite upper comparison with this uniform additive error.

For positive $t$, maximizing the polynomial gives the optimized graph-limit envelope by the two sampling comparisons. At zero its maximum is $F(a)$ on a complete core: delete $E$ for the upper bound and delay all exceptional suffix edges for the lower bound. Original exceptional neighborhoods are one-sided, so they cannot witness a core triangle. For fixed profiles,
$$
 V'(0+)=\max_{P_0=F(a)}J.                                       \tag{3}
$$
Test an attaining law on the maximizing face for the lower bound. For the upper, take maximizing laws at $t\downarrow0$. Compactness puts their cluster points on that face, and $P_0-F(a)\le0$ bounds the quotient by $J+O(t)$. The upper comparison remains uniform over varying profiles. Degrees into the two core populations have convergent joint moments by typed star densities, and (1) is continuous on the two axes including their common origin. If $a\to\alpha_*$, subtract the varying $F(a)$ before taking limits; the coefficients of the polynomial vary continuously and $P_0\le F(a)$ still holds. Equivalently, a fixed positive violation along any such family would have a compact limit violating (1).

Discarding explicit multiple-exception credits costs $O(t^2)$. Replacing an optimizing law by its limiting face gives only a uniform $o(t)$ upper error by this argument. A fixed positive gap in (1) can be halved to absorb this error for all sufficiently small $t$. [Small-defect corollaries](INFINITESIMAL_DEFECT.md)
