# J1 residual annuli · results and handoff

**Status OPEN.** This is Junqi's continuation of [J1.2 and J1.3](../README.md)
on PR 9. It gives strict exclusions for parts of the positive-distance
region. None requires a maximizing hypothesis. The remaining region is
nonempty even after the tests below. No conclusion about its attainable
score follows from that fact.

## Interface for integration and independent review

Consider a triangle-free designated original graph. Insert all its
edges first, then complete in any order. Let $q$ be the sum over
post-insertion states of the number of live originals (edges in no
triangle), divided by $n^4$. Write $h$ for edges divided by $n^2$,
$f$ for degrees divided by $n$, $\sigma=h-\int f^2$ for one-edge
triples divided by $n^3$, $V=h-4h^2-\sigma$ for degree variance and
$s=D_*$ for minimum unordered edit at the prescribed split
$a=\alpha_*$, $1-a$. The finite edit uses fractional cuts on equal
blocks. At a graphon limit use atomless extensions. We use
$B_*=F(a)>.0437272942214410$.

**PROVED analytically with the indicated rational certificates.**
Rows give independent upper bounds on $q$. Use their minimum.
Do not sum losses from different rows. At a fixed limit use limiting
parameters and omit all finite errors. The last column is the additive
finite error when a finite statement is proved.

| Sufficient input | Limiting upper | Finite error | Proof and certificate |
|---|---|---|---|
| Any $h$, $\sigma\le s^2/11$ | $B_*-.106s^2$ | $1/(8n^2)$ | [L1 rank discount](boundaries/README.md) |
| Any $h$, $\sigma\le s^2/8$ | $B_*-.052s^2$ | $1/(8n^2)$ | [L1](boundaries/README.md) |
| Any $h$, $\sigma\le4s^2/29$ | $B_*-.007s^2$ | $1/(8n^2)$ | [L1](boundaries/README.md) |
| $h\ge.1945$, $\sigma\le2s^2/13$ | $B_*-.007s^2$ | $1/(8n^2)$ | [L1](boundaries/README.md) |
| $h\ge.1945$, $\sigma\le s^2/5$ | $B_*-.005s^2$ | $1/(8n^2)$ | [Q2–Q3](heavy/README.md), [clocks](heavy/CLOCKS.md) |
| Complete $x,y$ biclique plus isolates, all sizes | $B_*-s^2/50$ | $xy/(2n^2)$ | [Q1](isolates/README.md) |
| Any partition as in [box (15)](isolates/STABILITY.md) | $B_*-.00022$ | $xy/(2n^2)$ | [Q1 perturbations](isolates/STABILITY.md) |
| $z=h-.1945\in[0,.03]$, $\sigma\le(.704-1.8z)(.00344-.079z)$ | $B_*-1/50000$ | $h/(2n^2)$ | [H1](moments/README.md) |
| $h\le.1945$ or $V\le5\cdot10^{-9}$ | $.043723$ | limit only | [Variance](variance/README.md), [static integral](high/AUDIT.md) |
| $\sigma\ge.040875$ | $7411741102959366727/169500000000000000000<B_*-2\cdot10^{-7}$ | limit only | [H2](high/README.md) |

For fixed $s\ge\rho>0$ the rows with $s^2$ give a uniform loss
at least their coefficient times $\rho^2$. One can instead use a
smaller certified distance in both the hypothesis and the loss,
including $(D_n-1/(2n))_+$ for a nearest-integer target or
$(D_n-1/n)_+$ for floor rounding. The boundary and finite arguments
are in [L1](boundaries/README.md). The general perturbation bounds
[(13)–(14)](isolates/STABILITY.md) may be applied with **any one**
partition, independently of whether it realizes the prescribed edit.

* **Q1.** The requested $.48,.50,.02$ example attains the sharp
  J1.2 **maximum** edit at its moments. Its optimal limiting score is
  at most $.043294$ by the contact estimate. The full-family bound
  keeps one actual isolate star, two internal clocks and both contact
  clocks. The two contact advances pay disjoint internal-event costs.
  The perturbed case allows internal originals, including those among
  the formerly isolated vertices.
* **Q2.** The joint budget uses signed degree discrepancies, the
  orientation at each heavy deletion, the residual opposite class
  and a chronological root cap. It applies to nonbipartite originals.
  The [examples](heavy/examples.py) include a five-cycle and binary
  holes with $.18s^2<\sigma<s^2/5$. No equality $C_*=B_*$ is assumed.
* **H1 and L2.** With $C=16/3+\pi/2$ the proposed
  $P=CR_1/2+2CR_2+R_3/2\ge C\sigma(h-\sigma)/(8C+2)$ holds.
  [Equations (6)–(11)](moments/README.md) include covariance refinements
  and the different penalty justified by the stronger rank estimate.
  In particular $R_3/2$ is already spent in the latter. These are
  additional tests even outside the displayed strip. Both requested
  regressions pass, with exact values in [the log](moments/replay.log).
* **H2.** The [old production audit](high/AUDIT.md) treats the original
  $.040900$ and closed $.040899$ cutoffs separately. The new bound
  uses Mantel inside each current neighborhood and interpolation of
  paired prices. The variance comparison separately improves the
  PR 18 cutoff by a factor 125. These comparisons cite the
  Gruslys–Letzter theorem, and the nonbipartite variance branch
  cites Häggkvist's theorem. The precise statements used are
  given in the corresponding proofs.
* **CONDITIONAL Betti use.** The input graph must be the **full graph
  of edges free at insertion** in the [Betti bridge (3)](../../BETTI_BRIDGE.md).
  On every subsequence with that cut limit, the same limiting uppers
  bound normalized total persistence with the squared inversion
  penalty added to the left, uniformly in the field. The marked
  envelope uses all completions. No such finite sampling error or
  fixed-prefix Betti upper is asserted for arbitrary designated graphs.

## What still needs proof

For Sicheng's integration, a positive-distance limit attaining $B_*$
or more must have
$$
  s>0,\quad h>.1945,\quad V>5\cdot10^{-9},\quad
  s^2/5<\sigma<.040875,\qquad V=h-4h^2-\sigma .
$$
It must lie outside the H1 strip and respect [J1.2](../README.md).
In addition, neither (6) nor (9) of H1 may certify positive loss,
and no template may yield a strict exclusion by Q1. Other researchers'
necessary conditions can further restrict this set. These are
necessary tests, without a claim that they characterize feasible
orders. The global theorem would require strict separation for the
remaining limits on each fixed annulus, or another argument forcing
entry into the established local neighborhood.

**An explicit limitation of this set of tests.** Take parts of masses
$.21,.21,.58$, the first two independent with no edges between them,
the last independent, and cross probabilities $.82,.86$ respectively.
The triangle-free kernel has
$$
 h_H=12789/62500,\quad \sigma=10213539/312500000,\quad
 V=34818357/7812500000 .
$$
It is realized in the limit by independent cross-edge sampling.
One has $0<a(1-a)-h_H\le s\le1/4$. It misses the scalar exclusion
rows. [remaining.py](remaining.py) evaluates the pivot identities
using $Kf$, verifies the strict inequalities, and checks that even
replacing the H1 split distance $m$ by $1/2$ gives negative loss
lower bounds in (6) and (9). The check at $C=4.165,6.905$ covers
the intervening coefficients by affinity in (6). The covariance
bounds can only lower those guarantees.

For any aligned template of cross area $h=xy$, the omissions satisfy
$D\ge .14h$ and $\mu\ge(h_H-h)_+$. Hence in (13)
$\sqrt{2hD}-D^2/2+\mu/2\ge3h_H/8>1/800$, larger than the greatest
possible penalty there. In (14) use $c^4 F(x/c)\ge h^2/2$ from
the prefix, $x^2+y^2\ge2h$, $D\le h$ and the same omission bound.
Its right side is at least
$$
 Jh^2+(h_H-h)_+/2\ \ge\ h_H/2-1/(16J)>.043728,
 \qquad J=1/2+.14(2\cdot4.165-1.5).
$$
Thus neither template test settles this example. Its nonbinary
edge density prevents exact equality with a template, and
$D+\mu\ge.14h_H$ rules out (15). This is a limitation of **these**
bounds. We give no competitive lower score for this kernel and
make no claim about every other available method.

## Evidence, execution and source ledger

**COMPUTATIONALLY CERTIFIED.** Use Python 3.10+ with assertions, GNU
timeout and a C++17 compiler supporting signed 128-bit integers and
UBSan. Run from this folder.

~~~sh
python3 -BS replay.py
python3 -BS replay.py --variance --high
python3 -BS replay.py --variance --high --production
~~~

The first command replays the old seven J1 checks and curvature series,
both new low-tail tables, the moment tests, 7,089 closed isolate
cells, 64 perturbation boxes, 707 active heavy-deletion cells, the
root-count regressions and the remaining example. The second adds
the new variance and high-tail computations, including 2,685 density
cells with 12,000 intervals each. These commands need only this
J1 directory and the adjacent split checker and JSON. The third
also reconstructs the two **upstream** Git inputs and replays PR 18
and the 120,060,000 directed pair checks. In a fresh repository,
obtain the two upstream revisions if absent with

~~~sh
git fetch origin 994566d1b464eaa609271013f488902e7e8933c7 7127342f9c3b235a076ce00216e5168080e939b3
~~~

Each subprocess must exit zero and reproduce the indicated bytes.
See [combined output](replay.log), [L1](boundaries/replay.log),
[upstream J1](boundaries/upstream.log), [heavy](heavy/replay.log),
[contact](isolates/replay.log), [perturbation](isolates/benchmark.log),
[H1](moments/replay.log), [variance](variance/replay.log),
[H2](high/replay.log), [old production](high/production.log) and
[remaining example](remaining.log). The code does not prove the
analytical reductions. No exhaustive search over orders in the
residual domain, independent external acceptance, or Lean verification
is claimed.

**Acknowledged in this run.** J1-20261213-14-Q, J1-20261213-18-Q,
J1-20261214-Q-concentrated-defects and J1-20261214-2137-Q-relief
were handled together as refinements of the same node. The local
checkout at 0c4998d7e813ea428617aa60ba1e0bfcc24ddd91 was fast-forwarded
before research to the actual working HEAD below. The four dispatches
in the [parent ledger](../README.md) are retained. No separate execution
by Sicheng, Junrui or Youyang is implied. Suggested independent checks
are the mixed deletion budget and (10) for Junrui, and projection onto
a selected star, (6)–(12) and the joint charge for Youyang. Final
integration and global separation remain open.

| Comparison input | Pinned revision at start | Use |
|---|---|---|
| Shared | 7c808e7b14b8a871d38a402dc5da35abd0d16cc6 | Historical comparison |
| PR 9 | e02bfead6f00f03b0db98f5f36fe38df9dcf72a4 | Working HEAD, J1.2/J1.3 and prior Junqi inputs |
| PR 18 | 994566d1b464eaa609271013f488902e7e8933c7 | Sicheng MIDDLE, HIGH and VARIANCE |
| PR 19 | 7127342f9c3b235a076ce00216e5168080e939b3 | Junrui production ledger and sources |
| PR 17 | f00e226a9fe01e01b4256a42c233b18c58a2a73a | Round 3 support and root-tail scope |
| PR 10 | 8062abac0d911696285a2959bd60bb2aff13e2d5 | Recorded comparison head, no new lemma imported |
