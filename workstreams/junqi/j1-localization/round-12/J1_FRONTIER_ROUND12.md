# J1 after Round XII

## The global step remains open

Under the representation assumptions in the
[dependency register](PROOF_DEPENDENCIES.md), take a triangle-free
binary designation of original mass $h$ at unrestricted attainment,
with uniform original ranks and feasible prices. For its degree
function $f$, prove $h-\int f^2=0$. This would imply the optimal
complete bipartite split and annular separation by the
[inherited argument](../round-10/J1_FRONTIER_ROUND10.md).
The present restrictions on a given window cannot force the
existence of such a window move on every positive-defect prefix.

## A smaller target at fixed ranks

Fix a positive balanced source in the crossed window of H55.
Suppose the minimal switch is neutral. Its original ranks
must be tight also for the altered prices by
[H38](../round-7/RANK7.md). Apply [H60](SIX12.md) at its
specified lag. The source forces a packing lower $q_0>0$.
An alternative when all the source is in qualifying clusters is
[H61 (24)](PRESSURE12_DIAGONALS.md), at **its own** lag.

One sufficient contradiction would be a choice of eligible support
$\mathcal S$, residual guarded price lower $R_0$ outside that
support and exact-trigger capacity upper $N_0$ satisfying
$$
 T-B_- - R_0\ \le\ 2q_0+\tfrac12(q_0-N_0)_+ .
$$
Here $T=h(1-h)/2$ and the quantities must be on that same window,
lag and guard. This is the threshold of [H60 (6)](BRIDGE12.md).
The term outside the packed support is the missing estimate.
To avoid losing too much by blanking out the entire eligible
support, one can instead use a packing and a residual density
as in (4). A search that finds no matching cannot bound $N_0$.

Two useful directions are to price the *excess* of common requests
on the opposite holes already high before the move, and to bound
how many originals have all their near-tight blockers dependent
on the same raised contacts. The latter would bound
[the recovery term](RECOVERY12.md) even when $m=n$.
Any proposed transport using only the two exact triggers should
also explain which additional optimality assumption rules out
[the midpoint obstruction](COLLISION12.md). This obstruction
alone says nothing about unrestricted attainment.

## Residual signatures

For each of L0L, L1L, H0L and H1L keep the corresponding
[Round XI residual](../round-11/J1_FRONTIER_ROUND11.md),
including pivot direction, internal mass and all previous
boundary conventions. Use [this index](focus12_domains.csv).

* For benchmark competition, require failure of U, U+ and W on
  every admissible test cut in either orientation. U is contained
  in U+ with a better upper. At the listed upper caps the tests
  still apply. Membership of a tail uses strict exceedance.
* For unrestricted attainment additionally require failure of V
  and of the overlap criterion with every permitted removal.
  Require H59–H61 and all earlier rank and root conditions on
  the **same** attaining presentation wherever applicable.
  These include tests of the union and of its partial moves,
  with a single diagonal allocation per test.
* [H63](FOCUS12.md) realizes the pre-XII indexed structural
  conditions in each signature. Its examples cannot meet the
  temporal requirements at the benchmark. The post-XII joint
  intersection has unknown realizability in all four cases.

A natural next family would assign positive medium-degree mass
to both sides beyond the removable allowance of H63. A useful
proof target is a two-sided replacement for its six retained
ceilings, preserving the joint incidence of those two groups.
The equal-moment obstruction of [H57](../round-11/LAYERS11_EXAMPLES.md)
rules out identifying this geometry from the first two moments alone.
