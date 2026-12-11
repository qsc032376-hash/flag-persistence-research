# Distances, density exclusion and a uniform global certificate

Let \(a=\alpha_*\), \(h_*=a(1-a)\) and \(v_*=h_*(1-4h_*)\). Normalize vertex mass to one and unordered pair counts by \(n^2\). For a triangle-free prefix write \(h\) for its edge density, \(\delta=1/4-h\), \(f\) for normalized degree, \(v=\operatorname{Var}f\), and \(q\) for the limiting designated-original lifetime. Let \(D\) be minimum edit mass to any spanning biclique, and \(D_a\) the minimum for a biclique with smaller side of mass \(a\). At finite order use the nearest integer side size. All limits and the bounds on \(C_*\) transfer uniformly to degree-one persistence by [Corollary 4 of the homological transfer](../TRANSFER.md).

**Results.** The rational certificate in §4 gives an all-fields upper bound of \(0.04535537919350359\ldots\). For any prescribed positive distance from the optimum-aspect biclique, Theorem 2 removes a specific low-defect region with a strictly positive loss. The remaining intermediate-density, positive-defect region is open.

## 1. Conversion among structural coordinates

**Theorem 1.** For the one-edge-triple probability \(6\sigma\) and any minimizing split with smaller side \(p\),
\[
\begin{gathered}
 \sigma=h-\mathbb E f^2,\qquad v+\sigma=4h\delta,\qquad
 \sigma\le D\le3\sigma,\\
 |h-p(1-p)|\le D,\qquad
 D_a\le D+|p-a|(1-|p-a|),\qquad |h-h_*|\le D_a,\\
 |p-a|\le\min\left(\sqrt{|h-h_*|+3\sigma},
               \frac{|h-h_*|+3\sigma}{1/2-a}\right).
\end{gathered}
\]
With \(h\ge .1945\), one also has \(|h-h_*|\le(4/3)|v+\sigma-v_*|\). For every density, \(|v-v_*|\le|h-h_*|+\sigma\).

*Proof.* In an independent random triple the expected number of edges is \(6h\) and the expected number of wedges is \(3\mathbb E f^2\). With triangles excluded, subtracting twice the wedge count leaves the one-edge indicator. Also \(\mathbb E f=2h\). This proves the first two identities, and in particular \(\sigma\le\delta\). In a finite triangle-free graph the cut around \(N(u)\) disagrees with the graph on precisely the one-edge triples containing \(u\), counting pairs of the other two vertices. Averaging gives the upper edit bound. A single edit can change at most \(n\) unordered triples, and a biclique has no one-edge triples. The limit yields the lower bound. In the graphon of a finite triangle-free graph repeated sample vertices cannot contribute an exactly-one-edge triple, so the statistic agrees with the normalized count even with replacement.

Moving a set of mass \(z\) toggles exactly \(z(1-z)\) pair mass. To obtain the prescribed aspect, move \(z=|p-a|\) from the appropriate side. The edge-density difference never exceeds edit cost. Now \(|p(1-p)-a(1-a)|=|p-a|(1-p-a)\), where the second factor is at least both \(|p-a|\) and \(1/2-a\). Lastly, \(4h\delta=h-4h^2\) has derivative in \([-1,1]\) on the Mantel interval. Its difference at \(h,h_*\) has absolute value \(|h-h_*|\,|4(h+h_*)-1|\). The factor exceeds \(3/4\) when \(h\ge.1945\) by the certified split interval. This proves both variance claims. For atomless graphons the cut optimizations extend from finite samples: on a space of vertex mass one the cost of a cut is \(h+p(1-p)-2\int_{A\times A^c}W\). The minimum at fixed side mass and the unrestricted minimum change by at most \(5\|W-W'\|_\square/2\), by this formula. They are invariant under measure-preserving relabeling and pullback. For a pullback a possibly fractional two-color assignment on the original space has costs approximated by deterministic colorings: approximate the kernel in \(L^1\) by a step kernel, then preserve the assigned mass in each atom of the partition. The same argument gives the finite sample limit, using cut-metric sampling convergence. Alternatively take any approximating finite graph sequence and minimizing splits along subsequences. The side rounding costs at most \(1/n\). [Nearest-cut inequalities](../global-structural-theory/MINIMUM_EDIT_STRUCTURE.md) · [Finite defect hierarchy](../global-structural-theory/UNRESTRICTED_PROOF_ARCHITECTURE.md)

A biclique of any aspect has \(\sigma=0\). Fixing \(h=h_*\) as well forces the smaller side to be \(a\), including in limits. At fixed \(h\), the variance and the one-edge statistic carry exactly one independent scalar between them.

## 2. An explicit cutoff for every prescribed far radius

**Theorem 2.** Given rational \(0<D_0\le1/2\), put
\[
 r=\min(D_0/2,1/2500),\qquad s_0=r^3/96 .
\]
Every graphon with \(D_a\ge D_0\) and \(\sigma\le s_0\) has
\[
 q\le B_*-\frac9{50}r^2 .
\]
In particular, a far law reaching the benchmark must have one-edge-triple probability greater than \(6s_0\).

*Proof.* Use a minimizing or approximating cut and Theorem 1. Its edit cost is at most \(3s_0\le D_0/2\), so \(|p-a|\ge D_0/2\). In the approximating case take limits. The strict monotonicity of \(F\) up to and after its unique maximum and the curvature comparison on \([.432,.433]\) imply \(B_*-F(p)\ge .22555 r^2\): both \(a\pm r\) lie in that interval. The unrestricted suffix comparison on *any* cut of internal mass \(i\) and missing cross mass \(d\) reads \(q\le F(p)+i/2+10d^{4/5}\). Its error here is at most \((21/2)(3s_0)^{4/5}\). Since \(r\le1/1024\), \((r^3/32)^{4/5}=r^2 r^{2/5}/16\le r^2/256\). Subtracting \(21/512\) from the curvature coefficient leaves more than \(9/50\). [Uniform unrestricted comparison](../asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md) · [Curvature certificate](../exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md)

The same proof gives a direct inverse estimate. If \(A=B_*-q+(21/2)(3\sigma)^{4/5}<.22555/2500^2\) and \(3\sigma\le1\), then \(A\ge0\), \(|p-a|\le\sqrt{A/.22555}\), and \(D_a\le3\sigma+\sqrt{A/.22555}\). Indeed an aspect distance at least \(1/2500\) would already cost \(.22555/2500^2\); inside that interval use the full local curvature estimate.

**Finite-certificate reduction.** Suppose a local theorem eventually provides \(q<B_*\) for every law with \(0<D_a<D_0\). Then strict exclusion on \(D_a\ge D_0\) is equivalent to a single finite H1 certificate at rational threshold \(s_0\). To see sufficiency, use Theorem 2 below the threshold and the H1 certificate above it. Conversely, if the far exclusion holds, every feasible law with \(\sigma\ge s_0\) has score strictly below \(B_*\): this set omits the optimum biclique, since \(D_a\ge\sigma>0\). It is compact in the marked-order representation. Continuity of the credited-pair score gives a uniform strict margin. H1 gives decreasing sample-order upper bounds at each palette size, convergence as sample order and then palette size go to infinity, and an explicit time-bin error \(1/(16m)\). These properties with strict separation ensure the existence of a finite rational comparison below \(B_*\). The matching constraints on two disjoint triples pin the defect in each component of a limiting exchangeable law. If the local input supplies only \(q\le B_*\) and permits equalities off the optimum, this converse needs the additional strictness on the compact annulus. [H1 theorem and proof](../global-structural-theory/UNRESTRICTED_PROOF_ARCHITECTURE.md)

The single-patch theorem supplies an actual class that can be removed analytically: a bipartite prefix at smaller-side aspect in \([.432,.433]\) whose missing pairs lie in \(X\times Y\), \(|X|\le1/8\), \(|Y|\le10^{-22}\). For that class its fill-first value and positive loss replace the global state relaxation. Prefixes with multiple incompatible support rectangles or with internal originals need their own charging proof. A finite sample LP can impose universal graph-state rows throughout its domain, or condition a proof on an explicit type partition. It cannot discard positive probability of an induced small pattern merely because one completion of that pattern belongs to a solved class. [Patch theorem](UNIFORM_LOCAL_RIGIDITY.md)

For a concrete implementation, first partition the \((h,\sigma)\)-domain and set \(v=h-4h^2-\sigma\) exactly. A linear moment program on \(l\le h\le u\) can retain the dependence without a numerical oracle. With \(m=(l+u)/2\), add the two linear rows
\[
 (1-4(l+u))h+4lu\ \le\ v+\sigma\ \le\ (1-8m)h+4m^2 .
\]
Indeed true value minus the lower line is \(4(h-l)(u-h)\), and the upper line minus true value is \(4(h-m)^2\). The width between the two rows is exactly \((u-l)^2\), uniformly in the continuously varying density. These constraints can be imposed in every relevant 52-variable block; neither the variance nor the triangle defect can then consume the full same budget independently. Reject negative variance, the analytic density ranges below, and boxes excluded by Theorem 2 on the far set. For a repaired cut keep its original capacity and omission budgets across every suffix cap query. The 52-variable rows are pointwise necessary constraints, including the crossed-pair restrictions and missing-degree moments. The original three- and four-clock constraints are also necessary on their specified cuts. They may further reject a subbox with a valid uniform dual bound. The 52 variables at one time do not encode an entire ordered graphon; pointwise checks alone give no hierarchy convergence theorem. The full H1 outer relaxation supplies that theorem, and valid pointwise restrictions are optional cuts that preserve every actual law. This paper's new integrated computation below uses the audited four-rectangle dual. No 52-variable far-domain infeasibility is inferred from its available partial covers. [Moment relaxation](../../../lean/FlagPersistenceLean-LIX/README-LIX.md) · [Support cover](../../../lean/FlagPersistenceLean-LXII/README-LXII.md) · [Four-clock bounds](../../../lean/FlagPersistenceLean-LXV-LXVI/README.md)

## 3. Prefix density barriers independent of local rigidity

**Proposition.** A limiting score of at least \(B_*\) requires
\[
 10^{-7}<\delta<111/2000=.0555,\qquad
 h>.1945,\qquad v+\sigma<.04318 .
\]
For \(\delta\le10^{-7}\), use the neighborhood of a maximum-degree vertex as one side. The degree sum across the other side gives internal mass at most \(\delta\), omissions at most \(2\delta\), and aspect within \(\sqrt\delta\) of \(1/2\). The uniform cut comparison, the 1-Lipschitz estimate for \(F\), and \(F(1/2)=1051/24576\) give
\[
 q\le 1051/24576+\sqrt\delta+\delta/2+10(2\delta)^{4/5}<.0432 .
\]
For \(\delta\ge.0555\), the cap \(h\le1/4-.0555\) on the original live density subtracts at least \(.0555^2/2\) before time \(1/4\). Beyond that time subtract the positive excess of the decreasing static envelope over this cap. A rational lower sum on \(1\le u\le1.24\), with parameter step \(.001\), bounds total score by \(.043722187949\). The envelope parameter is defined below. Finally if \(\delta<.0555\), then \(v+\sigma=\delta-4\delta^2<.04318\) by monotonicity on \([0,.0555]\). Purely regular limiting prefixes are already excluded by a separate strict gap. [Exact density checks](verify_global_bridge.py) · [Asymptotic regularity theorem](../global-structural-theory/QUALITATIVE_RIGIDITY.md)

## 4. A sharper unrestricted upper bound

**Theorem 3 (exact computer-assisted bound).**
\[
 B_*\ \,\le\ \,C_*\ \le\ U_{\rm new}=
 \frac1{48}+\frac{\pi}{128}-\frac{10823373}{500000000000}
 =0.04535537919350359\ldots .
\]
The previous bound was \(0.04535734976750359\ldots\). The exact reduction is \(1970574/10^{12}\). The remaining interval above \(B_*\) has width approximately \(0.00162808497206\). [Rational cap witnesses](global_bridge_caps.json) · [Independent replay driver](verify_global_bridge.py) · [Executed replay](global_bridge_replay.log)

*Proof.* The static Gruslys–Letzter envelope on edge time \(z=|E(J)|/n^2\) is \(E(z)=z\) before \(1/4\), and afterwards has the parameterization
\[
 T(u)=\frac{u^4-u^2+2u}{2(1+u^2)^2},\qquad
 E(T(u))=\frac{u}{(1+u^2)^2},\qquad 1\le u<\infty .
\]
Its integral is \(1/48+\pi/128\). For \(u>1\), \(T\) is increasing and \(E(T(u))\) is decreasing. A certified query at \((T(u_0),V)\) means that **for every** prefix with \(\delta\) below that row's threshold, at **every** suffix time at least \(T(u_0)\), total live original mass is at most \(V\). These are cut-independent assertions: first take a valid repaired cut using the one- and two-sided repair inequalities. With at most \(I\) internal originals, total live mass at least \(V\) implies current cross-live mass at least \(V-I\). All allowed cuts and support rectangles are covered by the four-block master inequality. It uses the nonnegative allocation budget, the support multiplier and quadratic tangent, and the monotonicity in the jointly substituted coefficient \(K\). For each selected query the integer engines exclude every cell at the downward rounded lower time and downward rounded cross-live threshold; the defect allowance and cut radius are rounded upward. The graph inequalities and integer overflow bounds for this domain appear in the [full certificate audit](../global-structural-theory/GLOBAL_CERTIFICATE_AUDIT.md).

At each grid point \(u=j/2000\in[2,3)\), take \(V_j\) to be the least among **all** caps whose start point has already been passed, using 1 if there is none. A cap discovered with an anchor different from its starting parameter has exact value \(V=E(T(\text{anchor}/1000))-g\); the anchor is only the encoding of that rational number. Integrate the envelope excess using the right endpoint,
\[
 \sum_{j=4000}^{5999}
 [T((j+1)/2000)-T(j/2000)]
 [E(T((j+1)/2000))-V_j]_+ .
\]
The bounds are alternatives at each time, so the sum uses one cap per cell. This rule carries caps past their discovery bin and permits overlapping probe ranges without counting time twice. A tighter start mesh near the decisive deficit thresholds and a more selective choice of caps give the table below. No unresolved query contributes. Each of the 2,000 terms is floored to scale \(10^{17}\); rounding this sum down to scale \(10^{12}\) costs in total less than \(2000/10^{17}+10^{-12}\). The value is already a rigorous lower sum. The discrepancy from integrating the same piecewise caps exactly is at most \(\max_j\Delta T_j\,[E(T(2))-E(T(3))]\) in addition to rounding, since the positive-part map is 1-Lipschitz and all cap starts lie on mesh boundaries.

Use disjoint intervals for the pre-quarter loss \(\delta^2/2\), the early cap loss on \([T(1),T(1.03)]\), and the above late integral. On \((p,d]\), evaluate the increasing prefix and early losses at \(p\), and use the late caps certified uniformly up to \(d\). Zero belongs to the first slab by the very same estimates. The early cap has 300 right-endpoint cells as in the previous audit. All loss entries below are lower bounds in units of \(10^{-12}\).

| Upper density deficit | Caps | Late loss | Total loss |
|---:|---:|---:|---:|
| .005 | 10 | 23066453 | 23066453 |
| .0056 | 9 | 9539277 | 22121996 |
| .00595 | 14 | 5952693 | 21749005 |
| .0061 | 17 | 3821612 | 21662432 |
| .00625 | 27 | 2897177 | 21652596 |
| .0063 | 19 | 1982099 | 21675165 |
| .00635 | 26 | 1636025 | 21646764 |
| .0064 | 30 | 1316927 | 21647902 |
| .00645 | 36 | 1001630 | 21655405 |
| .006475 | 24 | 671668 | 21650806 |
| .0065 | 21 | 515754 | 21658535 |
| .006525 | 18 | 341954 | 21649020 |
| .00655 | 10 | 180225 | 21652216 |
| .0066 | 2 | 9187 | 21646746 |
| Above .0066 | 0 | 0 | 21970617 |

Thus every deficit has a subtraction at least \(21646746/10^{12}\). The driver also bounds \(\pi\) using Machin's identity and alternating rational bounds for both arctangents. For the finite lifetime objective an explicit uniform upper error is \(3/(4n)+1/(2n^2)\). Indeed the approximate static theorem of Füredi and Maleki allows \(3/(2n)\) in normalized live density, integrated for at most half a unit of time. For any fixed row the bound by the static envelope truncated by \(h\) and the active caps has variation at most \(2h\le1/2\): it increases to \(h\), then only decreases. Its right endpoint sum differs from its integral up to the last edge time by at most \(1/(2n^2)\). Extending the nonnegative integral to \(1/2\) only enlarges this upper estimate. For unrestricted finite Betti persistence add \(4\binom n2 n\lceil\sqrt n\rceil/n^4\); all terms vanish uniformly over fields. [Published static theorem, including the approximate version](https://arxiv.org/abs/1605.00528) · [Prefix-homology transfer](../TRANSFER.md)

**Location of the slack.** The last positive row, \(.00655<\delta\le .0066\), gives the minimum in this certificate. One earlier row differs by only \(18/10^{12}\). The selection algorithm deliberately thinned the witness sets in rows with surplus, so these close values do not locate an optimizer. Any hypothetical sequence approaching \(U_{\rm new}\) also has \(\sigma>1/200000\) eventually: when \(\sigma\le1/200000\), the cut comparison gives \(q\le B_*+3\sigma/2+10(3\sigma)^{4/5}<B_*+.0014\), strictly below the certified upper. For deciding \(C_*=B_*\), the low-variance limiting class, the analytic density tails, and the specific local patch classes have all been separated, but positive-variance states with intermediate density and incompatible defects remain. The integrated certificate controls their aggregate live area without proving a strict gap below \(B_*\).

## 5. A finite support reduction for outer state searches

**Lemma (compression at finitely many times).** Prescribe edge densities at \(m\) suffix snapshots and the original density. For any finite weighted triangle-free prefix order and any nonnegative linear combination of designated live masses at these times, there is a weighted template with the same \(m+1\) densities, at least the same linear objective, and independence number at most \(m+2\) in the last snapshot's graph on positive-weight types. Here a type is an independent clone class and the independence number counts types, irrespective of mass.

*Proof.* Retain the original and snapshot adjacency matrices and the indicators of protected edges at each snapshot. If \(m+3\) positive-weight types form an independent set in the last snapshot, they were independent in every previous graph too. Vary just their weights with all other weights fixed. Normalization, every prescribed density and the weighted protected objective are then affine in those weights, since there is no internal contribution from the chosen types. There are at most \(m+2\) homogeneous constraints on \(m+3\) variables, including conservation of mass, hence a nonzero null direction with both signs. Choose its sign to make the objective nondecreasing and follow it to the first zero weight. Removing a type cannot create a triangle that destroys a protected edge. Keep the original order on the remaining template pairs; the precisely preserved cumulative densities realize the required cut times by weighted pair blocks. Iteration terminates. On an ordered pair block the full snapshot is taken after the entire block, so no claim about preserving the integral inside that block is needed. For finite snapshots coming from an unweighted graph take one type per vertex and weight \(1/n\). The argument preserves neither a specified variance nor a separate edit statistic; imposing them would need additional inputs.

For \(m=1\), every live edge's neighbors at either fixed endpoint in the live graph are independent in the current graph, as an edge between two such neighbors would kill both protected incidences. The live graph on positive types therefore has maximum degree at most three. For any \(\epsilon>0\), live mass incident to types of weight less than \(\epsilon\) is bounded by \(3\epsilon\): sum over all endpoints the endpoint mass times the total mass of its light live neighbors. Consequently all but \(3\epsilon\) of the pointwise live reward can be certified on at most \(1/\epsilon\) heavy types after compression. The light types can still carry a substantial fraction of the prefix density and total edge density. This lemma gives a structural reduction for a pointwise relaxation and does not solve the ordered far-set problem.

Two examples delimit the reduction. Take \(H=J=\{x_1y_1,x_2y_2\}\) with weights \(1/4\) on each \(y_i\) and weights \(1/4+t,1/4-t\) on \(x_1,x_2\). Both the edge density and the live objective stay \(1/8\), but \(\mathbb E f^2=1/16+t^2/2\). Eliminating a positive type can therefore change the prescribed defect and variance. Also take two cliques of arbitrary equal finite order joined just by a perfect matching, with the matching as the original graph. Every matching edge survives, and the current graph has independence number two. A bound on independence number does not bound the total number of live types. This explains the need for a weight threshold in the one-snapshot conclusion.

## Reproduction and formal scope

From this directory run

```sh
PYTHONDONTWRITEBYTECODE=1 python3 verify_global_bridge.py
lean -DwarningAsError=true -o /tmp/SecondOrderAlgebra.olean SecondOrderAlgebra.lean
```

The global driver compiles two C++17 integer programs in a temporary directory with undefined-behavior sanitization, regenerates all cut-repair bounds, replays every selected positive query, and integrates the exact caps. Its second geometric implementation is the original canonical LII test with increased depth and visit limits. It uses 64 cut cells for 114 queries and 128 for the other 149. The independent implementation uses 64 for all 263. Its full replay visited 71,032,356 support boxes; the canonical implementation visited 68,318,468. Both exited successfully. All positive-exit criteria and the mathematical inequalities are unchanged. The rational computations and the integer range arguments do not depend on the sanitizer.

The Lean 4.24.0 kernel checked ten standalone scalar declarations. In particular, `squareRootBudget` proves \(x^2\le2mg\Rightarrow 2d(x-dg)\le m\) for nonnegative \(x,m,g\), including zero, and `rectangleAllocation` proves the weighted allocation of the destroyed rectangle from bounds on its two deficits. The other statements cover an inversion margin and its quadratic tail estimate, curvature-based reoptimization, charging two gains to one loss, a rectangle residual, absorption of two scales, and two factorizations. They formalize these scalar statements given their hypotheses. Convergence of the ordered hierarchy, the chronological estimates input to the charging, and the full global bound are mathematical and computer-assisted results. [Lean source](SecondOrderAlgebra.lean) · [Kernel output and axiom reports](lean_replay.log)
