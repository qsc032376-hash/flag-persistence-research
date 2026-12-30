# Round III · Findings for review

**J1, Focus 1–3 and global row 66 remain open.** All three Focus
rows have additional exclusions. All 710 input boxes have exact
output records. The E6 chart count stays at 52 open global rows and
three open Focus rows in this submission. The two inventories
measure different things.

Throughout $W$ is a triangle-free designated prefix, $h=\int f/2$,
$\sigma=h-\int f^2$, $V=h-4h^2-\sigma$ and $s=D_*$ is actual edit
to a biclique with prescribed smaller mass $a=\alpha_*$. The
benchmark enclosure is
$.04372729422144104836<B_*<.04372729422144104837$.
A score bound is for all chronological suffixes on its stated
domain unless explicitly labelled as a test only at global attainment.

## Structural results independent of completion

* [Exact edit threshold](GLOBAL_RECERTIFICATION.md). Put
  $r=(1-a)/(2a)$ and $h_c=r(1-r)$. Then
  $.2257124098789<h_c<.225712409879$. At every $h\ge h_c$,
  $s\le (1-4a)h+a(1-a)$, with equality attainable. At every
  $0<h<h_c$ a complete unbalanced biclique violates this inequality.
  At zero it holds with equality. The result sharpens the earlier
  sufficient threshold $.24$. The proof uses two alternate target
  cuts, the independent neighborhood of a maximum-degree pivot,
  and 1712 closed deletion intervals.
* [Nested variance](MULTI_PROJECTION.md). A single dual weight on
  all initial segments of one deletion order yields the extra
  $\beta^2t^3/3$ in the stated sign range. The
  [Gram proof](GRAM_RESIDUAL.md) handles singularities and cut overlap.
* [Reverse peeling](REVERSE_PEELING_STABILITY.md) and
  [core bridge](CORE_HOLE_BRIDGE.md). In particular $h\ge.24007$
  in the limit gives a bipartite extension of mass at least $.953$
  and relative minimum degree at least $.278$, anchored to any
  fixed $10/29$ terminal graph. This is a dense-range result.
  It does not replace the general staged and $.6175$ admission
  guarantees. One-edge triples on the core and with one external
  label now draw on one explicit budget.
* [Approximation](FINITE_TYPE_REDUCTION.md). Sampled $n$-type
  binary blow-ups give a one-sided optimized score error at most
  $2/\sqrt n+3/(2n)$ with explicit cut, edit and moment errors.
  No exact finite-type reduction is assumed.

[Recertification](remaining_boxes_v2.csv) removes **211** complete
parents by structural impossibility. First reasons give 25 by
Gram, 72 by the dense envelope, 12 by density and peeling,
102 by a prefix cutoff. A further **170** shrink and **329** are
unchanged. Of the 499 remaining outer boxes, 146 have stronger
conditional retention floors in [the projection table](projection_boxes.csv).
Do not add these to the 211. No realizability assertion is made
on surviving points.

## Joint attachment and chronology

* [Attachment pricing](JOINT_ATTACHMENT.md) uses one capacity per
  retained comparison lost, with a finite labelled root recursion,
  exact for one root. The [injection counterexample](FIRST_DEATH_CHARGING.md)
  has positive gain and zero losses. Two witnesses can claim
  the very same loss. The [single-type result](SINGLE_ATTACHMENT.md)
  includes an exact isolate optimum for the attachment term alone.
  [Two types](TWO_TYPE_ATTACHMENT.md) have a strict discount on
  shared neighborhoods under the stated independence conditions.
* [Tail integration](TAIL_CONTACT.md) uses actual contact degrees,
  the removed strip intersection and the retained hole discount.
  With $a_{\rm cut}\in[.424,.5]$, $D\le.02$,
  deleting the rows and columns missing more than $.098$ of their
  respective opposite sides, mass at most $10D^2$ and original
  contacts to the retained graph at most $.20D^2$ suffice for
  $q\le F(a_{\rm cut})-.03D^2-.46D^3$.
  The [truncated moment test](GENERAL_HOLE_RIGIDITY.md) allows
  complete omissions. A balanced graph on a mixed test cut
  still refutes a bare centered-moment criterion.
* [Consistent clocks](CONSISTENT_CLOCKS.md) use nested layers of
  the actual remaining holes. The [potential](MOMENT_POTENTIAL.md)
  eliminates the tail stocks without asserting that successive
  local worst cases are compatible. [Row 66](ROW66_EXCLUSION.md)
  has a new strict $B_*-.000020$ subregion at relative caps
  $.22$ with a high-tail condition. Suppressing that condition
  on the same grid loses the certificate.

## Focus results

All three rows satisfy the common density and triple hypotheses
of the two new lower-tail score tests in [H17](FOCUS2_CLOSURE.md).
The [weighted absolute-deviation strip](JOINT_ATTACHMENT.md)
with $A_f\le.000112$ gives upper $.043714$, covering the old
$\Delta\le.000048$ gate on rows 2 and 3 even with rare high spikes.

| Row | Additional conclusion | Limit of conclusion |
|---|---|---|
| [1](FOCUS1_RESIDUAL.md) | Upper $.043705$ when $p\in[.5445,.5461]$, $D\in[.0074,.0082]$, $R_N\le2\cdot10^{-7}$ | A nonempty region outside G1 and the previous target test |
| [2](FOCUS2_CLOSURE.md) | Entire $.20,.20$ and $.36,.04$ (either orientation) pivot-cap subcases, two degree tails, and a small-contact gate | The complement of the eight recorded tests contains an explicit two-sided concentration example |
| [3](FOCUS3_RESIDUAL.md) | $R>1.95\cdot10^{-5}$, improving $10^{-5}$ | Structural necessity only, with no automatic chronological loss |

The smallest margin to the rational benchmark lower endpoint
among [the eight Focus 2 bounds](focus2_remaining.csv) is
$.00000129422144104836$. The inherited ceiling on the remainder
is $.044946420793777187$. The example at $h=.2401,p=.53,D=.009$
and $\sigma=423356591/55626000000$ passes these screens. No score
at or above the benchmark is exhibited.

## Remaining theorem

[The frontier](FRONTIER.md) adds a mixed fourth-order necessary
test at global attainment. It remains to prove that every global
maximizing binary order has zero one-edge-triple density. Under the
stated compactness and support reductions that would give strict
separation for every fixed positive edit annulus. No statement
here transfers a fixed-prefix score upper to arbitrary Betti
extensions. No Lean verification is claimed.
