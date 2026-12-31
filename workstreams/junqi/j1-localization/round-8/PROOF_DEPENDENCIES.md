# Audit, scope and failed extensions

Use [the previous audit](../round-7/PROOF_DEPENDENCIES.md),
[the R6 reduction chain](../round-6/PROOF_DEPENDENCIES.md)
and the [benchmark](../../e6-final/BENCHMARK.md). Pair masses
are unordered unless a product cut is specified. $q$ is one
asymptotic designated score, $V_W$ its fixed-prefix supremum,
$C$ the unrestricted supremum, and $B_*$ the optimized complete
split. The lower $B_- = .04372729422144104836$ is used for
strict score margins and when a global multiplier has the
appropriate sign. No equality of $C$ and $B_*$ is assumed.

## Analytical links reviewed

| Dependency | Where used and what was checked |
|---|---|
| [R6 death ranks](../round-6/DEATH_RANK_DUAL.md), [R7 attainment](../round-7/RANK7.md) | The two price maps in H39 respect all eligible lists. At a tie split the pushed ranks but pay the inclusive quantile. The example proving unavoidable doubles uses the positive-price atom exclusion and essential-infimum equality only at joint attainment. The switched example directly checks positive witness fibers at trial ranks. |
| [R7 forward balance](../round-7/RIGHT7.md) | Interprets the conditional double fraction. Its pointwise right-limit tests apply to singular deaths. They alone imply none of the new block savings. |
| [Complete profile](../../BIPARTITE_OPTIMUM.md), [priority identity](../contacts/CONTACT.md), [directional strips](../refinement/asymmetric_caps.md) | H40 separates inversion rectangles by earlier coordinate. Its exact formula also constructs a lower order and uses the matching dual for binary inputs. The counterexample uses rank compression and common price repair, and the all-order rescue separately uses the whole priority gap of a different completion. No effective local-radius conclusion is needed. |
| [R7 terminal argument](../round-7/ODD7.md), [R5 slope](../round-5/ZERO_DEFECT.md) | H41 uses global attainment, a single coloring, the cross-death submeasure and explicit splitting of event capacity. The separate all-order theorem uses [four-label roles](../round-5/MULTIROOT_ATTACHMENT.md), [curvature](../../effective-local-radius/SPLIT_CURVATURE.md) and the actual contact deficits on both endpoints. |
| [R3 strip bounds](../round-3/CONSISTENT_CLOCKS.md), [R4 signed clock](../round-4/SEVEN_REGION_CLOCKS.md), [R5 cap audit](../round-5/EXTREME_LOW_ROW.md), [R7 interpolation](../round-7/FOCUS7_CLOCK.md) | H42 uses a proper cut after any demotion and an exact signed potential, including negative slopes and transverse faces. Its shared charge uses only the explicitly unspent fill coefficient. The cut balls trim by two rectangle tests. [R7 stopping](../round-7/STOP7.md) supplies a separate cohort proof. |
| [R7 selective deletion](../round-7/FOCUS7.md), [R5 multiplier](../round-5/UNIFORM_DELETION.md) | H43 uses a retained split proved directly, distinguishes mean from pointwise degree, and uses one deficit on nested tails. The global gap uses the positive exterior multiplier with the same marked order, and presumes no upper on $C$. |
| [Marked compactification](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md) | Common pullbacks, conditional pair marks, exchangeability, graphon identification, and the induced order or sampling transfer are analytical inputs. The higher-role arguments use the triangle-free [two-credit cap](../round-4/FOUR_LABEL.md). Closed limits use limiting tail sets or vanishing slack, without continuity of atoms. |

The [row-tail](ROWTAIL8.md) audit corrected the direction of the
cross-product estimate before release. A lower product bound
controls the **lower** on retained mean omission. For its upper
use $ab\le1/4$ and hence $1-h/(ab)\le1-4h$. The upper endpoint
$.040$ and the verified cells are unchanged. The broad demotion
ceiling was also checked against $.043585$ before using it in the
neighborhood calculation.

## Regression and verification boundaries

The default driver runs the complete [Round VII replay](../round-7/replay.py)
including the nested R6 and R5 checks. Preserve its [counterexample
register](../round-7/PROOF_DEPENDENCIES.md), in particular the
signed gain obstruction, the near-optimal trial ranks, the forward
weight direction, the adjacent-swap trap, the incompatible slice
and duplicate allocation controls, and the two pentagon histories.
The newly excluded Correlated cases still witness feasibility of
the older tests.

Additional controls are the two losing individual switches, the
sparse optimizer with compulsory doubles, the connected example
where the enhanced comparison fails at every minimizing rank, the
odd-edge comparison with its debit switched off, repeated billing
at a column, and four tail examples beyond the five new small-tail
conditions. An upper above the benchmark with a debit switched off
only shows that this estimate is insufficient.

Independent checks within this work include reading the overlapping
charge allocations and rank restrictions separately from the
arithmetic, and running a second arbitrary-integer implementation
on every large H42 grid. That implementation shares the R4 elementary
functions, but recomputes the signed cell bounds and paths. The
ordinary replay verifies the C++ results against stored transcripts
and runs the second propagator on small grids. Use the explicit
full cross-check in [the instructions](README.md) to regenerate
the large Python comparison. Finite controls are regression tests.
The analytical arguments require review. There is no Lean or
external acceptance claim.

A designated upper for a fixed graph need not bound arbitrary
Betti continuations. Keep the [transfer hypotheses and double-star
counterexample](../../BETTI_BRIDGE.md). No new conclusion on exact
finite graphs, any particular coefficient field or J1 closure follows.
