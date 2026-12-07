# Unrestricted asymptotic rigidity

The unrestricted value $C=\lim Q_n/n^4$ equals the maximum of an explicit deterministic ordered-graphon functional. Every extremizing prefix sequence has a subsequence converging in edit distance, after relabeling, to an indicator graphon. The classification of those indicator graphons is open. Maximum-cut comparison cannot supply the proposed near-optimal SC-E hypothesis, even for connected five-class paths. In particular this work does **not** establish $C=B_*$.

| Question | Result |
|---|---|
| What information must a graph limit retain? | A compact representation uses the birth clock, prefix indicator, and a credited death time. Its exact fixed-prefix maximum is (1) of the graph-limit note. Purification eliminates pair randomness from an unrestricted maximizing order. |
| Which diffuse defects can survive? | For prefix $W$ and support $S=1_{W>0}$, $V_W\le V_S-(\int(S-W))^2/8$ in ordered-pair units. For full biclique support the right side is an explicit signed upper bound. For a uniformly thinned biclique the exact envelope is $\rho F(p)+\rho(1-\rho)(2p(1-p))^2/8$. |
| Does edit closeness determine the split? | Yes, at the benchmark. For cut defect masses $i,d$ the upper score is $F(p)+i/2+10d^{4/5}+O(1/n)$. At a nondegenerate split there is also a lower comparison linear in the missing mass. Hence the smaller side converges to $\alpha_*$ whenever such cuts have $i+d=o(1)$. |
| How strong could signed stability be? | A full-support family at nearest-biclique distance $d$ has loss $(1/2+o(1))d^2$. Any universal power must have $r\ge2$, and at $r=2$ the coefficient is at most $1/2$ for unordered edits divided by $n^2$. |
| Is completion first universal on connected binary rectangles? | No. On 13 vertices a complete order earns 574 while the exact completion-first maximum is 569. An infinite four-class family beats its own full biclique and proves a strict jump of the optimized envelope under vanishing random sprinkling. |
| Do the SC-E witnesses persist under blow-up? | The two supplied graphs independently score 155 and 161. Only the first is a tree. Their uniform blow-ups eventually obey SC-E. Nonuniform blow-ups of either witness violate even the unpenalized maximum-cut comparison arbitrarily close to the benchmark, including on normal orders. The construction also defeats cuts within $o(n^2)$ crossing edges of maximum. A separate 19-vertex order refutes the finite two-thirds version. |
| What transfers to homology? | For normal orders with free prefix tending to $W$, $\limsup P/n^4\le V_W$ uniformly in the field. An actual stage of every near-maximizing order lies within $o(n^2)$ edits of its free graph. For an exact maximizer every nonbridge free edge precedes the first legal edge. |
| Which structural inequality would finish the proof? | For the benchmark upper bound it suffices to prove that some globally maximizing deterministic support has zero one-edge-triple density. To obtain both that bound and Task A it is necessary and sufficient that the right derivative at zero of $\max(V+\lambda\sigma)$ vanish. This last condition has an explicit two-sided finite approximation scheme; controlling the derivative uniformly remains open. |

Proofs and certificates are collected here. [Maximum cuts and blow-ups](SC_E_AUDIT.md) · [Compactness, support filling, and deterministic orders](GRAPH_LIMIT_REDUCTION.md) · [finite cut comparison and diffuse families](ASYMPTOTIC_RIGIDITY.md) · [normalization, closure, variation and the scalar criterion](STRUCTURAL_LEMMAS.md) · [sharpness and counterexamples](COUNTEREXAMPLES.md).

## What the reduction leaves open

A deterministic triangle-free support can have positive one-edge-triple density: a five-cycle blow-up and a biclique with a genuine missing rectangle are examples. Purifying such a prefix by its existing support gives no gain. For a bipartite candidate at the benchmark, any genuine hole of unordered mass $d$ would require a downward jump of at least $B_*-F(p)+d^2/2$ under arbitrarily light random filling. Unqualified lower semicontinuity fails, as shown by the connected four-class example. The remaining classification need only address deterministic orders and may impose the rooted first/second variation tests, the clipping-loss inequality for every feasible coarsening, and both kinds of suffix witness constraints. Proving that every maximizing order satisfying these conditions has $\sigma=0$ would force the unique limiting split. Proving that every *stationary* order is biclique would be stronger than required. For quantitative stability, $C(\lambda)\le C(0)+K\lambda^2$ near zero would suffice for a quadratic signed estimate. The finite hierarchy's $O((1+\lambda)/k)$ approximation error alone cannot imply this estimate. The current published global upper bound is $1/48+\pi/128-7103889/10^{12}$ from [XLVIII](../../../lean/FlagPersistenceLean-XLVIII/README-XLVIII.md).

## Audit of the base and dependencies

This branch includes the unrestricted 12-vertex commit `54be840` and merges main through `1dd7161` (XLVIII). The new research is in this directory so the earlier Junqi results keep their paths and contents.

* XLIII's one-suffix closure is a necessary state constraint, and XLIV's binary triangle constraints cover all ways an original can die. Fractional relaxation and independent maximization at each time can introduce slack. Our support and order comparisons keep both witness types in chronological order. The later weighted closure integral is explicitly an upper bound. [XLIII](../../../lean/FlagPersistenceLean-XLIII/README-XLIII.md) · [XLIV](../../../lean/FlagPersistenceLean-XLIV/README-XLIV.md)
* XLV and XLVI combine cut repair with a static envelope and certified bounds on ranges of parameters. Only the optional numerical support-excess cutoff uses XLVI's global constant. The compactness proof, fixed-prefix variational formula, and finite $4/5$ estimate use none of those numerical exclusions. [XLV](../../../lean/FlagPersistenceLean-XLV/README-XLV.md) · [XLVI](../../../lean/FlagPersistenceLean-XLVI/README-XLVI.md)
* XLVII optimizes **completion first** on a single binary rectangle. The witness for 912 was independently reproduced. The 574 versus 569 example refutes general completion-first optimality, and the repair branch XIX already implies a macroscopic obstruction. Section 4 of the graph-limit reduction explains why this does not extend to filling positive-density holes inside a fixed support. The subsequent audit of the supplied bundle independently reconstructs both nine-vertex witness orders. Neither SC-E nor the refuted cubic correction is assumed. [Source audit and arithmetic](COUNTEREXAMPLES.md)
* The restricted benchmark and its nondegenerate maximum use the inherited analytic proof and rational certificate. The homological corollaries use the established partition transfer and normalization argument. The probabilistic representation and graphon convergence theorems are stated as external inputs in the graph-limit note. No Lean kernel verification is claimed. [Restricted optimum](../BIPARTITE_OPTIMUM.md) · [Transfer](../TRANSFER.md)

## Reproduction

From the repository root run

```sh
python3 workstreams/junqi/asymptotic-rigidity/verify_rigidity.py --check
python3 workstreams/junqi/certify_constant.py
python3 workstreams/junqi/asymptotic-rigidity/verify_sc_e.py --check
python3 workstreams/junqi/asymptotic-rigidity/verify_sc_e_blowups.py --check
```

The first command uses the Python standard library, reconstructs the finite graphs, and compares all results with the [machine-readable certificate](certificates.json). It covers 66,560 prefix/internal-state combinations for the weighted incidence estimate, all 720 four-vertex edge orders for the inversion inequalities over GF(2) and GF(3), 4,096 patterns in a finite rectangular hole for the loss construction, four explicit matching moves, exact path and star suffix optima, and the rectangle grid values. The checker also constructs the 13- and 26-vertex late-fill orders and verifies the degree-four polynomial for the infinite family. A four-type stochastic schedule gives a rational check of support advancement and promotion. These are checks on formulas and examples. The all-fields and asymptotic conclusions use the proofs above.
