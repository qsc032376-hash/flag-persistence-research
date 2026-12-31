# M18 · Uncapped small-variance strips on global row 66

**Status OPEN.** Keep global row 66 of the
[source ledger](../../e6-chain/ledger.csv), indices $(7,8,7,0,0,0,0)$.
Use both maximum-degree orientations and the full
[canonical domain](../../e6-final/domain/README.md). In particular
$$
 x\in[7/16,1/2],\quad y=1-x,\quad h\in[7/32,1/4],\quad
 10^{-3704}\le\sigma\le1/128,\quad 0\le D\le1/32.
$$
Here $D$ is the actual cross omission of the fixed pivot cut,
$P=\kappa_{\rm chart}=0$, and $I=h+D-xy$ is internal to its
non-neighborhood. All [Round III](../round-3/ROW66_EXCLUSION.md)
conditional tests remain. The upper on the uncut remainder is
still $11244256319404501/250000000000000000$ from that ledger.

**Additional all-order regions.** On row 66, if $V\le10^{-5}$ then
$$
 \begin{array}{c|c}
 h& V_W\text{ at most}\\\hline
 [.245,.24506]&.043287244176\\
 [.246,.24606]&.043267979092
 \end{array}
$$
These are the final two rows of the [M20 peeling theorem](GLOBAL_ROUND4.md).
It controls nonuniform original tails by a chronological comparison
on the retained bipartition and a disjoint charge on external events.
No omission cap on the whole original or its pivot cut is needed.
The original positive $\sigma$ gate is unchanged. In addition,
[the Focus tests](FOCUS1_ROUND4.md) apply anywhere the two moment
intervals intersect the row, and any proper cut satisfying
[the five-class neighborhood](FIVE_CLASS_NEIGHBORHOOD.md)
can be tested on its own parameters. These are alternative bounds.

For a realized interior aspect, take two equal independent sides
with columns on the second side. Use a row group of mass $.0001$
of degree $.2$, and the remaining rows of degree
$p=(.245-.0001\cdot.2)/.4999$, using circular bands. Every column
has degree $.49$. Thus $h=.245$, $p<.5$, $D=p(1-p-.49)$ and
$V=.4999(p-.49)^2+.0001(.2-.49)^2$. The
[checker](contact_strips.py) verifies all scalar intervals and
$.0000058<V<.00001$, beyond the direct variance test of TILT.
The pivot cut has internal edges, and the true equal-sided cut
has a relative omission of $.6$ on the low rows. This illustrates
why the small-variance result uses a new core. The rest of this
row includes cases of much higher variance, for which the
peeling loss can exceed the chronological saving. No complete
global E6 coarse row is removed by the M18–M20 tests.
