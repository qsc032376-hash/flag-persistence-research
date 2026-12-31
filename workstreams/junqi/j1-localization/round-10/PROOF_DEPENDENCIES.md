# Review register

Parent [Round IX](../round-9/PROOF_DEPENDENCIES.md) at
ab508ead2aafc7def30e91340a4e15fc90191729.
[Ten rounds](TEN_ROUNDS.md) records reuse and changes of scope.

## Model assumptions

* The [R6 audit](../round-6/PROOF_DEPENDENCIES.md) A–F
  imports representation of dissociated exchangeable arrays
  and sampling and identification of graphons. Retain original
  status, birth and protected death marks on the same array.
  At binary attainment use its deterministic pullback and
  [the rank formula](../round-6/DEATH_RANK_DUAL.md). Weak-star
  compactness and separation in H51 are standard analytical
  inputs. No smooth aggregate death density is assumed.
* For a weighted prefix, H49 uses a marked cut and decomposition
  of comparisons, H50 uses degree concentration and
  [block lifting](../round-9/LIFT9.md), and H51 and H53
  score boxes use direct marked demotion. H52 and the
  matching and fixed-rank comparisons apply to binary
  presentations. A condition on a cut means some such cut
  exists on a common atomless pullback.
* For finite graphs use the R9 lifting inequality on the
  actual step kernel. Add $h_n/(2n^2)$ to a limit upper on
  that kernel for the post-insertion normalization, where
  $h_n=|E(H)|/n^2$. No finite stationarity claim follows.
  [Betti transfer](../../TRANSFER.md) and
  [reverse transfer](../../REVERSE_TRANSFER.md) have separate
  hypotheses. The [double star](../../BETTI_BRIDGE.md) still
  rules out the arbitrary smaller-prefix inference.

## Continuous implications requiring review

| Target | Inputs | Sensitive step |
|---|---|---|
| [H49](BILATERAL10.md) | R5 positive reweighting, R9 absolute fill potential and weighted Mantel | Normalize the retained kernel once. Charge the union in the prefix term, including the intersection only once. The positive $C$ coefficient permits replacing it by $B_-$. |
| [H50](COMPLETION10.md) | R6 §§1,3, activation identity, R9 order-only inversion estimates | Compress all prices by the same core rank map. In [the clock](CLOCK10.md) (8) uses ordered positions, not independently minimized delays. [The spoke payment](SPOKES10.md) uses convex weights at each level. The common fill budget covers .55 and .20 shares. |
| [H51](MATCH10.md) | R6 measurable covers, R9 joint price and geometric live inequality | Resample the equal-rank coupling inside bins against its actual marginal densities. Use a second allocation only against the remaining marginal capacities. The [protected histories](MATCH10_BOXES.md) give a dual lower bound without assuming the rank optimizes. |
| [H52](EXCHANGE10.md) | H51 dual, R6 price realization and R9 root perturbation | Leave the original triple law in place. Guard assigned monochromatic deadlines. Lift a lowering at the right inverse, a raise at the left inverse. [The tilt](EXCHANGE10_TERMINAL.md) pays the new normalization once even across several windows. |
| [H53](FOCUS10_CLOCK.md) | R4 layers, R7 interpolation, R9 strips, H51 protected history or direct demotion | Add a height change in both orientations for C. Keep the fill clock unchanged when discounting its rate. [The chart audit](FOCUS10.md) uses the actual pivot, which can differ from the proper split. Cut balls use R4 four-label comparison. |

## Computational scope and controls

* [H49](bilateral10.py), [H51](match10.py) and [H53](focus10.py)
  use the fixed R7–R9 forward integer implementation with the
  stated changes. [Reverse propagation](reverse10.py) uses
  the separately implemented R9 outgoing recurrence on the
  seven H49 and four H51 cells. In reverse10 the input columns
  are $n,F_0,k,l,a,A,d,D$, then mode and exact terminal
  potential. Mode 3 charges the full padded fill, mode 4
  reserves five percent on either orientation. The denominator
  before cancellation is $48n^4 10^{19} F_0^2$. H53 has both
  implementations inside its reader, with a second construction
  of the active layers and 24 Python integer regressions.
  All 23 full grids use the same mathematical comparison and
  split series bounds. These cross-checks target implementation
  errors. The validity of the comparison requires the proofs.
* [H50](completion10.py) checks scalar implications and adverse
  endpoints. [H52](exchange10.py) checks a joint switch over a
  quadratic number field, two matchings of finite slot instances
  by different algorithms and failures after dropping guards.
  [H53 realizations](focus10_examples.py) check rational degree
  and band formulas, without instantiating enormous blow-ups.
  The analytic proofs establish the consequences on continua.
* [Replay](replay.py) invokes the default R9 chain including
  its curvature check and earlier counterexample regressions.
  See the [ten-round guide](TEN_ROUNDS.md) for exclusions that
  cannot be transferred. Optional earlier exhaustive reruns
  remain separate from the default transcript.

**OPEN.** The [missing implication](J1_FRONTIER_ROUND10.md)
has no proof here. No script verifies that the new structural
domains cover all possible maximizing histories. No Lean
verification is claimed.
