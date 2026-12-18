# J1 continuation · retaining a bipartite core and charging contacts

**Partial progress. J1 and LXXIII-E6 remain open.** Starting from
[PR 9 at 580f9a9](https://github.com/qsc032376-hash/flag-persistence-research/tree/580f9a9429c3ed44f23b479fe6b67875f88120cf/workstreams/junqi/j1-localization/continuation),
we address two different obstructions in the [annular ledger](../continuation/COVER.md).
One result is necessary for all competitors. The second is sufficient
on specified domains. They do not imply one another.

## Results

* [First deaths](RANK.md) gives a capacity bound for each original
  codegree threshold, integrated using actual last live slots.
  [Terminal cores](CORE.md) uses Jin's theorem, three disjoint counts
  of strong pairs, and a [rational partition](leaves.csv).
  For a sequence reaching at least $B_*$ in liminf, repeatedly deleting
  vertices of degree at most $4/11$ of the current order must eventually
  always leave a nonempty bipartite graph retaining more than 51.2%
  of the vertices. The $3/8$ version retains more than 44.1%.
  This holds for prefix credit and for the actual full free graphs of
  Betti orders over arbitrary fields. [§5](CORE.md#5-the-actual-free-graphs-of-betti-filtrations)
  proves the latter via the nonedge codegree distribution. It does not
  assume proximity of the individual reward and Betti optima.
* [Weighted pentagon](BALL.md) sharpens the upper at the example
  in global row 61 to $.042873605448$. The entire closed cut ball
  of radius $.0018$ has upper $.043722649209$. The point itself
  was already covered by XL.
* [Contact accounting](CONTACT.md) gives an all-order result on
  $.42\le a\le.5$ when each missing degree on both sides is at
  most 5% of the opposite side. For $D$ the unordered missing
  mass on this cut, it gives $q\le F(a)-D^2/2-D^3/(6a^2)$.
  Under the same caps on the positive support and an additional
  average weighted omission of up to 5% of the crossing rectangle,
  it retains the full square and at least $.9993$ of the cubic.
  This second assertion is for limiting kernels. Arbitrary correlations
  of the original holes and suffix events are allowed.
* [Edit and focus](FOCUS.md) gives $B_*-q\ge.148D_*^2$ on
  both domains and $.127D_*^2$ if the conditions hold after
  deleting at most $D^2$ vertex mass in the stated normalization.
  On each focused row the contact hypotheses imply the uniform
  upper $.043713925$. If they hold only after deleting up to
  $.00008$ of the vertices, the upper is $.043726794$.
  The three mixed examples have maximum **weighted** missing
  degrees above 84% on both sides. They verify nonemptiness,
  and supply no full-row conclusion.

All time comparisons follow one labelled order. Selecting a trim
or threshold to bound a state never changes the installed pairs.
The continuous proofs, including contact payments and limiting
transfers, require mathematical review. There is no Lean claim.

## Reproduction

Use Python 3.10+ with its standard library. The download is the
Junqi subtree including the unchanged dependencies. From an empty
directory with the archive available, run

~~~sh
unzip Junqi-J1-contacts.zip
cd j1-localization/contacts
python3 -BS replay.py > actual.log
diff -u replay.log actual.log
python3 -BS negative.py > mutations.log
diff -u negative.log mutations.log
~~~

In the Git checkout start in workstreams/junqi/j1-localization/contacts
and skip the first two commands. No network, compiler, solver or
subdivision generator is required.

* [replay.py](replay.py) reruns the split curvature enclosure,
  [fee integrals](fees.py), [applications](focus.py), the
  [independent interval verifier](verify.py), the small-state
  regressions and both original [F controls](../../e6-final/labelled/README.md).
  The [log](replay.log) includes the exact examples, remaining
  IDs, rational margins and all negative chronology controls.
  The curvature enclosure already gives the two benchmark endpoints
  used here. No million-digit computation is needed.
* The verifier re-evaluates the old density bounds on just the
  stated ranges. It checks the two template identities, every
  rotation and a vertical tiling by the fixed closed leaves.
  The final column of each score leaf is the exact rational
  upper after all rank integrals. A density leaf requires strict
  failure of the high-density test and routes to the low bound.
  There are 786 leaves across **two auxiliary domains**, with
  no rank window or interval rounding charge. The finite correction
  is explicit in CORE §3. The common asymptotic margin against
  $B_-$ for empty or nonbipartite terminal graphs is at least
  $.00000221056679136136$.
* [negative.py](negative.py) alters the tape in memory. It checks
  that a missing rectangle, gap, overlap, false score and false
  density rejection each fail. [regression.py](regression.py) checks
  (1) of RANK on every triangle-free prefix and every supergraph
  for 3–5 labelled vertices, including the empty prefix. These tests
  check implementations and do not prove the continuous estimates.
* Optional provenance only, with a fresh output filename, run
  ~~~sh
  python3 -BS core.py fresh.csv > fresh.log
  cmp leaves.csv fresh.csv
  diff -u core.log fresh.log
  ~~~
  The [generator](core.py) is never imported by the verifier.

## Remaining domain

The inherited [E6 ledger](../../e6-chain/ledger.csv) and
[open rows](../../e6-chain/open.csv) remain in force with
$\sigma\ge10^{-3704}$ interpreted exactly. The replay checks
the threshold and the inventory. To reproduce all older whole-row
upper certificates separately, use [their own instructions](../../e6-chain/README.md).

| Chart | Structural | Strict score | Open | Upper for all rows |
|---|---:|---:|---:|---:|
| Focused | 0 | 0 | 3 | .044946420793777187 |
| Global | 9 | 15 | 52 | .044977025277618004 |

The gap is an attachment problem. A large retained bipartite
graph need not meet the contact caps, and peeling at $4/11$
allows a positive mass of deleted vertices with substantial
original incidence. In the focused band the same argument forces
$r^2\ge(.24007-2/11)/(1/4-2/11)$ in the limit, but gives no
bound as small as $.00008$ on the discarded mass. The missing
step is to bound the simultaneous gain from these vertices
and the missing rectangles of the retained graph, or to exclude
such residual histories by a different argument. The
[pointwise separation lemma](../continuation/COVER.md#4-what-remains-necessary-and-sufficient)
is still needed.
