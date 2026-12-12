# Uniform local rigidity and the sharp local persistence coefficient

**PROVED — ANALYTICAL.** Write $B_*=F(\alpha_*)$ and let $D_*$ be unordered edit mass to the nearest spanning biclique whose smaller side has mass $\alpha_*$. For every triangle-free designated prefix, allowing every legal suffix,
$$
        0<D_*\le D_0\quad\Longrightarrow\quad
        q(H)\le B_*-D_*^2/100
$$
for a universal $D_0>0$. This includes prefixes with isolated vertices, internal originals, overlapping exceptional neighborhoods, and concentrated ordinary holes. For sufficiently large finite $n$ and $D_n\le D_0/2$ one may add $3/n$ to the upper, with the target size rounded down. The effective continuation gives radius $10^{-1000000}$ with coefficient $0.1598167563$. [Effective theorem](../effective-local-radius/EFFECTIVE_LOCAL_RIGIDITY.md) [Unrestricted proof and finite transfer](UNRESTRICTED_LOCAL_RIGIDITY.md)

The exact limiting coefficient is
$$
 \lim_{\epsilon\downarrow0}\inf_{0<D_*(H)\le\epsilon}
       \frac{B_*-q(H)}{D_*(H)^2}
    =\frac{-F''(\alpha_*)}{2(1-F''(\alpha_*))}
    \in(0.1598167563505,0.1598167563508).
$$
A slightly misproportioned biclique with an isolated class realizes the limit. In particular the stronger coefficient $0.1598$ holds for a sufficiently small universal radius. The proof does not assign a finite radius to the endpoint coefficient. [Sharp lower ratio and matching construction](SHARP_LOCAL_MODULUS.md)

**PROVED — RESTRICTED CLASS.** In the assignment's cyclic band, two exceptional classes of mass $r/2$ have disjoint smaller-side neighborhoods of mass $\sqrt r$ and every exceptional cross-class pair is original. If the ordinary core omits band mass $Lr^2$, then for every fixed $L>0$
$$
 q(H_r)=B_*-\left(\alpha_*^2/2+L K_{\rm band}\right)r^2+o(r^2),
 \qquad 0.05143316925710<K_{\rm band}<0.05143316925711 .
$$
Here $D_*=\alpha_*r+o(r)$. The upper uses the minimum unavoidable missing mass in the still-inactive rectangle along the optimal ordinary path. Opposite rank orders on the two circle coordinates attain the bound. [Band proof and exact formula](TWO_CLASS_RESIDUAL_MODEL.md) · [Arbitrary diffuse masks](DIFFUSE_MASK_VALUE.md)

## How the local proof handles the exceptional vertices

For one fixed near-optimal-size cut remove the vertices beyond a constant missing-degree cap, then reabsorb the ones close to either complete neighbor class. Triangle-freeness ensures the enlarged ordinary core is bipartite. All remaining roots have a fixed positive deficiency on each ordinary side. Call their mass $t$ in ordinary-core units, the ordinary missing area $D$, the ordinary smaller proportion $a$, and the average original degree to this side $\bar d_A$. Nearly optimal orders satisfy the single signed upper
$$
 (1+t)^4q\le (1+t)^4F(a/(1+t))-\tfrac12[D+t(a-\bar d_A)]^2+o((D+t)^2).
$$
At a fill, ordinary originals already destroyed provide a positive debit proportional to its delay on the ordinary internal clock. At a root contact, pairs unavailable in its two contacted sets constrain both its possible earnings and those of ordinary originals. An almost maximizing partial root has all its smaller-side contacts at clock zero; the ordinary originals missing at those contacts produce the mixed term in the square. The full positive inversion loss remains available for core-order reoptimization. Root averages and the ordinary deficit are taken on the same realized order. Finally the strict aspect curvature and an actual comparison cut convert the square into a penalty in $D_*$. [Trimmed clock receipts](UNIFORM_TRIMMED_CLOCK.md) · [Partial-root audit](PARTIAL_ROOT_AUDIT.md) · [Centered inequality for the PR #8 marked set](CENTERED_ATTACHMENT_INEQUALITY.md)

| Status | Additional result |
|---|---|
| PROVED — ANALYTICAL | Exact finite synchronization comparison for independent isolated vertices on an arbitrary triangle-free core. [Proof](ISOLATED_VERTEX_COMPARISON.md) |
| PROVED — RESTRICTED CLASS | Local tangent and ordinary-mask variational estimates, a linear row-cap versus column-degree theorem, and simultaneous repair of diffuse core holes. [Perturbed clocks](ROOT_CLOCK_PERTURBATION.md) · [Mean hole bound](DEFECTIVE_CORE_INTERACTION.md) · [Directed charges](ORIENTED_BOND_CHARGING.md) · [Simultaneous repair](MULTI_ROOT_CHARGING.md) |
| PROVED — ANALYTICAL | An adaptive degree cutoff gives quantitative orientation and mass restrictions; a separate signed peeling argument removes strictly lossy roots. [Adaptive thresholds](LOW_DEGREE_DECOMPOSITION.md) · [Peeling proof](PEELING.md) |
| DISPROVED | Internal exceptional originals can retain positive cubic gain against the best retiming on the same projected order. Finite attachment increments can also have either sign. [Counterexamples and exact witnesses](COUNTEREXAMPLES.md) |
| PROVED — COMPUTER-ASSISTED | Outward rational numerical enclosures and exact finite comparisons have independent replay instructions. [Certificates](CERTIFICATES.md) |
| FORMALLY VERIFIED — LEAN | The Lean 4.24.0 kernel accepted twelve scalar lemmas, including the centered rearrangement, common-loss allocation and sharp quadratic balance. Graph limits, root chronology and the local theorem use ordinary mathematical proofs. [Lean source](LowDegreeAttachmentAlgebra.lean) · [Kernel output](lean_replay.log) |
| CONDITIONAL | A strict macroscopic separation would give global uniqueness and attain the complete-bipartite constant over every field through the existing transfer. [Global reduction](../second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md) |
| OPEN | Macroscopic separation, $C_*=B_*$, and the optimal cubic term for the residual band. The all-fields unrestricted interval remains $B_*\le C_*\le0.04535537919350359\ldots$. [Remaining questions](OPEN_OBSTRUCTIONS.md) |

[Coverage of all local regimes](REGIME_COVERAGE.md) · [Proof dependencies](DEPENDENCIES.md) · [Machine-readable ledger](result_ledger.json)
