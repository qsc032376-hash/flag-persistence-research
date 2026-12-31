# H46 · A decreasing stock of live monochromatic edges

**CLOSED-ALL on each indicated class.** For any triangle-free
designated prefix limit with a measurable cut $A,B$ of masses
$a,b$, put $\alpha=\min(a,b)$, $z=ab$ and $H=z(1-\kappa)$ for
cross-original mass. Relative cross omissions on rows $A$ are
at most $k$, on columns $B$ at most $l$, almost everywhere.
Allow arbitrary internal originals. Each line is closed at
all endpoints, with either orientation of the cut.

| Case | $\alpha$ | $\kappa$ | $k$ | $l$ | upper on $V_W$ |
|---|---|---|---:|---:|---:|
| A | [.497,.5] | [.038,.0415] | .60 | .050 | .043690 |
| B | [.497,.5] | [.038,.0415] | .65 | .045 | .043705 |
| C | [.4996,.5] | [.0394,.0415] | .70 | .045 | .043709 |
| P | [.4996,.5] | [.0394,.0415] | .68 | .045 | .043682 |

These are asymptotic upper bounds for all suffixes. No global
attainment, pivot, or regularity of the death law is assumed.
Case P uses a crossing price for all odd lives. Cases A–C use
a dynamic alternative. The estimates are never added. In the
[R8 extended class](../round-8/CORRELATED8.md) the row cap
was .56. On C the analogous static demotion estimate, using
the same grid with the original rates, gives only an upper
rounded up to .043804596773224 in the row-smaller orientation.

## 1. A bound at every time

Keep $G$ for crossed originals, $M$ for same-color originals
of mass $I$, $h=H+I$ and $S=1/2-h$. Columns have no internal
originals since $l<1/2$ forces common original row neighbors.
Let $w_t(i)$ be the fraction of columns with pair to $i$ absent
at time $t$, and $u(t)$ the fraction of starting cross omissions
filled. Then
$$
 0\le w_t\le k,\qquad \int_Aw_t(i)\,di=a\kappa(1-u(t)).
$$
For almost every live $ij\in M$, the two installed column
neighborhoods are disjoint. Thus $w_t(i)+w_t(j)\ge1$ and
$w_t(i)w_t(j)\ge k(1-k)$ since $1/2\le k<1$. This holds at
each cut by the forbidden witness condition. For conditional
marks, two conditional installed probabilities have product
zero almost everywhere on live triples. Hence their sum is
at most one. The live support remains triangle-free.
Weighted Mantel for this support with vertex measure $w_t(i)\,di$
bounds its unordered weighted mass by $(\int_Aw_t)^2/4$.
Indeed after normalizing a positive measure to one, endpoint
degrees sum to at most one on edges. Integration and Jensen
give $4h'^2\le\int f'^2\le h'$ for its edge mass $h'$ and
degree $f'$. The zero-measure case is immediate. Therefore
$$
 I_{\rm live}(t)\le
 \frac{a^2\kappa^2(1-u(t))^2}{4k(1-k)}.                       \tag{1}
$$
This is a bound for the entire surviving internal graph.
It deals with shared columns by weighting each row once in
the same residual hole kernel.

Demote all $M$ to the first $I$ of the suffix of $G$, in any
order, leaving subsequent times shifted by $I$. All crossed
originals survive this block by triangle-freeness. With $q_G$
the actual designated score on that longer suffix, the exact
identity is
$$
 q=q_G+I^2/2+\int_0^S I_{\rm live}(t)\,dt .                   \tag{2}
$$
Indeed $q_G$ gets $HI$ in the initial block. This cancels
the mixed prefix term. The old crossed lifetimes after that
block are unchanged. With protective marks carry the same
crossed tags over, shifted by $I$. During the artificial
initial block set $I_{\rm live}=I$ for the upper bound (1),
which still holds since $u=0$. Thus the two additional terms
in (2) together are at most the integral of (1) throughout
the longer suffix, with slack at least $I^2/2$.

## 2. Integrating along the true three clocks

Use the [R4 comparison (5)–(6)](../round-4/SEVEN_REGION_CLOCKS.md)
for $q_G$ on this proper split. Write $\beta=1-\alpha$,
$x,y$ for the smaller- and larger-side radii, so installed
internal masses are $\alpha^2x^2/2,\beta^2y^2/2$. Take $u$
as before. Relative crossed live mass is $\ell$, the dead
fraction $W_d=1-\kappa-\ell$ and $E'=\ell-(1-x)(1-y)$.
Then $q_G$ is bounded above by
$$
 F(\alpha)-(z\kappa)^2/2+z\int
 \Big[(\alpha^2 x E'-H_\beta(y)-J_A)\,dx
 +(\beta^2 y E'-H_\alpha(x)-J_B)\,dy-z\kappa W_d\,du\Big].     \tag{3}
$$
Here $H_\beta,J_A$ and their transposes are the signed pooling
and order debits in that reference, aligned to the ordered sides.
In these variables elapsed suffix mass on the longer history
is $\alpha^2x\,dx+\beta^2y\,dy+z\kappa\,du$.

For A–C, $a^2/(4zk(1-k))\le6/5$ by the interval endpoints.
Consequently in (3) replace $E'$ in the **two internal rates
only** by $E'+(6/5)\kappa^2(1-u)^2$. Keep the full crossed
dead payment in the fill rate. For the additional odd gains
during fills add outside (3) at most
$$
 \frac65 z^2\kappa^3\int_0^1(1-u)^2\,du
 \le \frac65(.0415)^3/48.                                    \tag{4}
$$
These operations integrate (1) exactly in the elapsed-mass
coordinates up to the stated upward relaxations. They hold when
several clocks move simultaneously. All kernels are monotone
on the same history and a clock of zero increment keeps the
corresponding installed pair set unchanged almost everywhere.

## 3. Alternative price P

Here use the full-life specialization of [H46 (3)](ODD9.md).
For any chronology the live bound $h-d(t)\le S-t$ from
[R7 (4)](../round-7/ODD7.md) is purely geometric.
Indeed if $y$ is installed degree and $g$ live degree, then
$\int g(2y-1)\le0$ by disjoint installed neighborhoods at live
endpoints. Also $1-y-g+2g(2y-1)\ge0$ for $0\le g\le y\le1$,
by checking $g=0,y$. Integrating proves the bound.
It gives $p_e=d_G(b_e)\ge H-S+b_e$, including for atomic
deaths. Route every $ij\in M$ uniformly over all columns to
the later leg $e$. Thus $D_{ij}\le S-H+p_e$ almost surely.
This uses neither the global slope nor a terminal cut.

Every row $i$ has positive original column degree since $k<1$.
For almost every such neighbor all its $M$-partners are
missing from that column by triangle-freeness. Hence
$\deg_M(i)\le la$. Only crossing holes receive the route and
the load is at most $la/b\le1/20$, counting all partners.
By (2),
$$
 q\le q_G + I(1/2-2H)-I^2/2+
                  \tfrac1{20}\int_{\rm crossing\ holes}p_e\,de .
$$
That last integral before its factor is exactly the fill debit
$z^2\kappa\int W_d\,du$ in (3). Retain $19/20$ of the debit.
For the external term use $H\ge H_0=z_0(1-.0415)$,
$z_0=\alpha_{\min}(1-\alpha_{\min})$ and (1) at zero,
$$
 I\le I_0=\frac{(1-\alpha_{\min})^2(.0415)^2}{4k(1-k)}
 <1/2-2H_0 .
$$
The quadratic is increasing on that interval. No uncrossed
contact load or new source of capacity is needed.

## 4. Exact replay

Run `python3 -BS odd9.py` and compare [the log](certificates/odd9.log).
The [controller](odd9.py) builds a temporary variant of the
[R7 integer verifier](../round-7/focus7_grid.cpp) with asserted
unique substitutions. Use the [continuous enclosure](../round-7/FOCUS7_CLOCK.md)
and the [large-cap justification](../round-8/CORRELATED8.md).
After demotion properness is supplied directly. Trim and strip
inequalities require their local price tests and caps below one.
When the dead slope $1-2k$ is negative, its standalone lower
is dominated by zero, and the joint bound on $E'$ still takes
the cheaper of the two radius endpoints. Thus the same proof
allows caps through .70.

Use 400 steps in each radius, 100 steps in $u$ with boundaries
$u_j=1-(1-j/100)^2$. The signed upper on $E'$ is retained
unchanged for the fill lower. In stock mode add the upward
integer ceiling of
$$
  400^2\,10^7 \frac65\left(\frac{415}{10^4}\right)^2
                          (1-j/100)^4
$$
to the internal $E'$ upper in each closed cell before selecting
the endpoint multiplier by its **new** sign. The added numerator
is below $10^{31}$ in signed 128-bit arithmetic and its denominator
$10(10^4\cdot100^2)^2$ fits signed 64 bits. The added live
rate in unscaled units is below .003. The
[R7 safety estimates](../round-7/FOCUS7_CLOCK.md#integer-bounds)
continue to hold using $21$ times the common denominator
as a path bound, below $2^{125}$. For reserve mode round
$19\kappa_{\min}/20$ **down** on scale $10^4$ only in the
negative fill multiplier. Keep the true lower endpoint in
all other terms. The comparison run leaves both rates unchanged.

The trilinear node potential dominates the rates by taking
the maximum over all incident cells on each grid edge. Its
partial derivatives inside cells are convex combinations of
these parallel slopes. On faces fixed coordinates have zero
derivative almost everywhere there. The increasing mass clocks
and their square roots are absolutely continuous as in R4.
Hence the terminal potential $\Psi$ bounds the continuous
integral with no extra time-window error. Use the outward
profile bound at $\alpha_{\min}$ from
[R4](../round-4/light_checks/profile.py) and the final upper
$$
 F_{\rm up}(\alpha_{\min})-(z_0\kappa_{\min})^2/2+
 \max(z_0\Psi,\Psi/4)+\text{additional term}
$$
with (4) or the quadratic of §3. The log rounds up to $10^{-15}$
and compares strictly with the rational lower
$.04372729422144104836$.

All arguments above are on marked limits. For finite sequences
use [marked compactness](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
retaining the cut on a common pullback. The limiting installed
kernel is the conditional birth distribution, and forbidden
witness triples have zero measure by the marked constraints.
A demoted block can be given fresh uniform pair marks.
Prefix normalization errors from equal labels vanish as in R4.
Thus the upper applies to $V_W$ and to limiting designated
scores. It asserts no exact finite bound or transfer to
arbitrary Betti continuations.

## 5. Explicit odd Focus 2 prefixes

For each $p=.4999,.5001$ take $a=1-p,b=p$ and
$h=.2401$. Inside $A$ put two classes of masses
$x=.016,y=.020$ joined completely. Give them disjoint
neighborhoods partitioning $B$ into masses $d=.161$ and
$v=b-d$ respectively. No other internal pairs are originals.
Write $H=h-xy$, $g=H/b$, $m=a-x-y$,
$M_0=bm-H+xd+yv$. Of the ordinary rows make $m-r$ full, where
$$
 r=\frac{M_0^2}{
 h-x(d+y)^2-y(v+x)^2-bg^2-mb^2+2bM_0-.00761}.
$$
On the remaining $r$ ordinary rows omit a biregular band
of column degree $a-y-g$ on the first column class and
$a-x-g$ on the second. These are strictly between zero and
$r<m$ by the exact checks. Use independent unit circle
coordinates within the classes with omission when the
difference modulo one is less than the required column
degree divided by $r$. Columns then have degree $g$ and the
nonfull ordinary rows degree $b-M_0/r$.

All triangles are excluded by disjointness, and the full row
class gives positive pentagon density through the two exceptional
classes. The script checks the degrees, $h$, $\sigma=.00761$,
the true maximum $p$ on the full rows, and the
[Focus 2 pivot bounds](../round-5/FOCUS2_CLOSURE.md).
The pivot neighborhood is $B$, internal mass $xy>0$, and
the two tails below .416 and .430 both have mass .036.
These are L1L and H1L signatures, strictly inside the C and
P domains. Both the [R8 .56 cap](../round-8/CORRELATED8.md)
and the [R8 exterior degree range](../round-8/ODD8_ATTACHMENT.md)
fail on **every** admissible cut for those tests. Indeed the
first exceptional class has degree .181, below $.44\cdot.497$,
below $.94\cdot.220$ and below the minimum degree forced
inside any retained core of that latter theorem. Proper-split
tests cannot apply to the whole graph by the pentagons. These
observations make no claim about every deletion test in the
archive or about full Focus 2 closure. Perturbing the masses
and band widths within the disjoint pattern preserves strict
bounds and supplies continuous examples.

Finally, the regression checks all 120 orders of a pentagon
and all 40320 orders after duplicating one endpoint. In the
second case a single hole receives two odd incidences, so a
one-to-one charge would fail. The shared bound and the
decreasing stock are checked throughout. These are controls
only. Neither example enumeration is used for the theorem.
