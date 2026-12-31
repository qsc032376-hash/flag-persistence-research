# What remains after Round VII

The target is uniform exclusion on every positive prescribed-edit
annulus for the asymptotic designated envelope. With the
[attainment and classification inputs](PROOF_DEPENDENCIES.md)
it suffices to show that every global binary maximizer has zero
one-edge defect $\sigma=h-\int f^2$. Zero defect then gives a
complete split at the unique optimal aspect. That implication
from global maximality to zero defect is still missing.

## 1. A concrete pair of sufficient problems

Fix one maximizing binary presentation of positive prescribed
edit. Choose a minimum-advance joint optimizer of [H38](RANK7.md).
Apply all necessary conditions to that one presentation.
A sufficient route is the following dichotomy.

* For any proper split of such a prefix with $D>0$, find a
  minimizing rank and consistent vertex ties at which the internal
  slot matching has deficiency strictly below
  $D^2/2+H_r+L_r+B_*-F(a)$. The exact meanings and deduction are
  [Round VI §3](../round-6/DEATH_RANK_DUAL.md).
  This is settled on the small-support domain of [H35](HOLES7.md).
  Elsewhere even a violation at a trial rank within a small
  absolute tolerance does not settle the maximizing-rank question.
  Full splits are already classified.
* If no proper split exists, construct joint feasible charges of
  [H34 §3](CAPACITY7.md) on disjoint windows, with residual and
  original costs in (6) strictly below $J(s)$ in total. It suffices
  that such charges exist for **one** optimum and tie ranking.
  This gives a contradiction by the ranked bound. This stronger
  sufficient lemma may fail without further structure. In particular
  its numerical target fails on a neighborhood of incomplete proper
  inputs, which is why the first problem uses a different comparator.

Other routes, including direct improvement by block promotion,
can bypass both sufficient problems. None requires a uniform
gap in a pointwise inequality at distance tending to zero.

## 2. Priorities for the next iteration

1. **Overlap versus exchange.** On the common terminal cut,
   [forward balance](RIGHT7.md) charges simultaneous-only deaths
   and forward oscillation to double availability. Determine whether
   the latter deaths can be separated into windows on which a
   proper subset attains the tilted minimum in [the matching
   test](TERMINAL7.md) and moving it decreases the area for incident
   event caps. Such a negative change contradicts secondary
   optimality. A double availability is a property of infima.
   It need not furnish two actual witnessing triangles at the
   exact time.
2. **Retain the early graph.** At high density each monochromatic
   original of the terminal cut must die before the indicated
   cut. Relate its advance obligations to the cost of the single
   residual price completion in [H36 §5](ODD7.md). The preliminary
   prices remain free variables. Independently minimizing the early
   and late costs misses precisely their compatibility. Below
   $h=.234$ use the odd-cycle and random-cut inequalities without
   assuming a bipartite tail.
3. **Test two correlated tails.** Use the final family of
   [binary witnesses](FOCUS7_WITNESSES.md). Removing all low rows
   costs .0344 exterior mass at retained aspect around .482.
   Keeping any of them violates the .40 cap at the smaller
   deletions of [directional stopping](STOP7.md). One option is
   to use two root degree bands and a common measured column
   contact clock for the .0344 deletion. A second is to quantify
   the early payment for simultaneous contacts on the overlapping
   missing rectangles. Check the actual prescribed cut and both
   pivot signs when transferring any result to the whole signature.

These are research proposals. Realization of only the named
structural tests says nothing about feasibility of all the
necessary order and variational conditions together.
