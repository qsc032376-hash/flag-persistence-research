# H11 · Continuous annular cover and the remaining separation problem

Write $W$ for the triangle-free original, $f=K1$ where $K$ is its
integral operator, $h=\int f/2$, $Q=\int f^2$, $\sigma=h-Q$,
$V=Q-4h^2$. Write $a=\alpha_*$, $b=1-a$ and $s$ for the **minimum**
unordered edit to a spanning complete $a,b$ cut on an atomless
extension. These symbols revert to whole-space units here. Every
score upper is for the post-insertion designated lifetime divided
by $n^4$ in the limit, for every suffix. $V_W$ is its optimized
marked envelope. The benchmark is bracketed in [H3](VOID.md).

## 1. A joint upper on edit and density

**Theorem.** Put $H=.1997$. Every such kernel, including the equal
blow-up of every finite graph, satisfies
$$
 h\ge H\quad\Longrightarrow\quad
 s+h-H\le\frac{1688340354682236932711}{11094678981120000000000}
 <.152176.                                                       \tag{1}
$$
Consequently the entire annulus $s\ge.152176$ has limiting score
at most $.043725083654649687$, by the [density bound](../../e6-chain/README.md).
The same conclusion follows if $s+h-H\ge.152176$. Neither condition
on edit is needed when $h\le H$.

**Proof.** Put $d=.835$. Since $\int Kf=Q$ and $\int f=2h$,
choose a pivot with degree $p$ and $T=Kf$ at the pivot such that
$T\ge p^2-d(p-2h)$. The difference has mean zero. All almost-everywhere
properties below can be required of the pivot. The set selected at
each point with probability given by adjacency to the pivot is
independent by triangle-freeness. Use a fresh uniform coordinate to
realize the set. It has mass $p$ and crossing mass $T$. For
$P=\|f\|_\infty$ we have $h\le P(1-P)$ since the complement of
each such independent set meets every edge, taking $p$ approaching
$P$. Thus $P<.725$. In particular
$$
 T\le\min(h,.725p,p(1-p)).
$$

Use closed intervals $[l,r]$ of width at most $1/20000$ for $p$,
with $L=l^2-d(r-2H)$ and $\Delta=h-H\ge0$. We have $T\ge L+2d\Delta$.
Discard only if $L>\min(H,.725r,r(1-l))$, valid since $2d>1$.
For each remaining interval test these available constructions of
a target cut, always using a new uniform coordinate.

* If $a\le p\le b$, select mass $a$ inside the independent set.
  If $p\ge b$, select mass $b$ there. With selected mass $u$
  the crossing mass is $uT/p$, at least $(u_-/r)(L+2d\Delta)$.
* If $p\le a$, select mass $b$ inside the complement. If
  $a\le p\le b$, select mass $a$ there. Put $v=u/(1-p)$.
  Crossing mass is $vT+2v(1-v)(h-T)$, including complement
  edges. With $w=u_-/(1-l)$ and $W_+=\min(1,u_+/(1-r))$ the
  checker verifies $1/2<w\le v\le W_+$. The expression increases
  in $T$. Substitute its lower bound. The constant and slope in
  $\Delta$ are at least
  $$
  w L+2W_+(1-W_+)(H-L),\qquad w[1+(2w-1)(2d-1)]
  $$
  respectively, since $0<L\le H$ and the slope is increasing in $v$.

[outer.py](outer.py) uses $a\in[.432584,.432585]$, the complementary
interval for $b$, and the resulting outer ranges for the three cases.
It verifies positive denominators and slopes at least one on each
retained case. If $C$ is the best of the available constant terms,
$s\le H+ab-2C-\Delta$ by the **candidate** cuts. Maximizing the
upper using $ab\le .432585(1-.432585)$ gives [the fraction](outer.log).
All interval enlargements favor the upper. No edit lower bound
was inferred from this construction.

## 2. Ledger for every fixed annulus

Fix $0<\rho\le1/4$ and impose $s\ge\rho$. Larger radii give the
empty set by a random target cut. The following are independent
sufficient tests, including the displayed equalities. Use the
minimum of all applicable score uppers. No losses from different
proofs are added.

| Input | Upper or loss from $B_*$ | Proof |
|---|---|---|
| $h\le H$ or $\sigma\ge31/800$ | upper .043725083654649687 | [levels](../../e6-chain/levels/README.md), [ceilings](../../e6-chain/levels/replay.log) |
| $s\ge.152176$ or $s+h-H\ge.152176$ | same | (1) |
| $V\le5\cdot10^{-9}$ | upper .043723 | [variance](../residual/variance/README.md) |
| $h\ge.24925$ | loss .000012 | [H4](DENSE.md) |
| $z=h-.1945\in[0,.03]$, $\sigma\le(.704-1.8z)(.00344-.079z)$ | loss .00002 | [moments](../residual/moments/README.md) |
| $h\ge H$, $\sigma\le.22s^2$ | loss $.0027s^2$ | [H6](STRATA.md) |
| $\sigma\le10^{-3412}$ | loss $.00383s^2$ | [H7](ENTRY.md) using D §§2–3 |
| $\sigma\le2\cdot10^{-3703}$ | loss $.1598167563s^2$ | [H7](ENTRY.md) |
| $h>0$, $R\le Zs^4/2500$ in H9 notation | loss $.0058s^2$ | [H9](REPAIR.md) |
| Complete biclique with isolates | loss $s^2/50$ | [isolates](../residual/isolates/README.md) |
| Any actual template in box (15) | loss .00022 | [perturbations](../residual/isolates/STABILITY.md) |
| Within .000028 in cut distance of the stated H3 family | upper .04372 | [H3](VOID.md) |
| H5 classes with both positive-part moments $\le10^{-7}$ | upper .0432 | [H5](TRANSPORT.md) |
| Either all-aspect cap test or any of the four three-clock domains | upper .04367 | [H11](CAPS.md) |

On this union a single valid uniform gap is
$\min(.0000022,.0027\rho^2)$. For the H6 test at lower density
use the first row. H7 includes the edit strip of the same width
because $\sigma\le s$. In the E6 chart the exact lower threshold
$10^{-3704}$ lies inside both H7 ranges. Do not round this input
to zero. The [PR 19 radius comparison](ENTRY.md) is separate.

Additional pointwise exclusions are available when the actual
right sides of moment (6) or (9) or H9 (2) give **positive** loss,
or either template (13) or (14), [weighted merge](POOL.md) or
[contact comparison](CONTACT.md) gives a strict upper. Equality
to the benchmark in any of these comparisons is left open by
that test. For a history-dependent sufficient condition, bounding
$V_W$ requires covering every competing history. A single successful
path check is insufficient. No uniform gap on the union of these
extra strict tests is assumed.

## 3. A pair of realizations in the same open canonical row

**Binary holes now covered.** Split each of the two row classes of
mass .21 and the column class of mass .58 into 50 equal parts.
From part $i$ of the first or second row class use all columns
with $(j-i)\bmod50$ respectively less than 41 or 43. Thus
$f,Kf$ have the joint law of the fractional H3 center. In particular
$$
 (h,\sigma,V)=(12789/62500,\ 10213539/312500000,\ 34818357/7812500000).
$$
The [realization](mask.log) has $s\ge ab-h>.04$, with the same
[unsuccessful scalar moment tests](../residual/remaining.log).
But this kernel has a rectangle of ones of area $.0042\cdot.4756$.
Against any pullback of a kernel bounded by .86, its cut norm
error is at least .14 times this area, above .000028. There is
only one bipartition up to reversal and null sets by positive
common neighborhoods on each side. The three degrees prevent
complete support, so H10 does not apply. Even if the row classes
are reassigned for H5, two rows from one fixed part have identical
original neighborhoods. Their centered product is nonnegative
there and one on holes. Thus $E_A\ge.0042^2(.58-.4988)>10^{-7}$.
Nonetheless the missing fractions on rows are .18 and .14, those
on columns .16. [Both new bounds](CAPS.md) apply. The sharper
one gives $V_W\le.041376145997$ for **any** arrangement with these
degree bounds and mean. The fractional center itself has the
[separate narrow enclosure](POOL.md).

**Scope update, 18 December.** The statement below concerns the
tests tabulated in this note. The example already fits an XL box.
The [rank estimate](../contacts/BALL.md) now supplies a stronger
upper and excludes its full closed cut ball of radius $.0018$.
The rest of row 61 is not settled.

**Still outside the tabulated union.** On a five-cycle take successive
class weights $(6,5,3,3,3)/20$, with complete consecutive rectangles.
Then
$$
 (h,\sigma,V,R/Z)=(81/400,9/250,99/40000,201/5440).
$$
Its degree list is $(.4,.45,.4,.3,.45)$. At target .432584 the minimum
edit is $.087955082944$. Indeed the cut cost at fixed size is affine
plus a nonnegative sum of products of selected masses on adjacent
classes. Along an opposite shift of two fractional classes it is
concave. An endpoint minimum leaves at most one fractional class
after iteration. [pentagon.py](pentagon.py) checks every such choice.
Changing target costs at most the changed mass, so $.087<s<.088$.
In particular the scalar rows fail and the example belongs to every
annulus with $0<\rho\le.087$. Bipartite tests fail by the odd cycle,
and one full adjacency rectangle already separates the example
from the H3 centers as above.

Both examples have canonical indices $(7,8,6,4,2,0,0)$, global
[row 61](../../e6-chain/ledger.csv). The maximum-degree neighborhood
has missing mass $p(1-p)-Kf$ at that pivot, respectively
$462637/6250000$ and either $.0675$ or $.0825$. Its inherited
whole-row upper is $.044362806447810016>B_*$. The [five-cycle
log](pentagon.log) also verifies that even allowing $m=1/2$ in
moment (6) at $C=4.165,6.905$ and (9) gives negative right sides.
This is a realizable obstruction to covering the parameters by
the listed tests. It gives no competitive lower score.

**Checking every template.** For clarity, neither example can be
excluded via the right sides of [template (13)–(14)](../residual/isolates/STABILITY.md).
For masses $x\le y$, $e=1-x-y$, $t=xy$, holes $D$, off-rectangle
originals $\mu$, we have
$$
 \mu=h-t+D\ge ce,\qquad \sigma\le te+D+\mu .
$$
Here $c$ is half the minimum degree, .1764 or .15, by counting
edges incident with the remainder. The second inequality follows
by changing pairs from the template with triple mass $te$.
Thus $D+\mu\ge\sigma/(1+.25/c)>.013$. This rules out box (15)
and gives (13) above $B_*$ since
$\sqrt{2tD}-D^2/2\ge D/2$ and $s^2/50\le.00125$.

In (14), first expand the larger clique on a complete core, giving
at least $t^2/2+ty^2/6$ there. Also
$4.165(x^2+y^2)-D/2-(t-1.5D)_+\ge6.83t$.
Thus the right side is at least
$$
 t^2/2+ty^2/6+et(1+y)/2+\mu/2+6.83tD .
$$
On every closed square of side $1/200$ meeting $x\le y,x+y\le1$
use lower endpoints for positive factors, clipping $e$ below at
zero, and
$\mu\ge\max(h-t_+,ce_-)$,
$D\ge\max(0,(\sigma-t_+e_+-h+t_-)/2)$.
The aligned diagonal and antidiagonal allow the cells indexed by
$\lfloor200x\rfloor,\lfloor200y\rfloor$ including endpoints.
The [mask](mask.py) and [pentagon](pentagon.py) checks give minima
above .043728. These are lower bounds on **upper expressions** only.

## 4. What remains necessary and sufficient

At fixed $\rho>0$ a candidate with $V_W\ge B_*$ must satisfy
$$
 \begin{gathered}
 .1997<h<.24925,\quad s\ge\rho,\quad s+h-.1997<.152176,\\
 V>5\cdot10^{-9},\qquad
 \max(10^{-3412},.22s^2)<\sigma<31/800,\qquad R>Zs^4/2500 .
 \end{gathered}
$$
Intersect also with the exact [lower edit](../slopes/README.md)
and [available upper edit](../README.md) ranges, including their
equality faces. Remove the closed H1 strip and every other covered
case of §2. Bounds that rely on a particular partition can be used
whenever **some** such partition exists. Structural equality at
the remaining faces, including $s=\rho$, is unresolved unless
a score test applies. There is no assertion of attainability for
the whole projected region.

The [next packet](../contacts/README.md) further requires a
retained induced bipartite subgraph as in [CORE §4](../contacts/CORE.md),
excludes the weighted pentagon neighborhood, and removes all
positive-edit cases covered by [the contact bounds](../contacts/FOCUS.md).
These extra tests preserve the equivalence below.

The missing lemma is pointwise $V_W<B_*$ on this remainder for
every $\rho>0$. Equivalently, rule out a marked order of value at
least $B_*$ on each remaining kernel. This suffices for uniform
separation on each **full** annulus. Indeed triangle-freeness is
closed in the compact cut quotient. Prescribed edit is continuous
by [the common pullback estimate](CONTACT.md). To check upper
semicontinuity of $V_W$, choose attaining laws along a sequence
realizing the limsup. The compact marked-law argument of
[Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
gives a subsequence with admissible limiting law. Its prefix
sample distributions are those of the cut limit, and its credit
is the limsup by continuity of the mark integrand. Thus $V_W$
at that limit is at least the limsup. An upper semicontinuous
function attains its maximum on the closed annulus. The missing
lemma plus §2 would make that maximum strictly smaller than $B_*$.
Conversely uniform separation implies the lemma. Compactness was
not applied to the open remainder by itself.

For actual Betti persistence the relevant input is the limit of
the **full free graph**, as in [H8](CONTACT.md). No unrestricted
optimality, per-prefix Betti upper or J1 closure follows here.
