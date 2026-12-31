# H41 · An odd edge must block contacts before it earns time

**CLOSED-ALL on the following domains.** This argument is independent
of global stationarity and of the existence of a terminal coloring.
It prices arbitrary chronological suffixes of a triangle-free
designated prefix. All decimal inputs are rational.

Split off a measurable set $E$ of mass $e$ and normalize the
retained core to mass one by dividing by $c=1-e$. In the normalized
core assume a proper split $A,B$ of masses $\alpha\le\beta$ with
$\alpha\ge a$. Require both relative crossing omission caps at
most $k$. All exterior-to-core originals meet $B$. Almost every
exterior root has degree $d_i$ into $B$ in **core units** satisfying
$$
                  d_0=.220\le d_i\le .269=d_1.
$$
Exterior originals are otherwise unrestricted. At $e=0$ no exterior
assumptions are required.

| $a$ | $k$ | $e$ at most | upper for $V_W$ | before the two-endpoint debit |
|---:|---:|---:|---:|---:|
| .490 | .025 | .030 | .043688921094564 | .043741798581559 |
| .495 | .010 | .044 | .043697300497745 | .043807879611532 |
| .498 | .005 | .052 | .043700351382204 | .043852229320497 |
| .500 | 0 | .060 | .043720441634768 | .043919251634768 |

The fifth column is an upper bound for comparison only. Every
entry in the fourth column is strictly below $B_*$.
These ranges include nonbipartite prefixes with positive odd-cycle
density. The [terminal argument](ODD8.md) handles general cuts at
global maxima. Here the coloring $A\cup E,B$ is fixed by the input
and need not be that terminal cut. Original edges inside $E$
are exactly its monochromatic originals. Whenever $ij$ is one,
its two disjoint, positive-mass neighborhoods in $B$ and a
common neighbor in $A$ give a positive supply of five-cycles
through $ij$, since $2k<1$.

## 1. Disjoint roles and one contact clock

Use the [four-label decomposition](../round-5/MULTIROOT_ATTACHMENT.md)
on one full history. Work first in a finite order with masses
divided by $n$ for each label, suppressing errors vanishing with
$n$. Core vertex and event quantities used inside a per-root
calculation are further divided by $c$ and $c^2$. Put core originals
before other originals, which redistributes the fixed triangular
prefix sum without changing any suffix times.

Write $z=\alpha\beta$, $D$ for normalized core omission
($D\le kz\le k/4$), $H=z-D$ and
$S_0=(\alpha^2+\beta^2)/2$. The no-exterior-label contribution
is at most $c^4 U$ by restriction to the core, where
$$
 U=B_+-.2116(a-.43258404247010)^2,\quad
 B_+=.04372729422144104837.
$$
Use [the .10 contact theorem](../refinement/asymmetric_caps.md)
and [global split curvature](../../effective-local-radius/SPLIT_CURVATURE.md).
Removing exterior witnesses can only increase this role. The
calculation below still uses the **full** history at all contacts.

At a core event let $x,y$ be internal radii, defined so the
installed internal masses are $\alpha^2x^2/2,\beta^2y^2/2$.
At every time live core originals have mass at most
$$
 z[(1-x)(1-y)+\rho],\qquad
 \rho=2k\sqrt{2k}.
$$
Indeed the relative mass $u$ of rows with relative internal degree
above $k$ satisfies $x^2\le u^2+2k$, by bounding ordered
incidences involving the remaining rows. Such high rows have no
lives, since each column misses at most $k$ of the rows. Also at
least $x$ of the rows have positive internal degree and each of
these can have live relative degree at most $k$, by any one
installed internal neighbor. Select the highest $x$ fraction.
The selected live rows thus have relative mass at most
$(x-u)_+\le\sqrt{2k}$. Do the same for columns and allow the
unselected rectangle in full.

The one-exterior-label contribution per root $i$ has scale $c^3$.
Its two roles are live core originals at contacts of $i$ with
the core, including original contacts, and live original spokes at
core suffix steps. Write $P,Q$ for installed contacts in $A,B$
and $s=P+Q$ for the contact rank. The live core mass at that
step is at most
$$
 T(s)=\min\{H,z-\beta(s-\beta)_+\}
$$
since the contacted rectangle is dead and $PQ\ge\beta(s-\beta)$
when $s\ge\beta$. Its integral through one is at most
$z(1-\alpha/2)\le(1-a/2)/4$. Reserve the actual difference
between $H$ and the live core mass over $0<s\le\beta$,
integrated in contact rank. Denote this reserve by $Z_i$.

Stop when $s$ first exceeds $\beta+k\alpha$. By then $P>k\alpha$,
so all spokes have died. Denote the internal radii at this stop
by $x,y$. After the stop cap $T(s)=\beta(1-s)$ by the remaining
live mass. This saves triangular area at least
$$
 \frac{\alpha^2\beta}{2}(x+y-xy-k-\rho)_+^2
 \ \ge\ \frac{\alpha^2\beta}{2}(x+y-xy)^2-\frac{k+\rho}{8},
$$
using $\alpha^2\beta\le1/8$. These ranks are disjoint from
$Z_i$ up to vanishing endpoint error.

With $d=d_i$, if live spokes have mass $m$ at column radius $v$,
no installed column pair joins a live spoke endpoint to a spoke
endpoint. Hence $\beta^2v^2\le\beta^2-2dm+m^2$.
Integrate $m\le d-\sqrt{(d^2-\beta^2(1-v^2))_+}$ in
$\beta^2v\,dv$ up to $y$. Allow all row steps and all core fills
before stopping. The spoke role contributes at most
$$
 dD+\frac d2(\alpha^2x^2+\beta^2y^2)
      -\tfrac13[d^2-\beta^2(1-y^2)]_+^{3/2}.
$$
In fact
$$
 \frac d2(\alpha^2x^2+\beta^2y^2)
 -\tfrac13[d^2-\beta^2(1-y^2)]_+^{3/2}
 -\frac{\alpha^2\beta}{2}(x+y-xy)^2\le0.                      \tag{1}
$$
At fixed $y$ this is quadratic in $x$ with nonpositive linear
term, hence maximized at an endpoint. At zero use
$d\beta\le\alpha^2$. At one it increases in $y$ since its
derivative is $\beta^2y(d-\sqrt{[d^2-\beta^2(1-y^2)]_+})$.
At $(1,1)$ it is $dS_0-\alpha^2\beta/2-d^3/3$, increasing in
$d$ through $d_1$ and decreasing in $\alpha$ through $1/2$.
The endpoint check is strict. The one-root upper is therefore
$$
              W-Z_i,\qquad
 W=(1-a/2)/4+d_1k/4+(k+\rho)/8.                              \tag{2}
$$
Only the ranks through $\beta$ remain available to pay other roles.

## 2. Joint payment for an exterior original

Let $ij$ be an original inside $E$ and $t$ its actual death.
Use the state just **before** death and, for a surviving edge,
the end state. Put $w$ equal to installed core internal mass
divided by $S_0$, so $0\le w\le1$.
The gain on $ij$ from all core suffix events is at most
$c^2(D+S_0 w)$. The two endpoints cannot both be credited this
gain. It belongs to the single edge $ij$.

For root $i$ look at contacts of ranks
$s=\beta-d_j+v$, $0<v<d_j$. All original spokes of $i$ are
already present since $d_i+d_j\le\beta$ by triangle-freeness.
For such a contact strictly before $t$, $Q\le\beta-d_j$ since
**every** contact to a neighbor of $j$ would kill $ij$. Thus
$P\ge v$ and the live-core deficit at this contact is at least
$(d_i v-D)_+$. For a contact at or after death the deficit is at
least
$$
 [z\sqrt w-D-z\rho]_+
$$
by the pre-death strip bound, since $\max(x,y)\ge\sqrt w$.
The two alternatives use the same actual contacts. Consequently
$$
 Z_i\ge\int_0^{d_j}\min\{(d_i v-D)_+,[z\sqrt w-D-z\rho]_+\}\,dv .
                                                                    \tag{3}
$$
Set $t_0=k+\rho$, $\epsilon=t_0^2$ and
$w'=(w-\epsilon)_+/(1-\epsilon)$. By concavity of the square
root on $[\epsilon,1]$, the second integrand argument is at
least $w'z(1-t_0)\ge w'd_1^2$. Hence (3) gives
$$
 Z_i\ge w'\frac{d_i}{2}(d_j-D/d_i)_+^2
       \ge w' J,\qquad J=\frac{d_0}{2}(d_0-k/(4d_0))^2.        \tag{4}
$$
This debit depends on the observed survival of the same exterior
edge that earns the two-exterior-label return. It is available
even for highly overlapping witness sets.

For each $i$ divide its **single** reserve equally among its
original exterior neighbors of total whole-space mass $m_i>0$,
discarding the reserve for $m_i=0$. By Tonelli, in unordered
units the allocated density on $ij$ is
$c^3(Z_i/m_i+Z_j/m_j)$. Since $m_i+m_j\le e$ by disjointness,
it is at least $4c^3w'J/e$. The reader checks $4cJ/e\ge S_0$
throughout each indicated interval. Thus, after joint payment,
the contribution on $ij$ against core suffix events is at most
$$
 c^2(D+S_0w)-4c^3w'J/e
    \le c^2 L,\qquad
 L=k/4+[1/4+(1/2-a)^2]\epsilon.                              \tag{5}
$$
Here $w-w'\le\epsilon$. For a complete core, this pays the
entire return of such edges against the core suffix. The same
contact order is used for every partner, and the density sums
to at most the original reserve at each endpoint.

## 3. Other comparisons and verification

Use whole-space mass $I$ of exterior originals, $I\le e^2/4$ by
Mantel, and mean normalized spoke degree $\bar d$. In
[the multiple-label count (1)](../round-5/MULTIROOT_ATTACHMENT.md#2-disjoint-multiple-exterior-classes)
the term $(c^2/2-c^2 H)I$ is precisely the provisional full
allowance of exterior originals against core suffix events.
Replace it by $c^2 LI$ **after** spending (2)'s reserves.
The two-exterior star correction still applies since its two
exterior leaves cannot be adjacent. In whole units it subtracts
$\int_K f_K f_E^2$ where $f_K,f_E$ are degrees into the core
and exterior. As all spokes meet $B$, this is at least
$c^2e^2 a(1-k)\bar d^2/(1-a)$ by Cauchy on $B$ and
$f_K\ge ca(1-k)$. The exterior-pair versus core-original term
is $c^2e^2 H/2$ and the two mixed pairings cost
$c^2e^2(\bar d-\bar d^2/2)$ together. Three and four exterior
labels cost at most $ce^3(1/4+\bar d/2)+e^4/12$, dropping a
nonnegative saving in the cited count. Thus
$$
 V_W\le c^4U+ec^3W+e^2 c^2 P+e^3 c R+e^4/12,
$$
where
$$
 P=1/8+L/4+d_1-[1/2+a(1-k)/(1-a)]d_1^2,\qquad R=1/4+d_1/2 .
$$
The quadratic in $\bar d$ increases through $d_1$. The polynomial
in $e$ increases on each tabulated interval. Its derivative is
$$
 (W-4U)c^3+(2P-3W)ec^2+(3R-2P)e^2c+(1/3-R)e^3 .
$$
The [reader](odd8.py) bounds the positive first term at the upper
endpoint, drops other positive terms and uses $c\le1$ for negative
ones. It uses an upper rational square root for $\rho$ at scale
$10^{12}$ and checks the rounded constants throughout. The last
column of the table replaces $\epsilon$ in $L$ by one.
The [transcript](certificates/odd8.log) uses upward rounding for
scores and downward rounding for margins.

**Limits.** The finite calculations count each distinct-label
comparison in units $1/n^4$. Intersecting labels contribute $O(1/n)$.
Contact ranks and radii describe the same order, with monotone right
sums or endpoints within one event of their integral bounds. For
(3) the rank interval is a union of two consecutive pieces divided
at the actual death. Each integral approximation has uniform
vanishing error. Enlarge $Z_i$ by this uniform vanishing error
before dividing by $m_i$ and averaging over neighbors, so its aggregate error is
bounded by that error times exterior mass even when $m_i$ is small.
For a limiting kernel use the
[marked sampling argument](../round-5/MULTIROOT_ATTACHMENT.md#1-label-accounting-shared-witnesses-and-the-limit-convention)
with the colors chosen first. Sampled degrees and caps differ from
the closed requirements by at most $o(1)$ with high probability by
conditional concentration. Null forbidden triples remain absent.
Use the sampled $\alpha,\beta$ and enlarged $k$, allowing a vanishing
slack in the lower bounds. If sampling interchanges the smaller
and larger sides at equality, keep the spoke side named $B$ and
use the larger of the two masses for the contact-envelope
breakpoint and the smaller for the complementary length. The
threshold using these two sizes still kills all spokes since
$\max(\alpha,\beta)+k\min(\alpha,\beta)\ge\beta+k\alpha$.
The rank interval in (3) may retain its original endpoint $|B|$
since it lies below the larger breakpoint. The strip, spoke
and capacity estimates vary continuously at equality. The same
closed bounds follow. This passage concerns the designated
envelope, with no assertion about arbitrary Betti continuations.

## 4. Real nonbipartite examples in Focus 2

Take $|A|=|B|=c/2$ in whole units. In the exterior join
two classes $X,Y$ completely. Join all of $X$ to one subset
of $B$ of mass $cd$, and all of $Y$ to a disjoint subset of mass
$cu$, where $d=.255$. Write $x=|X|$, $y=|Y|$ and use any line.

| $c$ | $x$ | $y$ | $u$ | signature |
|---:|---:|---:|---:|---|
| .966 | .019 | .015 | .230 | L1L |
| .966 | .021 | .013 | .230 | H1L |
| .964 | .020 | .016 | .244 | L1L |
| .964 | .021 | .015 | .244 | H1L |

Within the core omit a biregular band of relative degree
$$
 k'=1-4(.2401-c(dx+uy)-xy)/c^2.
$$
Use private circle coordinates on each side and omit when their
difference modulo one lies in $[0,k')$. No other originals are
present. The second theorem row applies with strict slack in
both $e$ and $k$. The construction has $h=.2401$ and positive
pentagon density.

Put $g=c(1-k')/2$. Degrees on $A$, the two neighbor classes,
the remaining columns, $X,Y$ are $g,g+x,g+y,g,cd+y,cu+x$.
A maximum-degree pivot is in the first neighbor class, with
$p=g+x$. Its neighborhood consists of $X$ and mass $g$ in $A$.
Thus the canonical internal original mass is
$(c/2-g)g+cuy>0$. The [exact checks](odd8.py) place the four
examples on the stated sides of $p=1/2$, all at $p<.501$,
in the interior of the Focus 2 moment intervals.

More precisely they pass the **failure conditions** of the
[thirteen original tests](../round-5/FOCUS2_CLOSURE.md) in
L1L and H1L. For the residual lower bound use that crossing out
of a prescribed set of mass $\alpha_*$ is at most $p\alpha_*$,
as in [the R7 witnesses](../round-7/FOCUS7_WITNESSES.md).
Rows in $X$ miss over .36 of the opposite pivot side.
The tail through .10 is empty, and deletion of mass at most
.0011 preserves both exterior classes, both column neighborhoods
and a common row for almost every such pair of columns. Thus no
proper retained split is possible in tests 8, 11–13.
Both strict low tails of [H37](../round-7/FOCUS7.md) have mass
$1-c$. In particular the last two examples have mass $.036$ in
each tail and escape even the [new $.035$ tail test](TAIL8.md).
For the five H37 attachment tests including
[STOP7](../round-7/STOP7.md), deletion of at most .027 leaves
some exterior labels of degree below $.27$, whereas a retained
vertex needs at least $.60\cdot.488\cdot.973>.27$.
These checks refer only to the specified tests. They do not
assert feasibility of every other necessary condition for global
attainment. Small perturbations preserving the disjoint attachment
pattern and the strict inequalities give further examples.
Neither L1L nor H1L is closed as a whole.

## 5. Boundary of the argument

The term (3) requires the two neighborhoods in the **same** core
part. Opposite-side attachments need no such odd-edge payment and
can be compatible with a complete bipartition. Overlapping original
neighborhoods on adjacent roots would violate triangle-freeness.
Without a lower attachment degree the uniform $J$ in (4) vanishes.
The order with a late pentagon in [H36 §6](../round-7/ODD7.md)
still illustrates why one cannot require early deaths in every
history. Here long survival itself incurs a charge. General
nonbipartite maximizers have no established split satisfying the
table, and the terminal cut alone supplies no such degree bounds.
