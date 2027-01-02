# Fifteen-round research register: what survives and what is still missing

This is an index of valid results and deliberate negative controls, not a
new proof of J1 and not a claim that the union of the listed domains covers
all prefixes. Rounds I and II are the *pre-numbered contacts work* and the
refinement (the convention already used by the [ten-round guide](../round-10/TEN_ROUNDS.md));
their predecessors are the initial localization, residual annuli and
continuation. There are no separate round-1/round-2 directories. The
source for Rounds I–XIV is exactly PR #34, commit
92e49ec8c12cd0cc4ad42a0807c51f3896e05902. The original files are unchanged.
Round XV is recorded below in its completed PARTIAL state.

## 1. The problem and scope

Use the asymptotic **designated** lifetime model. Every edge designated
original is inserted before other edges, and the original graphon $W$ is
triangle-free. Use unordered pair mass $h=|W|$, degree $f$, one-edge
defect $\sigma=h-\int f^2$, variance $V=h-4h^2-\sigma$, and the actual
minimum edit $s=D_*$ to a spanning biclique of prescribed optimal aspect.
Write $q$ for score of a history, $V_W$ for its fixed-prefix optimized
envelope, $C$ for the unrestricted supremum and $B_*$ for the optimized
complete-bipartition benchmark from the [biclique profile](../../BIPARTITE_OPTIMUM.md).
Its enclosure is
$$.04372729422144104836=B_-< B_*<.04372729422144104837.$$
Thus $B_* \le C$; equality is not an input.

* **All-order** bounds $V_W<B_*$ exclude a specified domain at benchmark
  competition for all suffixes.
* **Global-only** gaps $C-V_W>0$ exclude attainment of $C$ in the specified
  domain. Alone they do not establish $V_W<B_*$.
* **Trial-only** inequalities (including fixed-rank or feasible restricted
  price moves) use the actual indicated prices/ranks/history. A losing
  trial is compatible with a globally optimal old history.
* Structural screens, coherent explicit prefixes, continuous parameter
  boxes and exact finite test programs have distinct meanings. None of
  the finite replays proves an arbitrary graphon inequality by itself.
  Do not count overlapping domains or different chart inventories as
  disjoint portions of J1 proved.

The goal is the following zero-defect implication, subject to the
representation and attainment reduction in the [Round VI audit](../round-6/PROOF_DEPENDENCIES.md).
Let $W$ be binary, let original ranks $r$ be uniform in mass over
$[0,h]$, and let the other pairs have prices $0\le p\le h$, with
$r_{ij}\le\max(p_{ik},p_{jk})$ on almost every original-witness triple
and price zero on originals. If the presentation attains the
**unrestricted** supremum of $h(1-h)/2-\int_{W^c}p$, then prove
$\sigma=0$. Zero defect would yield a spanning biclique via a typical
original's complementary independent neighborhoods, followed by unique
optimal split and uniform separation on closed positive-edit annuli;
see [Round X](../round-10/J1_FRONTIER_ROUND10.md). This missing theorem
is stronger than merely establishing the value of the supremum.

## 2. Chronology and core reuse

### Foundation before the numbered rounds

* [Localization](../README.md) establishes sharp prescribed-edit extrema
  on the listed dense and moment domains, not at all densities. The
  [annulus argument](../ANNULI.md) gives strict all-order penalties on
  $\sigma\le\rho^2/15$ and $\sigma\le\rho^2/9$, $s\ge\rho>0$. The
  original isolate witness at $h=.24$ from a $.48,.50$ biclique and
  $.02$ isolates defeats the latter moment gate, not the score theorem.
* [Residual work](../residual/README.md) and the
  [continuation cover](../continuation/COVER.md) strengthen the annular
  and variance exclusions and retain the pointwise separation
  formulation. The original dispatch and follow-up queues are historical
  records, not new outstanding tasks implied by this chronology.

### I — contacts and a retained core

[Results](../contacts/README.md): actual first death/codegree capacity
feeds the terminal-core theorem. Competitive sequences under the
specified liminf hypothesis retain $>.512$ of the vertices under
$4/11$ peeling; the $3/8$ analogue is $>.441$. The conclusion has
a separate proof for full free graphs of Betti orders. The contact
payment on one proper cut of aspect $a\in[.42,.5]$, with both relative
missing-degree caps .05, yields $q\le F(a)-D^2/2-D^3/(6a^2)$
([CONTACT](../contacts/CONTACT.md)); a distinct support-weighted
variant retains the square and at least .9993 of the cubic.
The cut of the retained core need not meet those caps.
[Weighted pentagon](../contacts/BALL.md) excludes a point and closed
cut neighborhood, not all of row 61 or all Focus 2.

### II — refinement of localization, caps and attachment entry

[Results](../refinement/RESULTS.md): .10 caps, distinct nonuniform
centered-moment domains, staged core $>.55433$ and anchored extension
$\ge.6175$ (with different degree guarantees), outer annulus
$s\ge.147588$ and small positive edit with $\sigma\le s^2/4$
under the corresponding low-density/defect tests. These improve
structural entry, not complete it.
[Equal pentagon](../refinement/repair_constant.md) disproves proposed
repair shortcuts; a mixed test cut of the balanced biclique defeats a
bare ratio-based chronological penalty
([NONUNIFORM_CONTACT](../refinement/NONUNIFORM_CONTACT.md)).
Actual intermediate states violate simply reusing the 5% proof at
larger caps. The stronger payment was separately proved.

### III — actual joint attachments and coherent clocks

[Results](../round-3/RESULTS.md): sharp edit threshold
$h_c\in(.2257124098789,.225712409879)$ with exact attainable upper
above it, nested variance and Gram constraints, sampled finite-type
one-sided approximation (not exact finite-type reduction), and dense
anchored core $\ge.953$ at $h\ge.24007$ with relative minimum degree
only .278. [Joint attachment](../round-3/JOINT_ATTACHMENT.md) uses one
loss capacity per retained comparison; first-death injection fails
when gain is positive and losses zero or two claims spend one death
([FIRST_DEATH_CHARGING](../round-3/FIRST_DEATH_CHARGING.md)).
[Consistent clocks](../round-3/CONSISTENT_CLOCKS.md) integrate nested
actual hole layers; separate local worst cases cannot be stitched into
one trajectory. H17 and other gates remove specific Focus ranges.
The new structural example at $h=.2401,p=.53,D=.009$ passes the
indexed tests but no competitive history is exhibited.

### IV — bilateral layers, shared witness recursion, global deletion

[Results](../round-4/RESULTS.md): the five-class family is all-order
closed at $.04362466731252869314$ and its closed cut ball of radius
$2\cdot10^{-8}$ at $.04372603$. Nested bilateral layers and the
[seven-region signed clock](../round-4/SEVEN_REGION_CLOCKS.md) charge
one order; two-root recursion and shared-witness dual discount repeated
claims ([FOUR_LABEL](../round-4/FOUR_LABEL.md)).
[Global variational rigidity](../round-4/GLOBAL_VARIATIONAL_RIGIDITY.md)
uses vertex deletion at a global optimum; the local score is not
thereby bounded below the benchmark. The edit equality classification
includes $h=h_c$ and higher-density stability. [Negative controls](../round-4/COUNTEREXAMPLES.md)
and the [realized Focus residual](../round-4/FOCUS2_COMPLETE.md) preserve
the difference between moment predicates and actual chronology.

### V — positive deletion and limits of the endpoint-ranked comparator

[Results](../round-5/RESULTS.md): one extreme low-row class has
all-order ceiling $.04364924484510649185$; E6 ID 5 is excluded.
[Uniform deletion](../round-5/UNIFORM_DELETION.md) uses one common
density tilt of the deleted population and bounds $C-q$.
[Multi-root attachment](../round-5/MULTIROOT_ATTACHMENT.md) instead
bounds true scores under its core/exterior schedules; the two tools
have different inputs. The [ranked zero-defect theorem](../round-5/ZERO_DEFECT.md)
proves a restricted endpoint-activation optimum, not a general suffix
upper. The explicit four disjoint balanced bicliques
([COUNTEREXAMPLES](../round-5/COUNTEREXAMPLES.md)) give ranked upper
$19/1536$ and a legal chronological lower $7/512$, a gap $1/768$.
Thus no universal fixed-prefix reconstruction by such an endpoint rank.

### VI — full death-rank comparison and exact static conflicts

[Results](../round-6/RESULTS.md): under the imported marked representation
the [death-rank formula](../round-6/DEATH_RANK_DUAL.md) gives uniform
original ranks, actual pair prices and shared slot conflicts.
The full death-measure clock handles singular times, rather than a
density-only test. The [ranked stability](../round-6/SHARP_RANKED.md)
bound stays ranked, with sharp local range through .004 and global
fallback coefficient .0033. The independent recurrence matches
399 finite prefix optima; 5,316 of 20,604 rankings differ strictly
from the independent-slice relaxation. The continuous
five-interval example in DEATH_RANK_DUAL proves the latter obstruction.
[Strict separation](../round-6/COUNTEREXAMPLES.md) shows every positive
density incomplete proper bipartite designation has a chronological
advantage over the optimized ranked value. A universal same-cut
$F(a)-D^2/2$ shortcut also fails on the previously constructed
connected rectangular family. The necessary saturation criterion
alone cannot rule out the equal pentagon. Focus 2 signatures L0S/L1S
are all-order excluded, H0S/H1S global-only excluded; the large-tail
four remain. These scopes must not be interchanged.

### VII — rank exchange, terminal coloring, and actual capacity

[Results](../round-7/RESULTS.md): [rank exchange](../round-7/RANK7.md)
moves a minimizing subset stably forward at a joint optimum;
weighted Hall inequalities use one possibly singular witness incidence
law. [Capacity](../round-7/CAPACITY7.md) reserves original deadlines,
event loads and loss credits together. The proper-split omission
formula in [HOLES7](../round-7/HOLES7.md) is exact on its stated
concentrated domain, and every optimizing binary rank has no internal
Hall deficiency there. The bare comparator fails at every minimizing
rank in a separate incomplete family without the global hypothesis.
[ODD7](../round-7/ODD7.md) provides **one** measurable cut on the last
.0328 original mass for $h\ge.24007$ at attainment; the late-pentagon
control prevents extending this to every earlier original or arbitrary
suffix. The [clock cells](../round-7/FOCUS7_CLOCK.md) continue the
one-chronology and tail-deletion tools.

### VIII — joint-only gain, correlated rows, and compulsory double witnesses

[Results](../round-8/RESULTS.md): [DOUBLE8](../round-8/DOUBLE8.md)
gives an explicit history where individual switches lose $1/4000$
and $1/30000$ but the joint switch gains $3/20000$. On a separate
[sparse example](../round-8/DOUBLE8_EXAMPLE.md), even secondary
minimization at fixed prefix leaves compulsory doubles above $h/64$.
[HOLES8](../round-8/HOLES8.md) extends the exact missing-profile
range, including .79 support at .10 caps. The
[connected boundary control](../round-8/HOLES8_BOUNDARY.md) breaks
an enhanced comparison at every minimizing rank by more than
$.002e$; [repair by alternate completion](../round-8/HOLES8_REPAIR.md)
still gives $B_*-.01e^2$ under its conditions.
[ODD8](../round-8/ODD8.md) uses the VII terminal cut to route
common contacts at actual time. [CORRELATED8](../round-8/CORRELATED8.md)
closes all four assigned inputs for every suffix and specified cut
balls. [TAIL8](../round-8/TAIL8.md) strengthens the nested low-degree
tail requirements at global attainment. No whole large-tail signature
closes.

### IX — full proper-completion loss and common-root exchange

[Results](../round-9/RESULTS.md): [COMPLETION9](../round-9/COMPLETION9.md)
handles thin exterior $e\le10^{-9}$ with linear incident-original
budget and explicit degree/aspect assumptions; [HALL9](../round-9/HALL9.md)
retains the omitted full completion loss and obtains the connected
example's quadratic expansion with multiplier in
$[.328462519842,.328462519844]$. Both chronological order loss and net
Hall term may individually be linear. The [joint nine-band selection](../round-9/JOINT9.md)
allows unrestricted row tails at .045 column cap under specified mean
and normalized aspect, while the [shared strip](../round-9/TAIL9.md)
has distinct scope. [Odd routing](../round-9/ODD9.md) protects
one chronology. [Root stationarity](../round-9/SWAP9.md) gives the
necessary cost $(\int |R|)^2/12$ for a change of guaranteed credit
under unrestricted attainment, including jointly selected disjoint
windows; it does not eliminate compulsory double witnesses.

### X — local matching or improvement and retained bilateral cuts

[Results](../round-10/RESULTS.md): H49 [one deletion](../round-10/BILATERAL10.md)
gives global-only gaps over seven aspect bands with retained caps.
H50 [incomplete-core completion](../round-10/COMPLETION10.md) combines
actual fill, trim, promotion and full completion loss with quadratic
and mixed $De$ terms. H51 [post-payment routing](../round-10/MATCH10.md)
uses one shared residual capacity, not a new capacity for each demand;
H52 [guarded exchange](../round-10/EXCHANGE10.md) gives actual
deviation if its directed-matching *supremum* violates the necessary
threshold. On a genuinely crossed window
$|N(X)|\ge |X|+(|X_{AA}|-|X_{BB}|)^2/3$ at attainment.
The terminal example [EXCHANGE10_TERMINAL](../round-10/EXCHANGE10_TERMINAL.md)
improves only after simultaneous switch and tilt; separate price
and old side-tilt tests do not suffice. H53 [layer clock](../round-10/FOCUS10_CLOCK.md)
gives five all-order upper domains in combination with H51.
All sixteen new binary examples and their stated cut balls are
excluded, despite passing prior screens; four are genuinely odd.
They are not global competitors or a cover of the remaining row.

### XI — signed dual, neutral block and nested tag retention

[Results](../round-11/RESULTS.md): H54 [full rank dual](../round-11/DUAL11.md)
handles signed slot cost at fixed ranks and one common monochromatic
guard, and weighted matching without monotonicity of nonnegative
weights. Its odd-shadow application excludes global attainment on
a specified crossed-rank neighborhood, not by a failed flow search.
H55 [neutral block](../round-11/NEUTRAL11.md) forces balanced mass
and common request volume at least $x^2/6$ on a positive neutral
block; chain windows have directional loss and four-label density
under the stated assumptions. H56 [completion](../round-11/COMPLETION11.md)
extends exterior $e$ to $10^{-6}$ with specified omission caps and
no ratio $D/e$ input. H57 [nested tags](../round-11/LAYERS11.md)
gives global-only gap $>2\cdot10^{-8}$ on stated retained
incidence assumptions; a [matched pair](../round-11/LAYERS11_EXAMPLES.md)
disproves determination from the indicated degree moments.
H58 [five clock profiles](../round-11/FOCUS11_CLOCK.md) and T first
passage, with one chronological direction selection, exclude all 24
specified controls but no entire large-tail signature.

### XII — shared diagonal and six-resource packing, entropy, recovery

[Results](../round-12/RESULTS.md): H59 [diagonals](../round-12/DIAGONALS12.md)
makes first and later diagonal demands share capacity. The
[restricted neutral midpoint counterexample](../round-12/COLLISION12.md)
makes transport demanding two exact trigger witnesses smaller than
every fixed power of $x$; the enlarged earlier-trigger/later-original
relation nevertheless transports $x/64$ there. H60 [SIX12](../round-12/SIX12.md)
separates actual slot times and uses four event slots plus two
originals; near-neutrality forces positive packable mass on the
stated lag and hypotheses. [BRIDGE12](../round-12/BRIDGE12.md) prices
actual reserved mass once with the residual dual. Its exact-trigger
shortage forces an additional paid incidence, not automatically
unrestricted improvement. [RECOVERY12](../round-12/RECOVERY12.md)
keeps the possible additional protection after actual price sorting.
H61 [root entropy](../round-12/PRESSURE12.md) yields
$C\ge q\exp(4D(\nu\Vert\mu))$ for the protected real four-label
trial and rooted successful law; clustered pressure has its own
rank/cluster qualifications. H62 [shared width and passages](../round-12/PASSAGE12.md)
and H63 [overlap retention](../round-12/FOCUS12_RETENTION.md) close
specified subdomains. The 24 closed boxes receive all-order bounds
but do not cover the four signatures.

### XIII — residual density alignment, recovery sandwich and bilateral tails

[Results](../round-13/RESULTS.md): H64 [alignment](../round-13/H64.md)
uses the actual fractional reserved density; common submeasure
matching gives $R\ge K-2q-2q_B-\varepsilon$ at unit rate and direct
price gaps. Deleting entire support may lose more, and equal marginal
densities without common partners do not ensure alignment.
H65 [recovery](../round-13/H65.md) uses the same normalized shared
raised contact budget and exact strict/closed trial-price sandwich.
It permits threshold atoms; any rank-density cap used to lower the
recovery upper is an additional assumption. H66 [joint exceptions](../round-13/H66.md)
retains the R12 midpoint obstruction, proves the six-budget
replacement and supplies weighted covers on shared exception demands.
H67 [bilateral continuous domains](../round-13/H67.md) gives
global-only gaps $>1.01\cdot10^{-5}$ and $>2.75\cdot10^{-5}$,
avoiding double counting cross-medium holes.
H68 [six binary prefixes and closed boxes](../round-13/H68.md)
pass prior screens and evade those two profiles, but a separate
actual retained cut excludes them globally by $>1.02\cdot10^{-5}$.
No four-signature closure or benchmark history is shown.

### XIV — common-window certificate, its exact obstruction, asymmetric retention

[Results](../round-14/RESULTS.md): H69 [floor-aware projection](../round-14/H69.md)
retains a matching pair even on a floor tuple, yielding
$R(1-z)\ge K-2q-q_B-\varepsilon_*$ and the exact optimized reference
tradeoff
$$\inf_{\mu,\eta\le\mu,\rho}(J+|\rho|-|\eta|)
=P-|F|-|\rho|-\mathcal M(1-z_\rho)=J_\rho.$$
The single-paid Hall deficit bounds the surplus over compulsory
old double payments. H70 [actual surplus](../round-14/H70.md) measures
$E_{\rm act}$ exactly as $4q-\int_{X\cup Y}z_\pi$, and anchored
joint cones/weighted covers bound exceptions. The positive balanced
neutral-price restricted construction with $E_{\rm act}=0$ and
$q=x/128$ is genuine; its guaranteed old score $3/128<B_-$, so
it disproves universal surplus from positive packing, not J1.
H71 [recovery and root pressure](../round-14/H71.md) combines the
normalized blocker-power upper $Z_\infty$, actual color interval
and benchmark-independent necessary $L\ge U^-+\kappa d^2$.
H72 [same-window identity](../round-14/H72.md) exposes the exact
signed deficiency $\Phi$ and first unclosed residual match
inequality, rather than estimating reference alignments independently.
The midpoint control's actual-price target fails by at least
$q/(2M)$, without inventing a global score for it.
H73 [new asymmetric retained profiles](../round-14/H73.md)
allow both medium populations; the six [explicit escape centers
and boxes](../round-14/H73_ESCAPE.md) evade previous full-medium
deletions but are ruled out globally by a new low-only retained
cut with gap $>3.63\cdot10^{-5}$. No all-order bound below $B_*$ for
all those boxes or general temporal feasibility follows.

### XV — signed gain, exact residual Hall and strict recovered law

* [H74](H74.md) expresses the directional target as the signed surplus
  $H=D_n-D_o-q_{B1}=p_+-p_-$ on the actual tuple law. Actual floor
  penalties, signed weighted covers and a positive-only subpacking give
  a distinct route from unsigned exception size. Its explicit five-part
  balanced construction has $q=3/160000$ and genuine positive
  directional transport, but is neither neutral nor benchmark-attaining.
* [H75](H75.md) identifies the exact surplus $\mathfrak e$ with the
  maximum residual paid Hall deficit over paid sets independent in
  the double-paid conflict law; equivalently subtract the actual
  minimal double-paid repair-cover cost. The sharp bracket
  $\mathfrak d/2\le\mathfrak e\le\mathfrak d$ identifies true capacity
  upper/lower directions. Normalized actual witness fibers provide a
  constructive transport and shared-budget $(2k+1)$-edge augmentation.
  The five-edge example gives no shorter path yet a positive augmentation.
* [H76](H76.md) applies root pressure to the feasible strict recovered
  sublaw itself, giving $L\ge U^-+\kappa(m-n+U^-_A-U^-_B)^2$ without
  possible tie cancellation. Its centered and entropy forms retain
  root information; one actual measurable early slice within a price
  atom safely gives extra recovery if its installed-witness fiber is
  zero. The below-benchmark balanced example separates H71 from H76,
  and a safe tie refinement improves that old score.
* [H77](H77.md) combines signed gain, exact Hall surplus and protected
  recovery on the same true window/ranks/guard/pricing. The first missing
  capacity comparison is $e\le (H-2\delta_C-s_E)/2$, with both direct
  matching/cover bounds and consistency interval using an actual
  price cap. The one-sided new-paid loss dominates the other two
  H72 unit-rate reserve estimates. Neither a losing specific trial
  nor failure of the benchmark threshold refutes global attainment
  absent additional premises. The missing universal construction
  is stated explicitly in H77 §4.
* [H78](H78.md) expands retained deletion endpoints using the old
  aspect-specific S/T clocks and gives an exact actual partial bilateral
  deletion by independent atomless tags. The [six new binary centers
  and rational boxes](H78_ESCAPE.md) evade older fixed full-medium and
  low-only routes but are globally excluded through partial retention.
  They are not escape from every prior permitted partial cut, nor
  are their temporal/stationarity conjunctions established.

All four Focus 2 signatures remain open, and no global rigidity
theorem for J1 is claimed. See the [results](RESULTS.md),
[dependencies](PROOF_DEPENDENCIES.md) and
[new frontier](J1_FRONTIER_ROUND15.md) for the exact certificates.

## 3. Core dependency chain and remaining gap

Two chains operate in parallel.

**Representation and chronology.** The
[marked graph limit reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
and [R6 dependency audit](../round-6/PROOF_DEPENDENCIES.md)
are needed for unrestricted attainment, binary deterministic
presentation on a pullback, then R5's atomless aggregate
death/rank conclusions at the optimum. This yields the R6 exact
rank-score/price formula. R7's tail coloring and ranked exchanges
give conditional crossed windows. R8–X shared demands and joint
root exchange feed H54's common guard, H55 near-neutral pressure and
H59/H60 actual six-budget relation. H64–H70 then reserve and
project the true packed densities while tracking floor mass and
old/new double payments. H65/H71 and H61 give actual recovery
bounds and root reweighting, not simply protected price loss.

Concretely, R14's floor-aware projection has
$$
a=|\rho|=2q-q_B,\quad J_\rho=P-|F|-a-\mathcal M(1-z_\rho),\quad
\mathfrak e=J_\rho-D_o.
$$
At attainment $\delta_C=C-B_->0$ and
$s_E=E_{\rm act}-E\ge0$, where $E$ is a certified lower of the
extra incidence on this actual reserve. The exact R14 criterion is
$$
\Phi=2\delta_C + D_o-D_n+q_{B1}+2\mathfrak e+s_E\le0.
$$
First require a real feasible packed law with a positive, sufficiently
large **new-minus-old** signed excess. No amount of reference
optimization can fix $D_n\le D_o$ on a fixed packing. Once the
weaker directional threshold can hold, the missing capacity
comparison is precisely
$$
\mathcal M(1-z_\rho)\ge T-B_--|F|-a+q_B-E/2,\qquad T=h(1-h)/2 .
$$
This is a lower on a real supremal matching in the specified
residual conflict relation; a found packing only gives a lower,
never a capacity upper. A legitimate upper is supplied by a
measurable cover/dual or proved structural obstruction. Approximated
attainment and exact common floor/partner data matter.

For recovery, neither strict $\Phi$ nor small recovery alone
automatically contradicts an old global optimum. On one actual
trial with old-to-new protected loss $L$, true recovered gain $G$,
actual new score $q'=C-L+G$, certified recovery upper $Z$ and loss
lower $\ell$, one gets $C-q'\ge\max(0,\ell-Z,\kappa d^2)$
under the stated R14 assumptions. If true neutrality is
independently required and disproved this excludes that trial.
The actual **global** necessary inequality involving the guaranteed
recovery $U^-$ and root pressure is $L\ge U^-+\kappa d^2$.
A violation contradicts an alleged unrestricted attaining history.
A worse deviation does not. H74–H77 preserve the actual same
cut, guard, window, ranks, lag, old/new prices, pair law and
budgets throughout. The desired universal construction of an
improvement or a necessarily neutral trial from *every* remaining
positive-defect candidate has not been proved in the inherited
work. It would be invalid to use a different compatible-looking
trial for each of the three bounds.

**Structural exclusion.** Localization/annuli and binary
realizability constrain moment/edit space. Actual core selection,
nested simultaneous omission layers, chronological caps and
one-union vertex deletion yield all-order or global-only exclusions
depending on the proof. H67–H73 improve bilateral retention and
reject explicit escape families. The surviving Focus 2 signatures
L0L, L1L, H0L, H1L retain the boundaries and all earlier
applicable tests from [the R14 frontier](../round-14/J1_FRONTIER_ROUND14.md).
A global candidate needs failure on every admitted single deletion
and cut as well as all same-history chronological and stationary
tests. No known explicit history in these domains has been verified
to attain the benchmark and satisfy the complete conjunction. No
absence-of-example argument suffices to eliminate any signature.

**Transfer.** The final rigidity implication, with imported
representation hypotheses justified and the zero-defect
classification, would give the desired annular separation and
compatible optimized full-free-graph transfer. The existing
[Betti bridge](../../BETTI_BRIDGE.md) explicitly blocks a
per-prefix general transfer: the double-star example shows why
a lifetime upper for a smaller chosen designation does not upper
bound an arbitrary continuation's actual Betti persistence. No
Lean verification or completion of the broader E6 chart is claimed
by this historical register.
