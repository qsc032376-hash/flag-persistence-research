# Second-order rigidity and the unrestricted single-rectangle value

The arbitrary-interleaving problem for the requested rectangle has an exact answer. At $a=\alpha_*$, $s=1/8$ and every $0<e\le10^{-15}$,
$$
        q^{\max}=B_*-\frac12(e/8)^2-\frac{e^3}{48}.
$$
Filling all missing cross pairs first attains this value. The upper covers every chronology, including interleavings that preserve large numbers of originals relative to their own fill-first projection. For the entire family of binary single rectangles there is a uniform local upper $B_*-D_{\alpha_*}^2/20$ at sufficiently small actual edit, including transitions where either side's exceptional vertices approach isolation. [Exact theorem](RECTANGLE_INTERLEAVING.md) · [Family-wide local theorem](LOW_DEGREE_TRANSITION.md)

There is also a local theorem for general triangle-free prefixes with minimum original degree at least $\delta n$, for each fixed $\delta>0$. At sufficiently small actual edit it gives $Q^*/n^4\le B_*-D_*^2/100+4/n$, allowing internal original edges. Any continuum countersequence to strict local rigidity must therefore have a mass of low-degree vertices asymptotically larger than $D_*^2$ below every fixed threshold $0<h<\alpha_*/2$. [Minimum-degree theorem and low-degree corollary](MINIMUM_TOTAL_DEGREE.md)

The unrestricted asymptotic degree-one persistence constant, over every coefficient field, now satisfies
$$
 0.0437272942214410\ \le B_*\le C_*\le
 \frac1{48}+\frac{\pi}{128}-\frac{10823373}{500000000000}
 =0.04535537919350359\ldots .
$$
The exact improvement over the preceding upper bound is $1970574/10^{12}$. The local theorems concern the normalized designated-original lifetime $Q^*/n^4$. Only the unrestricted leading extremal value is identified with homological persistence by transfer. [Global proof and caps](GLOBAL_EXCLUSION_BRIDGE.md) · [All-fields transfer](../TRANSFER.md)

## Theorems and scope

| Status | Result |
|---|---|
| PROVED — RESTRICTED CLASS | For any fixed $0<s<a$ and sufficiently small fast width $e$, all binary patterns of cross holes supported on $X\times Y$ have exact value $F(a)-D^2/2-\frac12\int_0^e r^2d^\downarrow(r)dr$. Here $D$ is total missing mass and $d^\downarrow$ is the sorted original missing degree. The proof includes overlapping supports, no lower bound on $D$, the near-square limit, and explicit sufficient rates near $s=a$. An independent three-interval proof gives the $s\le1/8$ case up to $e=10^{-22}$. [Arbitrary patterns](RECTANGLE_INTERLEAVING.md) · [Independent proof](UNIFORM_LOCAL_RIGIDITY.md) |
| PROVED — RESTRICTED CLASS | For a single rectangle at any starting aspect, some $D_0>0$ works simultaneously for every $0<D_*\le D_0$ with loss $D_*^2/20$. For sufficiently large $n$ and $D_n\le D_0/2$, the finite upper has explicit additive $2/n$. The threshold for this general statement is existential. [Theorem](LOW_DEGREE_TRANSITION.md) |
| PROVED — ANALYTICAL | The core deficit decomposes into loss of live credits, internal pair-capacity slack, interruption of the two pooled blocks and weighted priority inversions. Integrated squared distance to nested cliques is $O(\delta)$; early growth on the wrong side costs linearly in its radius. The radial square-root gain has the sharp coefficient. [Decomposition and stability](CORE_ORDER_STABILITY.md) |
| PROVED — RESTRICTED CLASS | With a fixed independent partial smaller-side neighborhood the maximal reoptimization contribution is exactly $k_f=6B_*+a^2F''(a)/2-a/2\in[.002115519068041,.002115519068043]$. It accounts for the positive term isolated in PR #7. For the entire flat population, including delayed perfect clones, the gain attributed to stopping times cancels against the direct two-root loss. This yields a uniform absolute $o(t^2)$ upper remainder on the complete core and equality through second order for independent smaller-side exceptions. Here $t$ is added mass in core units. [Coefficient](REOPTIMIZATION_GAIN.md) · [Contact bounds](CORE_CHRONOLOGY_STABILITY.md) · [Stopping law](CLONE_STOP_CLOCKS.md) |
| PROVED — RESTRICTED CLASS | For $a\in[.432,.433]$, if no row misses more than $10^{-52}$ absolute vertex mass and no column more than $1/8$, then $q\le F(a)-D^2/2$ for every order, even when holes meet every row and column. Consequently $q\le B_*-.1D_*^2$ in the limit, with uniform finite $O(1/n)$. [Maximum missing-degree theorem](MAXIMUM_MISSING_DEGREE.md) |
| PROVED — RESTRICTED CLASS | For a triangle-free prefix with minimum original column degree $d>0$, maximum row omission at most $10^{-14}d^6$ suffices for $q\le F(a)-D^2/4$, with unrestricted endpoint supports and finite additive $2/n$. A sharper upper retains an explicit cubic remainder. [Positive column degree](POSITIVE_COLUMN_DEGREE.md) |
| PROVED — RESTRICTED CLASS | For full positive biclique support, a truncated rearrangement bound gives a loss of at least $e^2m^2/2+em^3/6$ for slow-side deficient rows of mass $e$ and average missing mass $m\le1/8$. Both terms use actual missing mass $em$ and hold uniformly on diagonals. Fractional deficits also combine with a structural zero patch in the stated marginal ranges. [Near clones](NEAR_CLONE_RIGIDITY.md) · [Remainders](UNIFORM_REMAINDERS.md) |
| PROVED — RESTRICTED CLASS | For every fixed $\delta>0$, **all triangle-free prefixes** with original minimum degree at least $\delta n$ satisfy $Q^*/n^4\le B_*-D_*^2/100+4/n$ at sufficiently small actual edit. The locality radius depends on $\delta$. Even $O(D_*^2)$ exceptional mass below a fixed degree floor preserves a quadratic gap. [Minimum-degree theorem](MINIMUM_TOTAL_DEGREE.md) |
| PROVED — ANALYTICAL | The finite signed internal-edge comparison credits each retained original once at its earliest additional witness. Delayed-fill charging uses per-fill debits and, in the alternate bond proof, charges pairs of original and fill incidences with explicit multiplicity. [Internal originals](INTERNAL_EDGE_COMPARISON.md) · [Bond charges](DELAYED_FILL_CHARGING.md) |
| PROVED — RESTRICTED CLASS | Trimming at actual defect threshold $D^\theta$, $3/4<\theta<1$, permits arbitrary triangle-free attachments on $O(D^{3-2\theta})$ vertices under the signed diffuse-core hypotheses. A separate fixed-threshold trimming gives necessary concentration and one-root flatness for every remaining near-benchmark sequence. [Multiscale theorem](MULTISCALE_DEFECT.md) · [Exhaustive alternatives](REGIME_COVERAGE.md) |
| DISPROVED | The surplus over the fill-first projection can stay of constant order at $a=\alpha_*$ as the width vanishes. The induced internal-order regret is essential. At skew aspect a feasible delayed schedule beats **optimal** fill-first by more than $.0007663$ uniformly on a closed three-dimensional box; the unrestricted value there is below $.03247$. [Orders and exact comparisons](COUNTEREXAMPLES.md) |
| PROVED — COMPUTER-ASSISTED | Rational geometric certificates on 14 deficit slabs plus a tail give the new all-fields upper. Both implementations certify every one of the 263 selected caps. The independent finite chronology checks and interval grids certify their stated cases and domains. [Global certificates](global_bridge_caps.json) · [Two global replays](global_bridge_replay.log) · [Local architecture](CERTIFICATES.md) |
| FORMALLY VERIFIED — LEAN | The Lean 4.24.0 kernel accepted ten additional scalar lemmas for weighted inversion, gain optimization, nonduplicated charging, rectangle allocation and error absorption. The graph-theoretic and limiting proofs are outside this formalization. [Source](SecondOrderAlgebra.lean) · [Axiom reports](lean_replay.log) |
| CONDITIONAL | Strict local exclusion at all sufficiently small actual edits would leave the compact macroscopic problem described in the global bridge. A finite certificate follows from strict separation and convergence of the matching-moment hierarchy on the specified positive-triple-defect threshold. [Precise implications](GLOBAL_EXCLUSION_BRIDGE.md) |
| OPEN | Universal local rigidity for every triangle-free prefix and $C_*=B_*$. The remaining comparison concerns the score gain of the rejected vertices over an already imperfect core, jointly with possible internal originals. A universal weaker positive modulus is also open. [Centered remaining inequality](OPEN_OBSTRUCTIONS.md) |

## Reproduction

Use the standard-library Python replays and C++17/C++20 compilers from this directory. Each local assertion is analytical unless stated as a finite or interval calculation. The numeric widths and continuous-domain bounds use rational inequalities. The finite search examined 93 cases and 1,888,160 exact symmetry-reduced states. Counts for the unrestricted upper are 71,032,356 and 68,318,468 geometric boxes respectively.

~~~sh
python3 -B verify_patch.py
python3 -B verify_width_extension.py
python3 -B verify_positive_column_degree.py
python3 -B verify_reassignment.py
python3 -B verify_delayed_fill.py
python3 -B verify_internal.py
python3 -B verify_core_chronology.py
python3 -B verify_multiscale.py
python3 -B rectangle_search.py
python3 -B verify_finite_orders.py
python3 -B four_class_hierarchy.py four_class_boxes.json --check four_class_certificates.json
python3 -B verify_four_class.py
PYTHONDONTWRITEBYTECODE=1 python3 verify_global_bridge.py
lean -DwarningAsError=true -o /tmp/SecondOrderAlgebra.olean SecondOrderAlgebra.lean
~~~

[Machine-readable result ledger](result_ledger.json) · [Theorem dependencies](DEPENDENCIES.md) · [Certificate details](CERTIFICATES.md)
