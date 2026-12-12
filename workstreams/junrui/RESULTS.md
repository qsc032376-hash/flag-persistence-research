# Size and field boundaries — Junrui

Research date: 2026-12-11. Mathematical proofs and exact executable certificates; no claim of peer review or proof-assistant verification. This work does **not** resolve the unrestricted bipartite-prefix conjecture or the optimal transfer-error exponent.

## Results and status

Let `P(pi;F)=sum_{i=1}^N beta_1(X(G_i);F)`, with `N=binom(n,2)`, and let `M_n(F)` maximize this over complete edge orders. Let `B_n` maximize over orders visiting any spanning `K_{p,n-p}`, with both parts nonempty. Let `Q_n` be the maximum prefix-only nontriangular-edge lifetime reward over all triangle-free designated prefixes, including disconnected ones. All times are edge indices, and a stage is counted after its edge insertion.

* **Proved here, using the published small-torsion classification:** `M_n(F)` is independent of the field for every `n<=11`. The extension from 10 to 11 uses a strict optimization exclusion, not an assertion that every 11-vertex graph has torsion-free homology.
* **Certified examples:** 11 is the smallest number of vertices for which an individual complete filtration can have field-dependent total persistence. Four explicit orders and integer torsion certificates are supplied. They do not give field-dependent maxima.
* **Proved here:** improve the lower transfer error to `A_n=N(n-1)-3(n-1)(n-2)/2`, and the upper error to an exact partition expression `E_n` below, giving `M_n(F)<=Q_n+sqrt(3/2)n^(7/2)+O(n^3)` uniformly over fields. The previous leading upper-error coefficient was 2. The exponent remains 7/2.
* **Computed here:** exhaustive labeled-state optimization for `n=2..6`; exact bipartite-restricted optima and every maximizing split for `n=2..120`; independently checked integer prefix corrections.
* **Open:** whether `M_n=B_n` at all larger sizes, whether any `M_n` depends on characteristic, and the best exponent for the optimized difference `M_n-Q_n`. A cubic same-order obstruction below does not establish a cubic lower bound for the difference of unrestricted maxima.

## 1. Prior results reviewed and what they actually say

The review included [Phase I](../../phases/persistence_phase1/README.md), [Phase II](../../phases/persistence_phase2/README.md), [Phase IV](../../phases/persistence_phase4/README.md), [Phase V](../../phases/persistence_phase5/README.md), [Phase VI](../../phases/persistence_phase6/README.md), and [Lean-XVII](../../lean/FlagPersistenceLean-XVII/README-XVII.md). Phase IV's counterexamples concern the **balanced** prefix; they are not counterexamples to `M_n=B_n`. Lean-XVII's five-vertex fixed-cut monotonicity counterexample concerns `Q^*(H)`, not `M_n`, and permits an isolated vertex. Neither establishes a size exception to arbitrary complete-bipartite optimality.

Separately reviewed remote results, pinned to the commits actually read:

* [Junqi's transfer proof, 19208d2](https://github.com/qsc032376-hash/flag-persistence-research/blob/19208d2357d9acc87c2ebaf26e7c538eafdb43c3/workstreams/junqi/TRANSFER.md): normal-order reduction, exact residual identity, and representative-part sampling.
* [Bipartite optimum, 5f3e936](https://github.com/qsc032376-hash/flag-persistence-research/blob/5f3e936085584686b65d680f3d06b12b14f14fd3/workstreams/junqi/BIPARTITE_RESULTS.md): finite restricted formula and all-field lower constructions.
* [Unrestricted n=12, 54be840](https://github.com/qsc032376-hash/flag-persistence-research/blob/54be8407c203f4fac4901e0df640a1cdbfa395c3/workstreams/junqi/N12_RESULTS.md): reports `M_12=520` over every field and every maximizer visiting `K_{5,7}`. Its 946-class exclusion computation was **not replayed here**. Do not substitute the older interval `[520,565]` for this branch's later result, or represent this session as a new independent verification of it.

The field input is [Adamaszek, Small flag complexes with torsion, Theorem 1](https://arxiv.org/pdf/1208.3892). It classifies torsion in integral first homology: none on at most 10 vertices, and precisely four graphs up to isomorphism on 11 vertices. The first four graph6 strings in its source appendix are reproduced as graph data in the verifier; the downloaded source is not required to reproduce this work. We independently compute their integral first homology below. Minimality uses the published classification, whose large enumeration is not rerun here.

## 2. Field theorem and the 11-vertex optimization exclusion

For any graph `G`, write

`H_1(X(G);Z) = Z^b + direct_sum_j Z/d_j`.

The universal coefficient theorem has no Tor contribution from `H_0`, since `H_0` is free. Consequently

`beta_1(G;F_p) = b + t_p(G)`, where `t_p(G)=#{j:p divides d_j}`,

and characteristic zero gives `b`. Extension of the prime field does not change matrix ranks. Thus the coefficient field matters only through its characteristic, and

`P(pi;F_p) = P(pi;Q) + sum_i t_p(G_i)`.

In particular `M_n(F_p)>=M_n(Q)`. Existence of one torsion stage proves dependence of that order, but proves dependence of the maximum only if some order satisfies `P(pi;Q)+sum_i t_p(G_i)>M_n(Q)`.

The published classification immediately proves field independence of every order, hence of `M_n`, for `n<=10`. For 11 vertices the four graphs have 32, 30, 31, 30 edges, respectively, and integral first homology `Z/2`. In [torsion_witnesses.json](torsion_witnesses.json), insert all graph edges lexicographically, then all missing edges lexicographically. The totals in characteristic zero and two are respectively `(103,104)`, `(87,89)`, `(100,101)`, `(94,95)`. Characteristic three agrees with zero. These are minimal-size examples of **individual-order** dependence.

The integral certificate uses a spanning forest to identify the graph's cycle lattice with its nonforest edge coordinates. Project the signed triangle columns to these coordinates. Successive pivots of value `+1` or `-1`, with integer row and column operations, leave one row whose nonzero entries all have absolute value two. Their gcd is two, and there are no other remaining rows. This proves `H_1=Z/2` over the integers, rather than merely comparing two finite fields. The verifier also calculates ranks over the rationals and characteristics 2, 3 and 5.

**Theorem.** `M_11(F)=M_11(Q)` for every field.

**Proof.** An optimum can be put in normal form: a connected triangle-free prefix `H` followed by triangle-creating insertions. To see this, interchange a triangle-creating edge immediately followed by a triangle-free insertion. The former induces a surjection on `H_1`, by eliminating the new edge using a triangle boundary, whereas the latter induces an injection. The swapped middle Betti number is at least the old one, and both insertion types remain unchanged. Sort these inversions. Suffix insertions cannot connect different components, so the prefix is connected. Its size `h` lies between 10 and 30, and its Betti number is `h-10`; subsequent Betti numbers cannot increase.

For a triangle-free graph with `e` edges, incidence rank `r` implies

`e <= floor((r+1)^2/4)`.

Indeed identify one vertex from each nontrivial component into a single vertex. The resulting connected graph has `r+1` vertices, the same edges, and remains triangle-free: a cycle cannot traverse two distinct original components through only their shared vertex. Apply Mantel's theorem. Put `s(e)=min{s:floor(s^2/4)>=e}` and `U_e=e-s(e)+1`, with `U_0=0`. The inclusive normal prefix has total at most `sum_{e=1}^h U_e`.

Suppose a normal order encounters a torsion graph at stage `t`. Necessarily `t` is 30, 31 or 32 and `h<t`, since the torsion graph contains triangles. At and after that stage its first Betti number over **any** field is at most one. Thus its entire total is at most

`sum_{e=1}^h U_e + (t-h-1)(h-10) + (55-t+1)`.

Maximizing this integer expression over `10<=h<=min(30,t-1)` gives 266, 285 and 304 for `t=30,31,32`. The [explicit 55-edge bipartite witness](bipartite_witness_n11.json) attains 350, so no normal optimizer in any field visits a torsion graph. Its value is field-independent by the graph formula during the triangle-free prefix and the join formula during the suffix; signed matrix ranks in characteristics 0, 2 and 3 independently check the profile. Every stage in a normal optimizer is therefore torsion-free. Its objective agrees with characteristic zero, proving `M_11(F)<=M_11(Q)`; the reverse inequality was already established. QED.

This proves field independence, **not** `M_11=350`. Combining with the separately reported all-field `n=12` result would place the first possible field-dependent maximum at `n>=13`; the independently established threshold in this work alone is `n>=12`.

For arbitrary `n`, there is also an elementary finite bound on exceptional primes. In cycle coordinates every triangle column has squared norm at most 3. A nonzero maximal rank minor of rank `r` therefore has absolute value at most `3^(r/2)` by Hadamard's inequality. For a prime above this number, that minor remains nonzero, so modular and rational ranks agree. Since `r<=binom(n-1,2)` for every graph on `n` vertices, every order and every maximum agrees with characteristic zero whenever `p>3^(binom(n-1,2)/2)`. This crude finite bound is not a practical estimate of the smallest exceptional prime.

## 3. Size boundary and exact finite corrections

The status of a spanning complete-bipartite optimizer is:

| n | Existence/status | Evidence |
|---|---|---|
| 2,3 | Yes; zero persistence | Elementary and new labeled DP |
| 4..6 | Yes; maxima 1,5,16 | New exhaustive rational/F2/F3 DP; all-field conclusion also follows from the torsion theorem |
| 7..9 | Yes in archived computations; maxima 37,74,134 | Phase I/II computations, not rerun here; field extension follows from the torsion theorem |
| 10,11 | Not settled by this work | Restricted values 221,350 are lower bounds; field independence does not settle structure |
| 12 | Yes, `K_{5,7}`, in the separately reported all-field certificate | Pinned remote result above, not replayed here |
| >=13 | General existence remains open here | Restricted optimizers alone do not certify unrestricted optimality |

There is no nonempty two-part spanning bipartition for `n=1`; that degenerate convention is excluded.

For `1<=p<=q`, the exact **inclusive prefix** contribution through `K_{p,q}` is

`P_pre(p,q) = (pq)^2/2 + p^3/6 - p^2 q - pq^2/2 + pq - p/6`.  (1)

To prove it, use the prefix incidence-rank capacity bound in Phase V and its attaining order: activate vertices alternately through `K_{p,p}`, then add the remaining `q-p` vertices on the larger side. Activating the j-th small-side vertex contributes `j-1` edges of rank `2j-2`, and the j-th large-side vertex contributes `j` edges of rank `2j-1`. Each remaining large-side vertex j contributes `p` edges of rank `p+j-1`. Thus the rank sum is

`R = sum_{j=1}^p [(j-1)(2j-2)+j(2j-1)] + sum_{j=p+1}^q p(p+j-1)`

`  = -p^3/6 + p^2q + pq^2/2 - pq/2 + p/6`.

Subtract from `sum_{e=1}^{pq}e=pq(pq+1)/2` to obtain (1). With `x=p/n`, `y=q/n`, this is exactly

`P_pre/n^4 = x^2y^2/2 - (x^2y+xy^2/2-x^3/6)/n + xy/n^2 - x/(6n^3)`.

The verifier compares (1) to the independent capacity sum for every split through 120 vertices. The suffix optimum is calculated by clique-expansion block DP. If i and j expansions have been completed, the reduced component counts are `p-i-1,q-j-1`; an i-th expansion on the first side has i edges, each scoring `(p-i-1)(q-j-1)`. The two predecessor choices give the exact recurrence by Phase V's block-interchange argument. A second, rational smoothed-profile formula checks all splits through 32 vertices.

[bipartite.csv](bipartite.csv) records all maximizing splits, not just one. The first restricted strict improvement over the balanced split is `n=12` (520 versus 519). Balanced optimality returns at 13,15,17,19. The first odd strict improvement is 21 (6301 versus 6276). Phase IV's analytical families already prove strict balanced failure for all even `n>=12` and odd `n>=21`, so these computations locate the restricted transition exactly rather than extrapolating from a sweep. They do not rule out an earlier unrestricted nonbipartite improvement at 10 or 11.

## 4. Sharper finite transfer

### Lower bound

For any designated triangle-free prefix let `L_i` be its live edges and `R_i=G_i-L_i`. No triangle boundary uses a live edge, so subtracting `beta(G)=|E(G)|-n+c(G)-rank(boundary_2)` gives

`beta(G_i)-|L_i| = beta(R_i) - (c(R_i)-c(G_i))`.

The component difference is at most `min(i,n-1)`. A nontriangular edge needs at least one missing incident edge for each of the other `n-2` vertices. These missing edges are distinct. Consequently `L_i` is empty when `i>N-n+2`. Summing the component bound only through `N-n+2` gives, for `n>=2`,

`A_n = N(n-1) - 3(n-1)(n-2)/2`,

`M_n(F) >= Q_n - A_n`.  (2)

This improves the quoted lower error by an exact quadratic term. It is sharp as a universal formula at `n=2,3,4`, where the independently computed `Q_n-M_n` equals 1,3,9 respectively. No asymptotic sharpness assertion follows.

### Upper bound by exact collision counting

Partition the vertices into k nonempty parts of sizes `s_1,...,s_k`. Put

`I=sum_a binom(s_a,2)`, `a_k=kn-k(k+1)/2`,

`D=N(N+1)/2 - 3 sum_{a<b<c<d} s_a s_b s_c s_d`,

`E(s_1,...,s_k)=(N-I)a_k+D`.  (3)

**Theorem.** For every field, `M_n(F)<=Q_n+E(s_1,...,s_k)`.

Here is a self-contained refinement of Junqi's representative sampling proof. Normalize an optimal order with free prefix H. Choose one representative independently and uniformly in each part. Expand the induced representative graph H back to its parts, obtaining a triangle-free graph J. Restrict the entire edge order to representatives, expand each representative edge into its complete cross-part block, and append within-part edges.

A successful ordered pair `(e,f)` has four distinct parts, its earlier edge e belongs to H, and e is nontriangular on the representatives immediately after f. It contributes at least the product of the four part sizes to the expanded J-prefix reward. Indeed any triangle would project to an existing representative triangle, and distinct pairs count distinct edge-index incidences. Call the weighted count W. Then `W<=Q^*(J)<=Q_n`.

For an original insertion f across parts C,D, condition those two representatives to be its endpoints, choosing the other representatives independently. Call their set S. Projection of triangle boundaries to edge coordinates outside S provides a unit pivot for each edge witnessed by a common neighbor in S. For every remaining outside suffix edge, its triangle at birth provides a chronological pivot: its other suffix edges were earlier. After eliminating the unit coordinates, these pivots remain triangular and independent. Hence

`beta(G_i)<=a_i(S)+|U_i(S)|`,

where `U_i(S)` consists of present H edges outside S with no common neighbor in S, and `a_i(S)<=a_k` counts incident present edges. This argument is valid in every field.

For an e in two further distinct parts, replace those parts' representatives by the endpoints of e. If e was in U before replacement, it still has no representative witness, since its own endpoints cannot witness e. Its probability of being in U is therefore at most its conditional probability of being a successful pair with f. Averaging W cancels exactly the four endpoint-selection probabilities against the four part-size factors. The sum of these good-pair probabilities is `E[W]`.

At a cross-part f, bound all remaining possible prefix edges in U by the number of **present** edges e whose combined endpoints with f use fewer than four parts. At a within-part f, use `beta(G_i)<=i`; all i pairs `(e,f)` with e already present are bad. There are only `N-I` cross-part steps at which the incident-edge error `a_k` is charged.

Across the whole order there are `N(N+1)/2` present-edge/insertion pairs, including diagonals. Each four-part vertex choice gives exactly three pairs of disjoint edges. Each is counted exactly once, with its earlier edge first, whatever the order. Thus the total number of bad pairs is **exactly D**, not an independent per-step worst-case estimate. Summing yields `P<=E[W]+(N-I)a_k+D<=Q_n+E`. QED.

For each k, choose parts as equal as possible, and minimize (3) over `1<=k<=n`. This finite, integer-computable minimum is our `E_n`; it does not assert optimality over all partitions. Retaining the old upper bound as well is harmless. With `k` nearest `sqrt(3n/2)`, elementary symmetric-sum expansion gives

`(N-I)a_k = n^3 k/2 + O(n^3)`,

`D = 3n^4/(4k) + O(n^3)`.

For example use `24 e_4=n^4-6n^2 sum s_a^2+3(sum s_a^2)^2+8n sum s_a^3-6 sum s_a^4`, with `sum s_a^2=n^2/k+O(k)`. Therefore

`E_n <= sqrt(3/2)n^(7/2)+O(n^3)`.  (4)

This is a smaller leading constant than `4Nn ceil(sqrt(n))=2n^(7/2)+O(n^3)`, not a smaller exponent. Exact finite examples are in [transfer_bounds.csv](transfer_bounds.csv). At n=1000 the new error is 36,689,684,697 versus the old 63,936,000,000. These are certified error budgets, not measured gaps or evidence of their sharpness.

### What the sharpness examples do and do not show

For `p,q` proportional to n, the inclusive complete-bipartite prefix already has lifetime minus Betti discrepancy `R=Theta(n^3)` from (1). Extend with one growing clique on each side. Before either internal clique starts the discrepancy is positive; while only one has started the other side contributes its isolated-vertex correction; once both have started, the number of live cross edges equals `(c_A-1)(c_B-1)`. Thus no suffix contribution cancels the prefix deficit, and the total same-order discrepancy is `Omega(n^3)`. In fact it is `O(n^3)` by (2), since all these discrepancies have the same sign. A uniform same-order absolute error cannot have exponent below three.

This **does not** imply `|M_n-Q_n|=Omega(n^3)`: the two maxima can use different orders. There is no proved optimal exponent for that optimized comparison in this work. The n^(7/2) sampling bound and the cubic construction leave a real gap, and even the lower endpoint for the optimized problem requires a separate argument.

## 5. Consequences for C_* = B_*

All characteristic maxima lie in the same interval `[Q_n-A_n,Q_n+E_n]`. Hence any two fields (even varying with n) satisfy

`|M_n(F)-M_n(K)|<=A_n+E_n=O(n^(7/2))`.

Characteristic-zero comparison is one-sided: `0<=M_n(F_p)-M_n(Q)<=A_n+E_n`. After division by n^4 the difference is uniformly `O(n^(-1/2))`. Along with the prior existence proof for the limit of `Q_n/n^4`, this gives the same global constant for every field. No possible finite field effect changes that leading constant.

Likewise the explicit prefix cubic correction and the earlier restricted `B_n=B_*n^4+O(n^3)` expansion do not impose a new necessary leading-order condition on `C_*=B_*`. Exact finite equality `M_n=B_n` is stronger than asymptotic equality; failure at finitely many sizes, or a subquartic gap at infinitely many sizes, is compatible with the conjecture. A positive limiting normalized gap would refute it. This work proves neither equality nor such a gap.

## Reproduction and limits

Run from the repository root with Python 3.10+ and assertions enabled:

```sh
python workstreams/junrui/verify.py > workstreams/junrui/verification.txt
```

Only the standard library is needed; the run is deterministic and offline. It regenerates all CSV/JSON certificates and logs. Checks include every labeled graph through six vertices over three exact coefficient systems; full subset path optimization for M, Q and the through-bipartite constraint; all restricted splits through 120; a separate rational suffix formula through 32; integer torsion reductions; all representative samples for 120 seeded normal orders; exact residual identities over Q and F2; and collision counts for 220 partitions. These tests supplement the analytical proofs; they do not replay the published torsion census, archived n=7..9 optimization, or remote n=12 certificate. No Lean files are claimed to be kernel-checked.
