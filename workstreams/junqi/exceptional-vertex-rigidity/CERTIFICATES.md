# Exact chronological certificates for exceptional templates

**PROVED — ANALYTICAL.** A finite optimization on weighted slots gives two-sided bounds for every nonnegative linear combination of the five quartet credits. The coefficients resolve the number of exceptional endpoints, so sampling the first variation does not require division by the exceptional mass. The finite problem preserves one common insertion order. Its error bounds are uniform over the weights of a fixed number of slots per type.

**PROVED — COMPUTER-ASSISTED.** The archived replay certifies six parameter domains, including entire closed boxes, with 14 leaves and 28 corners. It also checks the exact price of dropping chronology in six finite examples. These loose finite enclosures illustrate the method. The sharp one-root gap is provided by the analytical optimization and its separate rational checks. [Analytical profile theorem](EXCEPTIONAL_PROFILE_OPTIMIZATION.md) · [Rational constant checks](verify_constants.py) · [Constant certificate](CONSTANT_CERTIFICATE.md)

## 1. Five charges on the same order

Fix a finite triangle-free template, including every designated original pair type, and label each vertex type core or exceptional. Allow arbitrary template edges, including original edges between exceptional types. For type masses $w_i\ge0$, use measure $w_i$ on each core type and $tw_i$ on each exceptional type. Typically each population separately sums to one before multiplying by $t$. Unnormalized masses also work. Credited pairs are an original edge $e$ and an insertion $f$ later in the order, with $e$ still live immediately after $f$. At leading order their endpoints are distinct. The continuum score of one decoration is
$$
 P_0+tP_1+t^2P_2+t^3P_3+t^4P_4 .
$$
Here $P_j$ uses the reference masses $w_i$ and counts successes with exactly $j$ exceptional endpoints. This expansion includes exceptional original edges, exceptional insertion events preserving a core edge, and the possibility that an exceptional witness destroys a core-core credit. Thus $P_0$ in an arbitrary decorated order can be less than the score obtained by deleting exceptional vertices. Concrete scores in whole-graph units require division by $(1+t)^4$ when the two populations have reference mass one. All results below concern the designated-original score. [Ordered law and homological quantifiers](FIRST_VARIATION.md)

For any direction $c=(c_0,\ldots,c_4)\ge0$, write $S_w(c)=\sup_\pi\sum c_jP_j(\pi)$ over orders, including sampled limits. Divide each positive type into $k_i$ equal-mass slots, with base masses $u_s=w_i/k_i$. The unlooped finite slot graph has all original pairs of the prescribed types and none within a slot. Use the same full-original prefix followed by any suffix order. Write $D_j(\sigma)$ for the weighted count of successful disjoint slot pairs of degree $j$. Each success contributes the product of its four slot masses. Define the exact error
$$
 E_j(u)=\frac18\sum_{s_1,s_2,s_3,s_4}
 \left(\prod_i u_{s_i}\right)
 {\bf1}\{j\text{ exceptional coordinates, some slot repeats,
 and at least one of }12,34\text{ is original}\}.
$$

**Theorem 1.** With $L(c)=\max_\sigma\sum c_jD_j(\sigma)$,
$$
 L(c)\le S_w(c)\le L(c)+\sum_j c_jE_j(u).
$$
If the two reference populations have mass one and $k_i\ge k$, then
$$
 E_j(u)\le \frac{\binom4j}{8k}
          \left[\binom j2+\binom{4-j}2\right].
$$

*Proof.* Blow each slot up to an independent cluster of the prescribed mass, expand each slot insertion to its full cross block, and append all within-slot pairs. A triangle before the final within-slot insertions projects to a triangle on distinct slots. Consequently each counted success survives throughout its event block. This constructs one feasible order whose five charges simultaneously dominate the five discrete charges. Rounding masses to integer sizes costs $o(n^4)$ for fixed slots.

Conversely partition each type in any large realization into nearly equal corresponding slots and sample one representative uniformly from each. Restrict the order to the representatives. A successful pair on distinct slots remains successful conditional on sampling its four endpoints, since vertex deletion removes witnesses. Weight by the four slot sizes to cancel their sampling probabilities. For successes involving fewer than four slots but four actual vertices, at most one ordering of the two unordered pairs earns credit. At least one of the pairs is original. The eight orientations of an unordered pair of unordered disjoint edges give exactly the factor $1/8$ in the upper bound. Repeated actual vertices contribute $O(n^3)$, negligible at fixed masses. The argument bounds each charge using the **same** random restricted order, hence bounds every nonnegative weighted sum by a single finite maximum. It also applies to sampled limits by taking large realizations. Finally fix the $j$ exceptional coordinate positions. Slot collision can only occur within a population and each such pair collides with probability at most $1/k$. Sum over pairs and label positions. ∎

A zero-mass slot may be retained during this calculation. Deleting it cannot lower a positive-endpoint success. Conversely, extend any order on the positive slots by adding all zero-slot original pairs in the prefix and postponing all zero-slot suffix pairs until the end. The original template is triangle-free, so the extra originals alone supply no witness against a surviving original. Thus the finite maximum on a face is exactly its maximum with the absent types deleted, including positive directions that ignore some of the five charges. At $t=0$ a tangent computation keeps the *reference* exceptional population and counts its one-endpoint coefficient. Evaluating an ordinary score at zero mass and forgetting the exceptional type discards that information.

The scalar approximation with all $c_j=1$ is the earlier stratified hierarchy. Resolving the charges and enforcing the common-order maximum enables the tangent and finite-mass tests below. [Underlying sampling and lifting theorem](../global-structural-theory/WEIGHTED_TEMPLATE_THEOREMS.md)

## 2. Exact finite optimization and the price of ignoring chronology

Every unordered disjoint pair of original slot edges scores exactly once in the prefix. Record the five resulting sums $p_j$. For suffix state $I$, let $L(I)$ be the original slot edges having no common neighbor in the graph consisting of the prefix and $I$. Use
$$
 d(\varnothing)=c\cdot p,\qquad
 d(I)=\max_{f\in I}\left[d(I\setminus\{f\})
 +\sum_{\substack{e\in L(I)\\e\cap f=\varnothing}}
 c_{\#E(e\cup f)}\,u_e u_f\right].
$$
Here $u_e$ is the product of the masses at its two endpoints. Decomposition at the last insertion proves the recursion by induction. Each maximizing backtrace supplies the actual slot order and its five credited sums. Prefix order affects which original is credited against which, but contributes the same product and exceptional-endpoint degree for every unordered pair.

The solver uses the previous finite witness-mask representation for triangle deaths and exact integer rescaling for every comparison. The independent verifier reconstructs triangles as graph triples, uses a forward recurrence, plays the stored order directly, and for small cases also enumerates every suffix permutation. It computes collisions separately by unordered slot-pair multiplicities.

In the partial-$B$ instance the six slots have core type masses $433/1000,1/5,367/1000$ split into $2,1,2$ slots and one exceptional slot of mass one. The exception's original neighbors are precisely the middle core type. Set $c=(1,1,0,0,0)$. The exact common-order optimum is $1046372617721/8000000000000$. Separately maximizing each event-rank gain without requiring the maximizing states to extend one another raises it by exactly $524883033/40000000000$. This is a finite chronology diagnostic. The terminal graph and the tests for triangles at each checkpoint are the same in both calculations. [Instances](exception_cases.json) · [Independent replay](exception_replay.txt)

## 3. Tangent certificates and a core benchmark

Suppose the core alone has optimal score $F_0$ in its unnormalized units and can attain this score with an extension to the template. Delaying exceptional suffix pairs ensures this for a triangle-free extension. For any $\theta\ge0$ and proved lower bound $f\le F_0$, Theorem 1 gives
$$
 \sup_{\pi:P_0(\pi)=F_0}P_1(\pi)
 \ \le\ L(\theta,1,0,0,0)+E_1+\theta E_0-\theta f .
$$
It also bounds $P_1$ on the near-optimal face $P_0\ge F_0-\delta$ with the extra term $\theta\delta$. The only coefficient-collision errors are $E_1+\theta E_0\le(3/2+3\theta/4)/k$. These terms are independent of $t$. At finite $t$ one can instead apply the same single-order optimization with $c=(1,t,t^2,t^3,t^4)$.

For a biclique core with side masses $a,b$, the code computes a feasible lower $f_m$ by nested clique expansion on the radii grid $(ia/m,jb/m)$. The initial value is $(ab)^2/2$. Each horizontal increment from $x'$ to $x$ earns
$$
 (b-y)\left[\tfrac a2(x^2-x'^2)-\tfrac13(x^3-x'^3)\right].
$$
Exchange the sides for a vertical increment. Dynamic programming takes the maximum over the two predecessors. These integrals are obtained by multiplying live mass $(a-x)(b-y)$ by event measure $x\,dx$ or $y\,dy$. The independent verifier recomputes the entire grid in a different traversal using rational antiderivatives.

For completeness the grid error satisfies
$$
 0\le F_0-f_m\le\frac{ab\max(a^2,b^2)}{2m}.
$$
Indeed write the path reward as the integral over coordinate pairs $(x,y)$ of $x(a-x)$ if the $x$ increment comes first, or $y(b-y)$ otherwise. Replace a given monotone path by the grid order in which its coordinate slabs finish. The comparison can change only on a pair of slabs whose time spans overlap, allowing arbitrary tie breaking at coincident completions. Ignoring isolated endpoint contacts that preserve the order, there are at most $2m$ such pairs: the two lists of $m$ intervals have disjoint interiors within each list, and the earlier right endpoint of an overlap can be assigned to that pair, breaking endpoint ties consistently. Each affected product cell has area $ab/m^2$ and the integrand changes by at most $\max(a^2,b^2)/4$. The nested-clique optimum for a biclique equals the optimum over monotone paths. [Restricted theorem](../BIPARTITE_OPTIMUM.md)

For fixed template and weights, compactness of the attainable coefficient laws implies
$$
 \lim_{\theta\to\infty}\big[S_w(\theta,1,0,0,0)-\theta F_0\big]
   =\max_{P_0=F_0}P_1.
$$
An attaining optimal-core law supplies the lower bound. Maximizing laws along any sequence $\theta\to\infty$ have bounded $P_1$, so their $P_0$ tends to $F_0$. A cluster point on the optimal face then gives the upper bound by continuity of $P_1$. Thus for a biclique core the displayed finite tangent *upper* certificates converge to the exact derivative when $k,m,\theta\to\infty$ with $\theta/k,\theta/m\to0$. Finite $\theta$ allows near-optimal cores with larger $P_1$. The collision and core-grid errors are explicit. The compactness argument gives no uniform rate for the remaining penalty error, and the discrete maximizing order need not attain $P_0=F_0$. Its lower support bound alone cannot lower-bound the derivative.

## 4. Continuous boxes, analytical gaps, and replay

For rational mass intervals $l_i\le w_i\le r_i$, the slot order attaining $L_l(c)$ supplies a uniform lower support bound and the upper certificate at $r$ supplies a uniform upper bound. Indeed every weight in a fixed successful-order sum is a nonnegative monomial, as is each collision sum. The zero-mass extension argument covers a whole closed box, even when a neighborhood vanishes. The lower-corner biclique grid also lower-bounds $F_0$ throughout the box by its attainable nonnegative quartet scores, or by extending the lower-mass core. One may impose affine constraints such as fixed $a+b=1$ or $w_{\rm seen}+w_{\rm missing}=b$ by restricting the domain of a certified box. Wider independent intervals give a valid conservative enclosure. The solver optionally bisects the widest interval and retains both children.

An explicit weight-resolution bound is available. For any fixed finite order, changing the slot masses from the lower to upper corners changes $c\cdot D$ by at most
$$
 \|c\|_\infty\big[(\sum_i r_i)^4-(\sum_i l_i)^4\big]/8 .
$$
This follows by bounding the contribution of all newly available four-endpoint products using their eight descriptions. Taking maxima preserves the bound. Thus the finite support enclosure has the preceding weight-width error plus the upper-corner collision allowance, including on a boundary. In tangent uses one must additionally account for the change in the core benchmark across a cell. For instance the corresponding change in the exact core optimum is at most the same quartic difference divided by eight using only the core masses, by deletion and padding.

The six archived inputs treat a partial larger-side neighborhood, empty and full neighborhood boundaries, a vanishing exceptional mass, two adjacent original exceptional types, and a mixed neighborhood whose opposite-side pair is omitted in the core. No analytical pure-biclique-root formula is assumed for the mixed example. As a separate application of that formula on its stated domain, take an optimal-split complete core, original neighbors on $B$, and $d\in[1/5,2/5]$. Using $0.4325<a<0.4326$, the concavity of $g(d)$ in $d$ and its increase in $a$ on this box give endpoint lower bounds $65827/2400000$ and $35467/1200000$. The cubic-tail branch is at least $195458751/250000000000$. The last number is the smaller guaranteed deficit per unit of such exceptional mass in the first variation. This continuous analytical exclusion is stronger than the small slot budgets in the examples. Its application to sufficiently small positive masses uses the uniform remainder in the analytical theorem. [First variation](FIRST_VARIATION.md) · [Replay of the profile constants](verify_constants.log)

Run from this directory, using Python 3.10 or newer.

~~~sh
python -B verify_constants.py
python -B exception_hierarchy.py exception_cases.json --check exception_certificates.json
python -B verify_exception_hierarchy.py
~~~

The second command checks serialized results against the producing DP. The third independently checks the exact finite optimum, collision factors, witnesses, subdivision and core grid values. The explicit state limit rejects oversized exact searches. The certificate generator accepts arbitrary rational nonnegative masses, disjoint-endpoint support directions and triangle-free original template graphs. Larger graphs may exhaust feasible resources long before the mathematical error becomes small. These certificates do not prove a uniform second-order loss at zero first-order deficit or unrestricted extremality. [Generator](exception_hierarchy.py) · [Independent verifier](verify_exception_hierarchy.py) · [Machine-readable certificates](exception_certificates.json)
