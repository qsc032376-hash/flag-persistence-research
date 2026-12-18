# Transfer audit and reproduction record

The unrestricted Betti and prefix-only optima differ by at most $O(n^{7/2})$, uniformly in the coefficient field. A complete blow-up with $r$ nonempty classes has a fixed-prefix upper transfer with error $O(n^{7/2}+rn^3)$ for triangle-creating suffixes. For an arbitrary order the limiting comparison uses the full free graph. At each triangle-free cut limit of the full free graph, the optimized Betti envelope equals the marked lifetime envelope. [How to apply the local theorem](BETTI_BRIDGE.md) · [Independent analytical audit](PR9_AUDIT.md) · [Normal reverse construction](REVERSE_TRANSFER.md)

The archive's 12-vertex competitor has 24 bars of total length 520. The balanced candidate has 25 bars of total length 519. The difference between maximizing bar count and maximizing their total length is already visible on these two filtrations. [Proofs, §§2–6](TRANSFER.md)

## Status of the implications

| Claim | Status | Evidence or scope |
| --- | --- | --- |
| Total persistence is the sum of the Betti numbers | Exact | Unit edge-index time, half-open intervals, complete flag filtration |
| Prefix-only reward determines the total on the same order | False | Equation (3) gives the two correction terms. The matching construction in §5 gives a discrepancy of order $n^4$ even on a legal order |
| Betti persistence through an arbitrary designated prefix is at least its optimal reward minus $N(n-1)$ | Proved | Equation (3), arbitrary suffix, $N=\binom n2$ |
| A fixed-prefix reward upper bound transfers to arbitrary Betti continuations of that prefix | False in general | The spanning double star in §5 has $O(n^3)$ reward and a continuation with $\Theta(n^4)$ Betti persistence |
| A reward bound on a complete blow-up transfers to its optimal legal Betti continuation | Proved with finite error | Equation (8) uses the reward optimum over all suffixes. A maximal triangle-free prefix makes every suffix legal |
| A local estimate applies at the limiting target edit of the full free graph | Proved analytically, conditional on entry | Normal sorting and the fixed-cut-limit upper preserve this edit. The Betti sum also pays for displaced free edges. [Bridge §§2–4](BETTI_BRIDGE.md) |
| At each fixed triangle-free free-graph limit the optimized Betti envelope is $V_W$ | Proved uniformly over fields | [Normal witnesses and actual death marks](REVERSE_TRANSFER.md). The approximating free graphs may be chosen. |
| Finite representative sampling controls intrinsic target edit | Proved with explicit errors | [Finite comparison](FINITE_SAMPLING.md) for any partition, with a local Betti consequence for an aligned partition |
| Every near-optimal Betti order enters the local neighborhood | Open for the free graph, false for an arbitrary initial segment | The missing input is strict far-set separation. The longest triangle-free prefix can be a spanning tree. [Scope and stability](BETTI_BRIDGE.md) |
| A uniform reward bound transfers to the unrestricted Betti optimum | Proved with finite error | Equation (1). Both optima have the same field-independent leading coefficient |
| The published balanced construction is globally optimal | Disproved over every field | $520>519$ at $n=12$. The explicit $7:9$ family also exceeds the balanced leading coefficient by $77/98304$ along multiples of 16 |
| The best choice of a spanning biclique is globally optimal | Open in this audit | The transfer determines the leading coefficient only after a matching global lifetime bound and lower construction. Exact finite extremizers require a further argument |

The equations here refer to [TRANSFER.md](TRANSFER.md). The finite counterexample originates in [Phase III](../../phases/persistence_phase3/README.md). Its proof in §6 uses the join formula and supplies a six-by-six certificate for the optimal balanced continuation. No full optimization at 12 vertices or claim about the least size of a counterexample is needed.

## Joint structural budgets

The [separate LXXIII-E investigation](JOINT_BUDGETS.md) uses the published LX test domains. The positive-defect box is infeasible after adding fixed Jensen tangents, and the variance box violates a cut inequality. The larger seven-coordinate projection has [unresolved cells](joint_cover.json), including realizable prefix projections. It leaves macroscopic separation open.

The [E5 and E6 update](E5_E6.md) proves a strict lifetime gap throughout the released variance domain, the narrow unconditional focus entry strip and several broader classes. The [new joint ledger](e6-joint/README.md) distinguishes arbitrary-order exclusions from stationarity tests. Both the released focus domain and global separation remain open.

The [E6 follow-up](e6-final/README.md) replays the canonical cover and gives [one rational upper per row](e6-final/ledger.csv). Of 76 global rows, nine fail the structural tests above the density gate, rows 44, 71 and 74 have strict all-order score bounds, and 64 remain open. All three focused rows remain open. The [uniform asymptotic upper](e6-final/envelope/README.md) is $0.045349832739459363$. The [labelled regressions](e6-final/labelled/README.md) reject both spurious histories. The independent arithmetic and potential replay does not certify global separation or Lean formalization.

The [next E6 certificate](e6-next/README.md) supersedes those counts and bounds. It adds all-order exclusions for global rows 1–3 and 15. The resulting [ledger](e6-next/ledger.csv) has seven strict score rows, nine structural exclusions on the residual domain and 60 open global rows. The unrestricted limiting upper is $.045267823866514259$. The common upper on the three focused rows is $.045237348793137020$. All three remain open. The [residual file](e6-next/open.csv) separates actual prefixes from the bounds that are still too high. Macroscopic separation remains unproved.

The [degree history certificate](e6-chain/README.md) improves the unrestricted limiting upper to $.044977025277618004$ and the focused upper to $.044946420793777187$. It follows each original across time and adds eight strict global rows (30, 33–36 and 63–65). The [current ledger](e6-chain/ledger.csv) has 15 strict score rows, nine structural exclusions on the residual domain and [52 open rows](e6-chain/open.csv). Row 66 alone gives the largest upper. All three focused rows and macroscopic separation remain open.

## J1 prescribed edit and annuli

[PR 18 §§2–3 follow-up](j1-localization/README.md) gives the exact minimum
and maximum possible target edit at fixed $(h,\sigma)$ throughout
$h\ge.24$, and also for $h\ge.1945$ when $\sigma\le.00215$.
For **all** densities and every chronological suffix, with $s=D_*$,
the limiting score satisfies $q\le B_*-.101s^2$ if $\sigma\le s^2/15$
and $q\le B_*-.006s^2$ if $\sigma\le s^2/9$. The [finite version](j1-localization/ANNULI.md)
adds $1/(8n^2)$ at the fractional target. The free-graph bridge transfers
the limiting bounds to Betti persistence. Positive-distance competitors
with $\sigma>s^2/9$ remain outside this test. [Exact arithmetic and finite regressions](j1-localization/README.md#reproduction-and-proof-status)
are separate from the analytical proofs. No Lean verification is claimed.

### J1 residual annuli and production audit

The [continuation and exact replay](j1-localization/residual/README.md)
extend the all-density exclusion to $\sigma\le4s^2/29$ with loss
$.007s^2$. For $h\ge.1945$ the [joint deletion estimate](j1-localization/residual/heavy/README.md)
reaches $\sigma\le s^2/5$ with loss $.005s^2$.
Every [complete biclique plus isolates](j1-localization/residual/isolates/README.md)
has loss at least $s^2/50$. The $.48,.50,.02$ benchmark has limiting
score below $.043294$, with a [separate perturbation theorem](j1-localization/residual/isolates/STABILITY.md).
The [moment comparison](j1-localization/residual/moments/README.md)
retains the pivot variances and excludes a further strip.
The limiting [small-variance](j1-localization/residual/variance/README.md)
and [high triple mass](j1-localization/residual/high/README.md)
thresholds are $5\cdot10^{-9}$ and $.040875$ respectively.
The positive-distance problem for the remaining intermediate parameters
is open. All Betti applications above require the full free graph.

### J1 continuation and the remaining separation lemma

The [new cover ledger](j1-localization/continuation/COVER.md)
excludes $s\ge.152176$, $h\ge.24925$ and, separately, $\sigma\le.22s^2$
at positive distance. The last test has quadratic coefficient .0027
at $h\ge.1997$ and .000035 at arbitrary density. The [small-defect
implication](j1-localization/continuation/ENTRY.md) also covers
$\sigma\le10^{-3412}$ using D's intermediate estimates. The
[weighted merge](j1-localization/continuation/POOL.md) encloses
the optimized three-class value between .04069973433710 and
.04069973433851. [Degree and fill estimates](j1-localization/continuation/CAPS.md)
cover all suffixes of the three .23 delayed examples on closed
subdomains, leaving all three whole focused rows open. A five-cycle
in global row 61 survives the tabulated sufficient tests. J1 and
macroscopic separation remain open. [Proofs and offline replay](j1-localization/continuation/README.md).

### J1 follow-up on bipartite cores and contacts

The [next packet](j1-localization/contacts/README.md) proves that
at liminf score at least $B_*$, peeling vertices of degree at most
$4/11$ of the current order must eventually always leave a bipartite
graph on more than 51.2% of the vertices. This also holds on actual
full free graphs of Betti orders by a [codegree distribution argument](j1-localization/contacts/CORE.md).
The [row 61 pentagon](j1-localization/contacts/BALL.md) was already
covered by XL. The new upper is $.043722649209$ throughout cut
distance $.0018$. The [contact bound](j1-localization/contacts/CONTACT.md)
proves a full quadratic and a cubic penalty for two 5% omission caps,
including an extension to weighted supports. It gives new
[subdomains on each focused row](j1-localization/contacts/FOCUS.md).
Three whole focused rows and 52 global rows remain open. No global
optimality or kernel verification is claimed.

## Reproduction

From the repository root, run the following command with standard Python 3.10 or later and assertions enabled.

~~~
python3 workstreams/junqi/verify_transfer.py all
~~~

The options `small`, `twelve`, `partition`, and `field` run the corresponding checks individually. The verifier uses the standard library, deterministic vertex and edge orders, and exact arithmetic. It reads no archived scripts, scores, or input filtrations. All enumerations are exhaustive over the indicated sets, with no random seeds.

**Recorded output with Python 3.12.14**

~~~
n=4: 41 triangle-free labeled prefixes, 1902 suffix orders
empty   n=4 orders=720 distinct(P,Q)=2 maxP=1 maxQ=0 maxP_at_maxQ=1
P4      n=4 orders=6 distinct(P,Q)=2 maxP=1 maxQ=9 maxP_at_maxQ=1
C4      n=4 orders=2 distinct(P,Q)=1 maxP=1 maxQ=10 maxP_at_maxQ=1
P5      n=5 orders=720 distinct(P,Q)=14 maxP=4 maxQ=20 maxP_at_maxQ=4
C5      n=5 orders=120 distinct(P,Q)=2 maxP=3 maxQ=20 maxP_at_maxQ=3
K(2,4)  n=6 orders=5040 distinct(P,Q)=5 maxP=10 maxQ=44 maxP_at_maxQ=10
balanced: stages 1..35,36,37..66=(370, 25, 124), P=519, Q=806
  positive-length bars=25
unbalanced: stages 1..35,36,37..66=(370, 20, 130), P=520, Q=815
  positive-length bars=24
four-part test: 4 representatives, weighted total=32, conditioned total=32
face comparability graph: vertices=31, edges=90, Betti over GF(2),GF(3)=(1, 0)
~~~

The first line ranges over all triangle-free labeled graphs on four vertices with lexicographic order within each prefix, then every permutation of the remaining edges. The row for the empty prefix alone visits all $6!$ full edge orders. Each subsequent small-graph row fixes the displayed graph and the prefix order in the script, then visits every suffix. Maxima in those rows are taken for that fixed order. The last column takes the largest Betti total among suffixes achieving the displayed maximum reward. For the 12-vertex examples, $Q$ is the reward of the stated schedule. The proof of optimality at 519 concerns Betti persistence subject to the balanced constraint.

## What the verifier computes

1. At each stage it builds the vertex-edge incidence matrix and the oriented edge-triangle boundary matrix. For $u<v<w$ the triangle column is $[uv]-[uw]+[vw]$. Modular elimination computes both ranks separately over GF(2) and GF(3), giving $\beta_1=|E|-\operatorname{rank}\partial_1-\operatorname{rank}\partial_2$.
2. A second reduction visits triangles in filtration order, using the highest insertion index among the remaining edge coordinates as pivot. In the usual persistence boundary reduction, only triangle columns can pair with edges. All degree-one bars die by the final simplex. Discarding pairs born and killed at the same edge index gives the positive-length barcode. At every index its active interval count must agree with the first calculation. The number already alive at the prefix and still alive later must also equal the image rank in (4).
3. Independently of those reductions, an edge contributes to the prefix score if it is present, belongs to the designated prefix, and occurs in no present triangle. The verifier also computes the residual graph and checks (3) at each stage. The two 12-vertex orders are generated directly from the edge words in §6.
4. For the partition argument it enumerates every representative choice in a six-vertex example. It checks the pivot bound, the conditional witness coupling, and both sides of the weighted-pair count (7). The reported sums each equal 32 before division by the four equiprobable choices.
5. A field-sensitive control uses the comparability graph of the nonempty faces in the six-vertex triangulation of the real projective plane. Its flag complex is the barycentric subdivision. The signed rank routines return $\beta_1=1$ over GF(2) and $0$ over GF(3).

The universal inequalities, the all-fields counterexample, and the rational asymptotic gap are proved in the note. The computations above are finite checks. The proofs have not been kernel-verified or externally refereed. [Verifier](verify_transfer.py) · [Published conjecture](https://doi.org/10.4230/LIPIcs.SoCG.2025.14)
