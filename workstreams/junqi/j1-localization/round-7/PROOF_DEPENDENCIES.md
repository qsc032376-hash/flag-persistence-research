# Dependencies, proof checks and counterexample register

This round builds on the [Round VI audit](../round-6/PROOF_DEPENDENCIES.md).
All scopes below refer to asymptotic designated persistence.
The [fixed full-free-graph transfer](../../BETTI_BRIDGE.md)
has separate hypotheses. Applying a designated upper to an
arbitrary Betti continuation is invalid, as witnessed by the
double star in that reference. No new coefficient-field or
finite exact optimum is claimed.

## Continuous dependencies

| Result | Inputs and scope of the check |
|---|---|
| [Rank exchanges](RANK7.md) | [Marked compactification](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md), [death regularity](../round-5/ZERO_DEFECT.md) and [the rank theorem](../round-6/DEATH_RANK_DUAL.md). Compact selection uses a vertex upper bound for the last rank. Strict support of the price law identifies the true deterministic ranks. The order exchanges use positive-density pushforward supports, including singular joint incidences. |
| [Forward test](RIGHT7.md) | H38 (4) and (9) in every rank interval. Right differentiation is against rank Lebesgue measure. A countable choice of fixed scales comes before the limit. [R6](../round-6/SINGULAR_CLOCK.md) supplies the previous comparison only. |
| [Moving a block](TERMINAL7.md) | H38 with a fixed bipartition of the window originals. The cover theorem of R6 §4 uses the incidence measure with absolutely continuous marginals. This is separate from completion of prices. |
| [Shared costs](CAPACITY7.md) | R6 rank and [ranked stability](../round-6/SHARP_RANKED.md), including its external strict minimum-degree theorem of Jin for the general ranked implication. Formula (3) itself requires neither that input nor optimality. Equation (6) uses the matching on the chosen assignment and subtracts the original loss once. |
| [Promotions and Hessian](BLOCK7.md) | R6 matching theorem, [Hessian](../round-6/VARIATION.md), [pair representation](../round-5/PAIR_BOUND.md) and H38. The promoted prefix is tested for triangle-freeness before any survival credit. The Hessian argument uses almost-everywhere continuity in a feature space. It does not assume the kernel is a step function. |
| [Exact profiles](HOLES7.md) | [Complete split](../../BIPARTITE_OPTIMUM.md), [contact accounting](../contacts/CONTACT.md), [directional prices](../refinement/asymmetric_caps.md) through the pre-cubic step, R6 rank theorem. The early reserve uses only inversion pairs inside the two pooled portions. The new directional domain is checked separately. |
| [Late cut](ODD7.md) and [cycles](ODD7_CYCLES.md) | Global-root equality from [R6](../round-6/ZERO_DEFECT.md), R5 anchored slope, measured ordered lives and [benchmark](../../e6-final/BENCHMARK.md). The cuts apply to the same old chronology. The conditional table uses the earlier full-measure test and is strengthened independently by RIGHT7. |
| [Focus tail tests](FOCUS7.md) | [Input gates](../round-5/FOCUS2_CLOSURE.md), [R6 remainder](../round-6/FOCUS2.md), [deletion multiplier](../round-5/UNIFORM_DELETION.md), two orthogonal variance directions, [continuous signed comparison](FOCUS7_CLOCK.md). The multiplier comparison is only with the unrestricted supremum. |
| [Attachments](STOP7.md) and H37 §2 | [R6 one-root payment](../round-6/MULTIROOT.md), [selected active strips](../round-4/BILATERAL_CONCENTRATION.md), [four-label count](../round-4/FOUR_LABEL.md). Retained lives may drop due to multiple roots. Their shared loss is discarded once in the upper. The one-root averaging measure is normalized. |
| Uniform annular conclusion | **OPEN**. Global zero defect is unproved. The compactness implication and zero-defect classification are inherited from the parent audit, including the standard exchangeability and graphon identification inputs. |

The inputs about exchangeable laws, graphon identification, ordinary
Lebesgue differentiation, spectral representation of compact
self-adjoint operators and weak-star compactness are mathematical
dependencies. The programs do not certify these or the continuous
order transformations. No Lean kernel or external editorial
acceptance is invoked.

## Exact checks and their limits

The [driver](replay.py) compares every new program transcript with
its log. It also runs [R6](../round-6/replay.py), including its nested
[R5](../round-5/replay.py), [the curvature verifier](../../effective-local-radius/verify_curvature.py)
and [the upstream directional check](../refinement/asymmetric.py).
The ledger gives the programs for each task. The computations are
finite controls, rational bounds or integer proofs of inequalities
over cells whose continuous coverage is proved in the text.

* Keep the [disconnected bicliques, connected rectangular
  counterexample and saturated pentagon](../round-6/COUNTEREXAMPLES.md).
  A blanket comparison with ranked orders or arbitrary completion
  fails. The [new signed obstruction](CAPACITY7.md) persists even
  near the best split. In [H35 §5](HOLES7.md) the local parameter
  $s$ there is a row mass, independent of prescribed edit notation.
* Keep the [five-interval incompatible-slot example](../round-6/DEATH_RANK_DUAL.md)
  and the [finite collision controls](../round-6/time6.py).
  Independent slice prices or repeated use of a common witness
  cannot justify a global allocation.
* New negative controls include a reversed weight in
  [right7.py](right7.py), adjacent swaps in [terminal7.py](terminal7.py),
  duplicate costs in [capacity7.py](capacity7.py), two chronologies
  on one high-density prefix in [odd7.py](odd7.py), and an omitted
  coverage leaf in [focus7.py](focus7.py).
* In the [Focus audit](FOCUS7_WITNESSES.md) the .026 deletion check
  uses the full .026 allowance. Column regularity replaces an
  independence argument for the correlated examples. The four
  .037 cases pass the first H37 screens but are excluded by the
  directional theorem. They are not left in the final residual set.

The [numerical inventory](focus7_domains.csv) uses inclusive
endpoints on the sufficient tests, with strict tails defined using
$f<t$. The complement must keep all corresponding strict
inequalities. The four correlated cyclic examples verify only
structural feasibility for those specific tests.
