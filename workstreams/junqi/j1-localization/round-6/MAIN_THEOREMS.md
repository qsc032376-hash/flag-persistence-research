# Main theorems · Round VI

Throughout, $h=\int W/2$ is unordered original density, $f$ the
degree, $\sigma=h-\int f^2$, and $s$ the minimum unordered edit to
a biclique of prescribed smaller mass $\alpha_*$. A suffix orders
**all** remaining pairs of a triangle-free designation. The value
$q$ counts original lifetimes divided by the fourth power of the
vertex count in the limit. Write $V_W$ for the optimized envelope
and $C=\sup_W V_W$. We use $B_*=F(\alpha_*)$ and the
[certified interval](../../effective-local-radius/SPLIT_CURVATURE.md)
$(.04372729422144104836,.04372729422144104837)$.
The [dependency audit](PROOF_DEPENDENCIES.md) specifies the
representation and finite graph inputs.

## 1. One global optimization of the insertion history

For a binary designation of mass $h>0$ let $r$ give the originals
uniform mass ranks in $[0,h]$. Assign each suffix pair a price $p$
in that interval, originals price zero. Impose
$r_{ij}\le\max(p_{ik},p_{jk})$ on original $ij$ for almost every
triple. Then
$$
 V_W=h^2/2+h(1/2-h)-\min_{r,p}\int_{\overline W}p.
$$
Include common atomless extensions. At fixed $r$ the cost above
compulsory common-neighbor floors is the minimum price of covering
conflicts between pair-time slots, with infima allowed. Conflicts
use actual shared labels and possibly **unequal** times. On a proper
split this gives exact matching duality. The finite variant is exact
for integer deaths even with simultaneous killings. The example in
[§7](DEATH_RANK_DUAL.md) gives a continuous cost gap at least
$1/625$ against equal-time-only pricing at fixed ranks.

On any proper split the [additional reserve test](RESERVE.md)
prices, in one matching, ordinary conflicts and the prefix and
survival gains of all subpromotions. At minimizing ranks an
unfunded amount $Z$ certifies $C-V_W\ge Z$. This is a comparison
with the unrestricted optimum. A separate [time-domain test](PROMOTION.md)
retains prescribed deadlines when delaying obstructing contacts.

## 2. The sharp ranked comparator and the correction

For uniform vertex ranks, ordering by maximum endpoint rank earns
$Q_{\rm v}$ in the limit. For $k=-F''(\alpha_*)/2$,
$$
 B_*-Q_{\rm v}\ge
 \min_{0\le z\le1}\{.000272z(2-z)+k(s-.284z)_+^2\}\ge .0033s^2.
$$
For $s\le .004$ this lower bound is $ks^2$, asymptotically sharp
on complete splits. [Proof](SHARP_RANKED.md). At an optimal binary
presentation the signed difference from the horizon ranking equals
the integrated premature-incidence gain minus lost tail credits,
with horizon atoms resolved in rank order. At minimizing death ranks
it is the independent slot mass minus the ranked death debit.
See [time integrals](SIGNED_TIME.md), [alternative cutoffs](RECONSTRUCTION.md)
and [rank formula (8)](DEATH_RANK_DUAL.md).

If a positive-density designation has a triangle-free enlargement,
the optimized chronological score strictly exceeds the supremum
of the ranked scores. For positive-density bipartite designations
equality holds exactly for spanning complete bicliques.
[Proof and old regressions](COUNTEREXAMPLES.md). General domination
of the signed difference by the ranked loss at a global maximizer
remains open.

## 3. Conditions at an unrestricted maximizer

The [root comparison](ZERO_DEFECT.md) prices any single new
independent neighborhood and jointly protected deadlines. It yields
a measurable cover dual and necessary terminal-edge restrictions.
For example the last .0009 unordered mass of originals to die
has zero overlap in measure with the sector of degree sum at least
.98 and smaller degree at least .47 times that sum. The proof
uses two endpoints of the **same** edge. See also the
[three-population tests](VARIATION.md) and
[local conditions](VARIATION_LOCAL.md). The endpoint sectors
overlap so their mass requirements cannot be added.

A separate [two-sided window theorem](SINGULAR_CLOCK.md) holds at
a fixed-prefix optimum, even for singular continuous death mass.
On a proper split, let $c_1,c_2$ be the conditional fractions of
deaths admitting each of the two kinds of single-leg obstruction
at the given time. Then almost everywhere for the death measure
$$
  c_1+c_2+\tfrac{24}{25}|c_1-c_2|\ge1.
$$
On the part absolutely continuous in suffix time, $c_1+c_2\ge1$.

## 4. Unrestricted designated bounds and structural classes

The [degree price](E6_PRICE.md) gives
$$
 B_*\le C\le .044831038869781378,\qquad
 h\le13/64\ \text{or}\ \sigma\ge.037\ \Longrightarrow\ V_W\le.043726 .
$$
It closes E6 IDs 55, 59 and 62 for all suffixes. The
[joint endpoint prices](ENDPOINT_DUAL.md) use prescribed edit and
a pair of adjacent degrees to certify nine further continuous tests
across two scopes. [Row 66](ROW66_ROUND6.md) has a new low-density
exclusion and an edit neighborhood of a split with isolates.

The [mixed attachment theorem](MULTIROOT.md) allows individual
exterior degree up to .445 of retained mass for exterior mass through
.0073 under its retained hypotheses and mean cap. Its two larger
population versions have different restrictions. In the common
Focus density and defect window, write $e=\mu(f\le.44)$ and $p$
for the maximum-degree parameter. The [Focus comparison](FOCUS2.md)
gives
$$
 \begin{array}{ll}
 p\le.501,\ e\le.0073 & V_W\le.043654550558804,\\
 e\le.007 & C-V_W>.00000013,\\
 p\le.5,\ e\le.020 & C-V_W>.00000004 .
 \end{array}
$$
Separately the bilateral H0L example of Round V, and every
proper split in the region of [§3](FOCUS2.md), satisfy
$V_W\le.043723562578726$. No Focus row has been completely excluded.
