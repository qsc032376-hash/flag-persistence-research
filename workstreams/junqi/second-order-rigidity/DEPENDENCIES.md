# Dependencies of the research claims

The arrows point from an input to a conclusion that uses it. The local chronological proofs and the unrestricted numerical certificate form independent branches. References below state which earlier results are used.

~~~mermaid
flowchart TD
    B["Exact biclique path and curvature"] --> P["Internal path deficit and stability"]
    B --> T["Per-fill proof with a common degree trim"]
    T --> H["Exact optimum for arbitrary thin hole patterns"]
    T --> M["Signed maximum-missing-degree upper"]
    P --> K["Root-clock and stop-clock bounds"]
    R["PR 7 first variation and joint-face counting"] --> K
    H --> S["Uniform local rigidity for all single rectangles"]
    M --> S
    K --> S
    M --> D["Canonical marked-core alternatives"]
    U["Uniform imperfect-core tangent and diffuse bounds"] --> D
    K --> N["Signed comparison permitting internal originals"]
    M --> MD["Positive column degree and internal-original control"]
    MD --> MT["Positive total minimum degree, arbitrary initial cut"]
    U --> MT
    MT --> O
    D --> O["Remaining centered inequality"]
    O --> F["Conditional local-to-global bridge"]
    L["LII geometric inequalities and repair audit"] --> G["263 verified caps and global upper"]
    X["All-fields transfer"] --> G
~~~

* The complete-bipartite finite and limiting optimum supplies the pooled priorities, the strict maximizing aspect and its curvature. [Biclique optimum](../BIPARTITE_OPTIMUM.md) · [Exact curvature](../exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md)
* PR #7 supplies compact typed order laws, the one-root optimizing face, its equality chronology and the direct two-exception coefficient bound. Its exact support-completion value is an attainable comparison in the rectangle proof. [PR #7 ledger](../exceptional-vertex-rigidity/RESULTS.md)
* The induced-core tangent is centered at the actual finite core score. Its signed diffuse companion permits nonuniform omissions under a maximum-degree condition. [Imperfect-core theorem](../exceptional-vertex-rigidity/HIGH_DEGREE_EXCEPTIONS.md)
* The graph-limit comparison identifies the fixed-prefix objective and permits support purification of fractional weights. The all-fields transfer is needed only for the unrestricted persistence conclusion. [Ordered graphon theorem](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md) · [Transfer](../TRANSFER.md)
* The global upper uses the published static triangle-free-edge envelope, the established repair and cut constraints and the independently replayed LII geometric dual. The local-to-global argument also uses the convergence and matching constraints of the finite hierarchy. [Global audit](../global-structural-theory/GLOBAL_CERTIFICATE_AUDIT.md) · [Hierarchy](../global-structural-theory/UNRESTRICTED_PROOF_ARCHITECTURE.md)
* The Lean file verifies ten algebraic statements. The mathematical limits, optimal-chronology characterization and integer global search have separate proofs or replays. [Kernel source](SecondOrderAlgebra.lean) · [Scope and replays](CERTIFICATES.md)

The result ledger encodes the corresponding dependencies and proof status for programmatic inspection. [Ledger](result_ledger.json)
