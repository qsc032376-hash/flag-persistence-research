# M30 · Closure eligibility audit

Frozen parent [PR 24](https://github.com/qsc032376-hash/flag-persistence-research/pull/24)
at 2c7e1a3b519cd56a912a4847ad6133ccf80c5c6e, Round IV tree
460f467cadd5699c6e094d0ebbd5dc07fce316e2.
VERIFIED denotes an analytical inference checked here with its stated
mathematical inputs. CONDITIONAL identifies an external theorem or
a requirement still to be established in an application. No label
denotes Lean certification or central acceptance.

## The main chain

| ID | Claim or import | Status | Dependencies |
|---|---|---|---|
| A | Dissociated exchangeable representation, graphon identification by sample laws and cut couplings | CONDITIONAL | Standard theorems quoted in [marked reduction §1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md) |
| B | Compactness of the marked laws and attainment | VERIFIED | A, closed finite-dimensional constraints |
| C | Objective and realization of the optimum at fixed prefix limit | VERIFIED | A, B, disjoint-label comparisons |
| D | Support saturation, binary maximizing prefix, existence of a deterministic attaining presentation | VERIFIED | A–C, lower support endpoints |
| E | Uniform time labels and essential-infimum death formula for a binary order | VERIFIED | B–D |
| F | Edit continuity at prescribed size and compactness of every closed annulus | VERIFIED | A–C |
| G | Zero defect at positive density characterizes spanning complete bicliques | VERIFIED | Triangle-freeness and Fubini |
| H | Restricted asymptotic optimum and unique smaller-side split | VERIFIED | [restricted proof](../../BIPARTITE_OPTIMUM.md), [rational curvature](../../effective-local-radius/SPLIT_CURVATURE.md) |
| I | Every maximizing binary prefix has zero defect | OPEN | Would follow from a maximizing presentation satisfying (15) in [H28](ZERO_DEFECT.md) |
| J | Unrestricted equality and all prescribed-edit annular gaps | CONDITIONAL | B–I, missing I |
| K | All-fields Betti comparison for limiting **full free graphs** | VERIFIED | C, [transfer §4](../../TRANSFER.md), [reverse transfer](../../REVERSE_TRANSFER.md) |
| L | A general upper on actual Betti continuation from an arbitrary smaller designation on the same order | INVALID | [Double star and free graph](../../BETTI_BRIDGE.md) |

### B–E. Why the two optimizations coincide

Use ordered-pair birth rank in $[0,1]$, binary originality $P$, death
tag $D$ and common threshold $\tau=2h$. For a finite complete order
these ranks use $\binom n2$ as denominator. Passing to all finite
sample laws uses compact mark spaces and a diagonal subsequence.
Consistency, permutation invariance and independence on disjoint
samples pass to the limit, the latter because vertex collisions between
two fixed samples have probability $O(1/n)$. The closed inequalities
are $b\le D$, $D=b$ off the prefix, $P=1\Rightarrow b\le\tau$,
$P=0\Rightarrow b\ge\tau$ and on triples at most two originals and
each $D_{ij}\le\max(b_{ij},b_{ik},b_{jk})$. Uniform marginal births
remove the ambiguity at the threshold. Thus the marked space, with
any fixed original induced-pattern law if specified, is compact in
sample laws. Arbitrary graphons alone would lose information about
zero-mass witnesses.

The continuous objective $\mathbb E[P(D-b)]/4$ also equals one
quarter of the probability of $P_{12}=1,\ b_{12}<b_{34}<D_{12}$.
The two roles are disjoint and the second birth is uniform and
independent. Sort a finite sample by birth with arbitrary tie-breaking
inside tied groups. Strict disjoint successes survive by the triple
constraint. The number of disjoint ordered pairs of undirected edges
is $(n)_4/4$. Shared labels contribute $O(n^3)$ and the normalized
variance of each pattern count is $O(1/n)$. This gives the finite
lower realization and, by compactness in the other direction, the
limit envelope. Reweighting vertices by a bounded density preserves
null triple violations and strict comparisons after sorting. In
particular the reweighted density used in [row 5](ROW5_ALL.md)
is the density of the *new* original graph. Equalities at shared
endpoint births cannot be dropped from general conditional laws.

For $S=1_{\{W>0\}}$ the triangle integral shows $S$ triangle-free.
Let $m=\int S$. Conditional independence puts the closed witness
constraints on the whole product of conditional supports for almost
every type triple. Therefore if a complement event has birth less
than an original death, no positive-measure witness to that original
is already available on advancing complement pairs to their conditional
infima, including all of $S$. Sort those infima with an atomless
secondary key. An original below its own birth cannot create an issue
since all these event times are suffix times. This bounds original
credits at complement events by the survivor integral on $S$. For
events inside $S$ the old credit in fourfold units is at most
$\tau^2/2+\tau(m-\tau)$, replaced by $m^2/2$. Essential-infimum
deaths over third labels realize the credited integral on the new
order by the triple test, and independent disjoint event ranks
give zero boundary mass. Thus $V_W\le V_S-(m-\tau)^2/8$.
At the unrestricted maximum the support change vanishes, and this
construction gives a deterministic attaining order for the binary
prefix. It does not prove that every maximizing marking is deterministic.
In H28 the suffix clock is **unordered mass**, so divide rank after
the threshold by two after subtracting that threshold. The deterministic
death is the essential infimum of the maximum of the two witness
births, with original witness times replaced by zero on that clock.

### F–J. Scope of the missing step

At fixed mass $\alpha_*$ the discrepancy is
$h+\alpha_*(1-\alpha_*)-2\int_{A\times A^c}W$. On a coupling
its variation is at most $5/2$ times the rectangle cut norm, also
for fractional memberships by layer cake. An auxiliary randomizer
realizes those memberships and disintegration pulls them back in
either direction. Taking infima gives continuity of $D_*$. If it
vanishes, such coupled bicliques converge to $W$ in $L^1$, giving
the target cut-equivalence class. Closed annuli transfer to compact
marked sets.

In a sampled triangle-free triple the probability of exactly one
original is $6h-6\int f^2=6\sigma$ by counting incidences and
two-edge pairs. At zero defect and positive density in a binary
presentation almost every original has disjoint endpoint neighborhoods
covering the space. Pick such a typical edge. Both neighborhoods are
independent. The cover gives positive degree almost everywhere, since
typical endpoints have null incidence to the zero-degree set.
Almost every original now has endpoints on opposite sides, and the
same cover property forces each to see the entire opposite side.
By Fubini the bipartition is complete. Conversely any spanning
complete biclique has zero defect. The empty graph has score zero.

For such a biclique, activated endpoint fractions bound both internal
insertion counts by clique capacities. Clique growth attains these
bounds. The two nonincreasing priorities after pooling the first
three quarters give the optimal merge by integrating the larger
priority on each rank pair, with a realizable whole plateau first
on either tied side. The resulting profile is $F$. Its rational
series has positive correction coefficients, $F''''>0$ and the
unique maximizer certified by the parent split proof. The finite
clique implementations lose $O(n^3)$ in unscaled sums uniformly.
Thus I would imply $C=B_*$ and equality only at the optimal split.
A nonempty closed annulus would attain a strictly smaller maximum.
The converse from **all** annular gaps follows by applying one to
any maximizing prefix of positive edit. Equality of numerical
suprema alone would not establish the classification.

### K–L. No orderwise substitution

For actual flag Betti scores use stable sorting of all edges free
at insertion. Moving a free edge across a triangle-producing insertion
retains both types and cannot decrease the sum of first Betti numbers.
The partition-rank upper on a normal order compares with an expected
optimized blow-up reward with normalized error $O(n^{-1/2})$,
uniformly over fields. For a fixed limiting free graph the representative
blow-ups have that same cut limit in probability by the part-collision
bound applied to both first and second moments of sample patterns.
Conversely helpers on each clone class and on each absent pair of
classes enforce triangle creation at suffix births, without witnessing
an original across two adjacent classes. With template size $k\to\infty$,
$k^3\le n$, helper mass $O(k^2/n)$ and the birth-block correction
$O(k^{-2})$ vanish. The incidence-rank lower costs at most
$(n-1)\binom n2$. This yields equality of the *optimized limiting*
envelopes for the free-graph constraint. Event restrictions such
as (15) do not follow for Betti orders from their free graphs.
No homology transfer is used in the new designated proofs.

## Local proof and computation dependencies

* **H24, M23, M24, H26.** [Signed cell proof](../round-4/SEVEN_REGION_CLOCKS.md),
  [selected strips](../round-4/BILATERAL_CONCENTRATION.md),
  [active strip prices](../round-3/CONSISTENT_CLOCKS.md),
  [four-label cap](../round-4/FOUR_LABEL.md), [one-root bound](../round-3/JOINT_ATTACHMENT.md).
  The extreme-row proof supplies the extra incidence and chronology
  bounds. The clock integrals, including the corner argument, are
  analytical. Grid receipts price closed cells.
* **H25–H28.** [Asymmetric cap proof](../refinement/asymmetric_caps.md),
  H, and C for induced histories. H28's minimum-degree reduction also
  uses [CORE](../contacts/CORE.md) with the strict $4/11$ threshold
  and [RANK](../contacts/RANK.md). The terminal argument imports
  Jin's triangle-free homomorphism theorem as quoted there
  (CONDITIONAL on that literature result). The separate .953
  extraction mentioned as context in H26 has its own stronger
  hypotheses and is not used to infer the caps. The exact matrix
  diagonal needs the horizon and window conclusions of H28.
* **M26–M29.** [Rank prices](../../e6-chain/levels/README.md),
  [late supports](../round-4/DEGREE_HISTORY.md),
  [Focus combination](../round-4/FOCUSED_HISTORY.md), H17, C and H.
  [Independent pricing](INDEPENDENT_PRICING.md) gives an alternative
  static derivation. The independent leaf reader checks the 1,161
  closed boxes using the 30 certified density ceilings. Replaying
  the full driver separately recomputes the density ceilings.
* **Reproduction.** [Replay instructions](README.md) include
  Round IV, Round III and the six parent transcripts. The
  [upstream receipt](certificates/parents.log) records their hashes and
  the additional scalar checks. These programs test arithmetic,
  ledger coverage and finite regressions only.
