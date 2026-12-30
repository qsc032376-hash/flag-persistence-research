# J1 refinement · results for review

Use [the J1 conventions](../README.md). The original graph is
triangle-free. Every original is inserted before any other edge.
Each post-insertion credit counts a present original still outside
all triangles. Normalize by $n^4$ and use $V_W$ for the limiting
optimized envelope of this score. Write $s=D_*$ for minimum
unordered edit at the prescribed optimal biclique split. All
score bounds below concern every chronological suffix under the
specified input hypotheses. The terminal-core assertions have
a separate application to actual Betti orders.

## Main changes

| Subject | Earlier Junqi sufficient range or guarantee | New result |
|---|---|---|
| [Outer edit](PIVOT.md), $h\ge.1997$ | $s+h-.1997<.152176$ | $s+1.6(h-.1997)<.147588$ |
| [Small defect](STRATA25.md), $h\ge.1997$ | $\sigma\le.22s^2$, loss $.0027s^2$ | $\sigma\le s^2/4$, loss $.003s^2$ |
| [Degree variance](TILT.md) | $V\le5\cdot10^{-9}$ at all densities | Ten additional bands with upper $.043675$, including $V\le.00000325$ at $h\ge.24$ |
| [Terminal bipartite fraction](CORE_OPTIMIZATION.md) | $>.512$ at constant $4/11$ | $>.55433$ under staged cutoffs ending at $10/29$ |
| [Anchored extension](EXTENSION.md) | Initial terminal core | At least $.598$ from $4/11$ or $.6175$ after staged peeling, with respective relative minimum degrees above $.288,.276$ |
| [Weighted cap](asymmetric_caps.md) | .05 on each side | .10 on each side over $[.42,.5]$, also all four requested directional trials |
| [Mixed support](raised.md) | .05 outside cap and .05 additional mean | Additional domain with .06 outside cap and .01 additional mean, retaining at least .9984 of the cubic |
| [Weighted pentagon](PENTAGON.md) | Closed cut radius .0018 | Radius .00213 with upper .043725267757 |

The edit inequality puts the whole annulus $s\ge.147588$ below
$.043725083654649687$ or at that value by the inherited
low-density bound. The quarter criterion at all densities gives
loss at least $.000035s^2$. Its finite statement adds $1/(8n^2)$.
For both peeling procedures the score hypothesis is liminf at
least $B_*$. These new fractions use changed degree guarantees.
The fixed-cutoff density relaxation at $4/11$ remains sharp
for that relaxation by [reverse attachment](core_extremizers.md).

## Nonuniform omissions

The weighted caps imply $q\le F(a)-D^2/2-D^3/(6a^2)$.
In [H13](NONUNIFORM_CONTACT.md), $D$ is the missing cross mass
on a chosen cut and $E$ its centered missing-degree second moment.
On $a\in[.421,.5]$ the conditions
$$
 \kappa=D/[a(1-a)]<k,\qquad E\le2.5a^2(k-\kappa)^2D^2
$$
suffice for $q\le F(a)-c_1D^2-c_2D^3$ with
$(k,c_1,c_2)=(.0499,.03,.6)$ or $(.0996,.014,.59)$.
This allows internal originals on the original cut and arbitrarily
large individual missing fractions. It uses the induced retained
order and a single charge for comparisons touching exceptional
labels. The full second moment is $E+D^2/[a(1-a)]$.

## Focus coverage

The [new subregion ledger](focus_subregions.csv) keeps the chart
intervals, conditional inputs and exact margins. For both
$h\in[.24007,.24013]$ and $\sigma\in[.007576368,.007636368]$ use:

* [G1](FOCUS_JOINT.md) on Focus 1, a centered omission test on
  original chart coordinates. The score upper is $.043712$.
* [G23](FOCUS_INTRINSIC.md) on Focus 2 and 3, the strip
  $2ph-h+\sigma\le.000048$ for the limiting maximum degree $p$.
  The score upper is $.043708$.
* [An additional projection](FOCUS_TILT.md) using
  $R=V-(s_0-s)_+^2/[4\alpha_*(1-\alpha_*)]$ with
  $s_0=h+\alpha_*(1-\alpha_*)-4\alpha_*h$.
  If $R\le2\cdot10^{-8}$, the score upper is $.043724$
  by the [three-clock comparison](THREE_CLOCK.md).
  In Focus 3 the stronger condition $R>10^{-5}$ is necessary
  without using a score threshold.

Each scoring domain has explicit internal examples. The smallest
displayed strict slack against the lower bracket of $B_*$
is $.00000329422144104836$. The [seven-million-cell calculation](three_clock.log)
uses two internal radii and actual cumulative fills. It does
not discretize the set of possible orders.

## Counterexamples and remaining scope

* The [equal pentagon](repair_constant.md) has repair distance
  $3/25=3R_{\rm repair}/Z$ even allowing fractional cuts and
  isolates. It rules out all four proposed universal reductions.
* A [mixed test cut](NONUNIFORM_CONTACT.md) of the balanced
  biclique attains second moment ratio four and $q=F(.5)$
  at positive missing mass. A ratio alone cannot force a
  strict same-cut penalty on arbitrary cuts.
* [Actual internal states](contact_cap_scan.csv) violate the
  unchanged 5% proof's intermediate inequality at every larger
  requested cap. A different payment proves the score bound.

The [moment-edit projection](remaining_boxes.csv) leaves 710 outer
boxes. The [frontier](J1_REMAINING_FRONTIER.md) states the remaining
pointwise separation proposition. J1, all three entire Focus rows
and 52 earlier global rows remain open. No fixed designated prefix
score bound here is a general per-prefix upper on Betti persistence.
There is no Lean verification claim.
