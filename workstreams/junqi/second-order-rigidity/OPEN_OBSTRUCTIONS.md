# Open comparisons after the single-rectangle theorem

**Resolved test case.** For a hole of size $(1/8)e$ at the optimal split the exact unrestricted score for $0<e\le10^{-15}$ equals $B_*-(e/8)^2/2-e^3/48$. All single rectangles at small **actual edit**, even outside this explicit width range, have a signed quadratic bound with coefficient $1/20$ and an existential radius. All constants concern designated-original lifetime. Homological transfer identifies the unrestricted leading extremal constant over every field. [Exact width theorem](RECTANGLE_INTERLEAVING.md) · [All single rectangles](LOW_DEGREE_TRANSITION.md)

## 1. A centered estimate over a partially defective core

**OPEN.** The main local issue now allows two levels of defect at once. Use the canonical marked set $E$ from (M3). Write $r=|E|$, $U=1-r$, $C$ for the remaining core, and $G=B_*-q(C)$. Define
$$
 Z=q(H)-U^4q(C)-4B_*rU^3 .
$$
The exact condition for a quadratic penalty of size $cD_*^2$ is
$$
 Z\le U^4G+B_*(6r^2-8r^3+3r^4)-cD_*^2.                        \tag{O}
$$
All quantities are in whole-graph units except the core score in $G$. On any potential countersequence it suffices to study $G=o(r)$ and averaged rooted loss $\bar L=o(1)$: if $G$ dominates $r$ up to a constant, or if $\bar L$ stays positive, the relative tangent gives a signed bound after using the proven core edit penalty. The sharper conditions in (M4) follow. A proof of (O) with one fixed positive $c$ uniformly over this residual would settle the quadratic local problem. Replacing the last subtraction by a positive modulus and proving the corresponding inequality on all remaining configurations would settle qualitative local rigidity. The available $r\,o(1)$ error cannot be discarded on this scale. [Exact decomposition](LOCAL_DEFECT_EXCLUSION.md) · [Relative comparison](UNIFORM_REMAINDERS.md)

The minimum-total-degree theorem further confines any residual to low-degree mass. For **every** fixed $0<h<\alpha_*/2$, the fraction $r_h$ of vertices with total original degree below $h$ must obey $D_*^2\ll r_h=O(D_*)$. A uniform positive degree floor gives a quadratic actual-edit modulus even with nonbipartite originals; adding only $O(D_*^2)$ vertices below such a floor still preserves a signed gap. [Proof](MINIMUM_TOTAL_DEGREE.md)

One test for the joint accounting starts with an optimal-size cut and two exceptional classes of mass $r/2$ on the larger side. Give each class a disjoint original neighborhood of mass $\sqrt r$ on the smaller side, and make all pairs between the exceptional classes original. On the ordinary bipartite core omit a binary band of mass $Lr^2$ with fixed $L>0$, meeting every row and column. For example use $0\le (u-v)\bmod1<Lr^2/[a_*(1-a_*-r)]$ on rescaled ordinary coordinates. The resulting prefix is triangle-free. Its exceptional total degrees tend to zero; the true target edit is $\Theta(r)$, by the planted upper and the incident degree deficit on all exceptional vertices. The internal original mass, the extra core omission mass and the squared target edit are all of order $r^2$. Deleting exceptional-to-core originals would cost on the scale $r^{3/2}$ at a one-edge bound. The centered relative tangent alone cannot compare these effects. The construction illustrates the accounting in (O) and supplies no evidence of a violation.

## 2. Coefficients beyond the proved thresholds

**OPEN.** The exact cubic correction for all single rectangles is known under the explicit width conditions (8) and (9). A quadratic local gap is known for all single rectangles. An exact higher-order optimum along every approach to an isolated exceptional class, or for arbitrary wider patches, is open. On a separate skew-aspect box delayed fills provably outperform the best completion-first order. Thus a general equivalence of the two optimization problems would be false. [Separation witness and certified domain](COUNTEREXAMPLES.md)

**OPEN.** The upper quadratic coefficient for a general incompatible mixed population, its variation across different optimizing faces, and uniform relative errors on imperfect cores remain unsettled. For the flat directions the stop-clock calculation bounds the direct-plus-reoptimization sum, including delayed true clones. At increasingly small mean missing degree an absolute $o(r^2)$ error alone gives no signed loss in the smaller edit scale. Many such diagonals already have nonperturbative coverage by (T), (M) or the full-support estimates. [Stop-clock comparison](CLONE_STOP_CLOCKS.md) · [Coverage ledger](REGIME_COVERAGE.md)

## 3. The macroscopic problem

**OPEN.** Even a universal local sign would leave the compact exclusion away from the target biclique. A quantitative reduction separates wrong aspect at low one-edge-triple defect from the positive-triple-defect hierarchy. Its finite-certificate implication requires strict separation. The certified global upper in this branch exceeds $B_*$ by approximately $0.00162808497206$. In the live-edge envelope calculation the smallest certified subtraction is on the density-deficit interval $(131/20000,33/5000]$. This identifies the limiting *certificate slab*, not the location or shape of an actual extremizer. [Far reduction, hierarchy and new global bound](GLOBAL_EXCLUSION_BRIDGE.md)
