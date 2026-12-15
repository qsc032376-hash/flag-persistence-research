# Small degree variance with separate bounds for mean and maximum holes

**Theorem.** For a sequence of triangle-free designated originals with
any chronological completions, in the unordered normalization of
[J1](../../README.md),
$$
 \limsup V\le 5\cdot10^{-9}\quad\Longrightarrow\quad
 \limsup q\le .043723<B_*-4\cdot10^{-6}.                           \tag{1}
$$
This extends the $4\cdot10^{-11}$ implication in
[PR 18, VARIANCE](https://github.com/qsc032376-hash/flag-persistence-research/blob/994566d1b464eaa609271013f488902e7e8933c7/workstreams/sicheng/lxxvi-j1/VARIANCE.md).
We use Sicheng's one-sided deletion method and the horizon and activity
arguments from [Junqi's regular-prefix theorem](../../../global-structural-theory/QUALITATIVE_RIGIDITY.md).
The two tables here are new. They keep the actual core mean in the
nonbipartite calculation and distinguish the mean missing fraction from
the largest missing fraction in the bipartite calculation.

For example take two equal independent sides. Split the first in halves
with cross probabilities $.88\pm.00016$ to the second. Then $h=.22$,
$V=.00008^2/2=3.2\cdot10^{-9}$ and $\sigma=.0264-V$.
This is in the assigned domain and outside the previous variance
threshold, with $0<|\alpha_*(1-\alpha_*)-h|\le s\le1/4$ and
$\sigma>s^2/5$. Independent cross-edge sampling realizes the limiting
moments by convergence of the edge and two-star densities. No
optimization of that particular example is assumed.

## 1. Reduction

Take a subsequence approaching the score limsup. For $h\le.1945$
the [static integral](../high/AUDIT.md) suffices, independently of
variance. Its 500-interval loss exceeds $.0016541$ and
$1/48+355/(113\cdot128)-.0016541<.043723$. This use relies on the
Gruslys–Letzter theorem stated there. Otherwise pass to $d_0=2h>.389$,
$V\le 5.01\cdot10^{-9}$. Delete the vertices of original degree
below $d_0-\delta$ where $\delta=.00359$. Their mass $e$ is at most
$V/\delta^2<.00039$. Put $U=1-e$. Normalize the remaining vertices
to unit mass. For their mean original degree $d$ we have
$$
 d_0-2(d_0-\delta)e\le dU^2\le d_0-2d_0e+2\sqrt{Ve}+e^2 .
$$
Indeed the deleted degree sum is between $d_0 e-\sqrt{Ve}$ and
$(d_0-\delta)e$ and twice their internal mass is at most $e^2$.
Thus $d_0\le d\le d_0+.0000031$ since $2\delta\ge d_0e$.
The minimum degree in the core is at least
$d_0-\delta-e\ge m=d-.004$.

For the core degree function $f$ put $L=\operatorname{sd}(f)/2$.
Restriction to the retained population increases the original standard
deviation by a factor at most $U^{-1/2}$, by comparing to the old mean.
The removed contacts take values in $[0,e]$ and have standard deviation
at most $e/2$. Subtract and scale the degrees by $1/U$ to get
$$
 2L\le \sqrt V/U^{3/2}+e/(2U)<.000268.
$$
In particular $\int(f-d)_+\le L$. For **any** partition the sum over
its parts of the integrated positive deviations from the respective
part means is also at most $L$, by the orthogonal projection identity
for variance and Cauchy–Schwarz. The integrated negative deviations
have the same total.

For a core score upper $Q$, restore the deleted vertices at cost
$$
 U^4 Q+(1-U^4)/12.                                                \tag{2}
$$
Every retained successful comparison stays successful in the restricted
order. This is the [distinct-label count in J1.3](../../ANNULI.md)
with at most two credits on each four-set, one on a triple and one on
a pair. The finite count is bounded by the displayed expression.
For $Q<1/12$ take the smallest allowed $U=.99961$ in this formula.
Pass to one of the following two types of cores along a subsequence.
All subsequent quantities are in core units until (2) is applied.

## 2. Nonbipartite core

By [Häggkvist's pentagon homomorphism theorem and the five-class calculation](../../../global-structural-theory/QUALITATIVE_RIGIDITY.md#dense-nonbipartite-cores),
$m>.375$ implies that the core maps into a pentagon. In the nonbipartite
case all five classes are occupied. Each pair of neighboring classes
of a vertex has total mass at least $m$. Consequently $m\le.4$,
each class has mass at least $3m-1$, and completing the pentagon
gives mass at most $1-4m+5m^2$. To recall the calculation, with
pentagon adjacency $A$ and part masses $w$, the vector $r=Aw-m\mathbf1$
has nonnegative entries summing to $2-5m$. The entries of $A^{-1}$
are $1/2$ on the diagonal and adjacent pairs and $-1/2$ elsewhere.
Use $w=A^{-1}(m\mathbf1+r)$ and expand $w^TAw/2$, bounding
$r^TA^{-1}r\le(2-5m)^2/2$. Any cut of the completion misses at least
$(3m-1)^2$ by rounding one independent class at a time. Thus the
maximum cut of the core is at most $2m-4m^2=cd/2$, where
$$
                 c=(4m-8m^2)/d,\qquad .389\le d\le .404 .
$$

At a snapshot after the designated prefix, select any $k=dx/2$
mass of surviving edges, $0<x\le1$, with degree $g$ and support
of mass $z$. Units here allow $k$ on the finite edge grid.
Write $t$ for current missing degree including the self pair,
$M=\int t/2$. At a live endpoint $t\ge m$ by disjoint neighborhoods.
Every current neighborhood is independent in the selected graph.
Summing the degrees of the complementary vertex covers, each of
which induces at least $(k-cd/2)_+$ mass, gives
$\int gt\ge k+(k-cd/2)_+$. Each such cover also gives
$dt\ge\max(k,2k-cd/2)-L$ pointwise. On the support,
$$
 d\int_{\rm supp}t\ge\int gt+m(dz-2k)-L
$$
by integrating $(d-g)(t-m)$ and using $g\le f$. Use the pointwise
bound off the support, and separately on all vertices. This gives
$$
 M\ge f_0(d,x)-L/d,\qquad
 f_0=\max\{0,(2x-c)/4,
 [2(1-m)x+(x-c)_++(2m-x)z]/4\}.                                 \tag{3}
$$
For $2m<x$ substitute $z=1$ in the lower estimate. Otherwise use
$$
 z\ge\min\{1,\max(\sqrt{2dx},\sqrt{4dx^2/(2c-1+x)})\}.
$$
The first bound follows from Mantel. For the second, if the support
induces $j\ge k$ original mass, a neighborhood cut there crosses
at least $4j^2/z^2$ by averaging and Cauchy–Schwarz. Extend with
independent fair signs, also allowing random signs everywhere.
Then $cd/2\ge d/4+\max(0,4j^2/z^2-j/2)$. The positive part is
nondecreasing for $j\ge0$, giving the stated bound.

At each survivor level the suffix duration is bounded by
$1/2-d/2-M$ at its last qualifying snapshot, in core units. The
self-pair convention here cancels the finite diagonal of all pairs.
Summing over levels, then adding the prefix and taking limits, gives
$$
 Q\le d/4-d^2/8-(d/2)\int_0^1 f_0(d,x)\,dx+L/2.                 \tag{4}
$$
The lower estimate for $f_0$ after substitution is continuous at
$2m=x$ and on the compact parameter rectangle, so the varying Riemann
sums converge uniformly. The finite prefix correction vanishes.

[horizon.py](horizon.py) uses degree cells $[l,u]/R$ of width $2/R$
and level cells $[j,j+10]/R$, $R=10^5$. For $m_-=(l-400)/R$
round $(4m_--8m_-^2)/(l/R)$ up to $c_+/R$. This is an upper
bound since the numerator decreases in $m$. In units $4R^2$
the lower bound for (3)'s maximum is
$$
 \max\{0,R(2j-c_+),2(R-u+400)j+R(j-c_+)_++[2(l-400)-j-10]Z\}.
$$
Use $Z=R$ for a negative bracket. Otherwise use the support formula
rounded down at $l/R,j/R,c_+/R$, in units $1/R$. Both radicals
increase in $x$ as $c>1/2$. The baseline increases in $d$.
The resulting upper for (4) before $L/2$ is
$217964086463417181/5000000000000000000$.

## 3. Bipartite core

Write $a=1/2-r$, $b=1/2+r$ for its two masses. Before deletion the
two retained side degree sums differ by at most $d_0e$, since their
post-deletion sums agree. Subtracting the old mean and applying
Cauchy–Schwarz gives $2rUd_0\le d_0e+\sqrt V$, hence $r\le.00029$.
In respective side units the mean hole fraction is
$\bar\kappa=1-d/(2ab)\le.222$. All individual hole fractions are
at most $\kappa=1-m/b$, where
$$
       \kappa-\bar\kappa=(d-m+2mr)/(2ab)\le104/12000.
$$

At a snapshot on each side use fractions $u,v,w$ for internal
degree zero, positive through $\kappa$, and above $\kappa$, in
that side's units. Put $p=v+w$. With internal insertion mass $I$
divided by that side's squared size, on each side
$$
       2I\le\min\{p^2,w^2+v(\kappa+\min(w,\kappa))\}.             \tag{5}
$$
Indeed the second bound uses strong pairs, the weak degree sum
and one additional count of weak–strong pairs. Strong endpoints
have no live edges. All live neighbors of a weak vertex must
originally miss any one of its internal neighbors, hence have total
mass at most $\kappa$ in opposite units. With live mass $\ell$ in
cross-rectangle units it follows that
$$
 \begin{aligned}
 \ell\le L/(ab)+\min\{&
  1-\bar\kappa,\ (1-\bar\kappa)u_A+\kappa v_A,\quad
  (1-\bar\kappa)u_B+\kappa v_B,\\
  &u_Au_B-\bar\kappa(u_A+u_B-1)_++\kappa(v_A+v_B)\}.              \tag{6}
 \end{aligned}
$$
For inactive rows use their side mean and the positive excess bound
in §1. For the rectangle, the holes touching active endpoints are
at most $\bar\kappa(2-u_A-u_B)+L/(ab)$ by the **sum** of both sides'
negative deviations. Subtract from the total holes, clipping below at
zero. Thus (6) pays the excess only once.

Divide each side's actual internal events into $T$ consecutive blocks
as equal as possible. Order blocks by first insertion. At a step to
$(i,j)$ at least $(i-1)_+,(j-1)_+$ blocks have finished on the two
sides. The live count at this start bounds the whole block even
if the other side interleaves. Take subsequential limits of the
finite path and the fractions at its starts. Then (5) holds with
$2I_A\ge(i-1)_+/T$ and $2I_B\ge(j-1)_+/T$. This retains both
insertion counts. Activity choices only upper bound particular
snapshots. No reset of an actual active set is required.

Let $D$ be the largest path sum of upper bounds on the minimum in
(6) from (5) with these requirements. The prefix and cross fills
cost at most $(ab)^2(1-\bar\kappa^2)/2$ in the limit. Internal
events use weights $a^3 b,ab^3$ per unit internal-clock increment.
All three coefficients are at most $(1+2r)^2/16$, and the two
internal clocks together have length one. Hence
$$
 Q\le(1+2r)^2\left[\frac{T(1-\bar\kappa^2)+D}{32T}
                          +\frac{L}{16ab}\right].                \tag{7}
$$

[clocks.cpp](clocks.cpp) implements this upper bound in units
$1/12000^2$ for the minimum. The three rows give the range of
$12000\bar\kappa$, cell width in those units, subdivisions per unit
of $p,w$ and the block count on each side.

| Range | Width | Mesh | $T$ |
|---|---:|---:|---:|
| $[0,2400]$ | 30 | 120 | 380 |
| $[2400,2580]$ | 18 | 160 | 600 |
| $[2580,2664]$ | 12 | 240 | 960 |

Use the lower mean endpoint in (6) and (7) and the upper mean endpoint
plus $104/12000$ for the individual cap. For each closed activity box
use $p^+,w^+,v^+=p^+-w^-$ in (5), then floor $T$ times this capacity
to bound the integer requirements. Take $u^+=1-p^-$ for positive
terms and $u^-=1-p^+$ in the subtracted rectangle term. Store maxima
by the two capacity indices, symmetrize, then take upper-tail maxima.
At each lattice step add the table entry to the larger available
predecessor. These are upper bounds on every actual trajectory.
Every capacity index is at most $T$, table values at most $12000^2$,
and the final scaled test fits signed 64 bits since
$10^5\cdot3\cdot960\cdot12000^2<2^{63}$.

## 4. Reproduction and scope

Run **python3 -BS verify.py** here with C++17 and GNU timeout.
The [output](replay.log) gives the rational maxima in (4) and (7)
and the restored ceilings. In particular after (2) the nonbipartite
and bipartite upper bounds are respectively at most $.043721671782$
and $.043687120662$. Together with the small-density case this proves
(1). The input homomorphism and static extremal theorems are cited.
The chronological and limiting reductions are analytical. The checks
cover the continuous scalar ranges. There is no finite zero-error
claim or formalization.
