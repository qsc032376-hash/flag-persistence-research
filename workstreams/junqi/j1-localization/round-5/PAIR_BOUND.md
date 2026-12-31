# H28 supplement · The diagonal of the comparison kernel, including ties

**Scope.** This is a necessary condition on a deterministic binary
presentation attaining the unrestricted designated optimum $C$.
Use the vertex space of that same presentation, retaining all
auxiliary coordinates. We sharpen [Round IV (2)](../round-4/ROOT_STATIONARITY.md)
using [the temporal obstruction](ZERO_DEFECT.md). No upper below $B_*$
on a fixed prefix follows just from the necessary condition.

## 1. A strengthened simultaneous matrix test

Use the suffix clock of [H28](ZERO_DEFECT.md). Thus $h$ is the
unordered original mass, $S=1/2-h$, $b_{xy}$ is zero on originals
and the suffix mass rank otherwise, $D_{xy}$ on originals is the
essential first-witness time, $\ell(t)$ the surviving original mass,
and $T_x$ the essential supremum of $D_{xv}$ over original neighbors.
The inputs used below are as follows.

* $\ell$ is continuous and strictly decreasing, and the unconditioned
  suffix time measure has no atoms. This need not hold for a time
  distribution conditional on one endpoint.
* For almost every suffix pair $xy$, $b_{xy}=Z_{xy}$ with $Z$ from
  H28 (8), in particular $b_{xy}\le\max(T_x,T_y)$. Original degree
  $f_x$ is positive almost everywhere.
* Vertex reweighting and the disjoint-pair formula in
  [the pair-kernel proof](../round-4/ROOT_STATIONARITY.md) give a
  positive semidefinite integral kernel $M(x,y)=12C-\Pi(x,y)$,
  where
  $$
  \begin{aligned}
  \Pi(x,y)&=f_x f_y+R_{xy}+R_{yx}
    +\begin{cases}
       h+D_{xy},& W_{xy}=1,\\
       \ell(b_{xy}),& W_{xy}=0,
     \end{cases}\\
  R_{xy}&=\int W_{xv}(1-W_{yw})1_{\{D_{xv}>b_{yw}\}}\,dv\,dw.
  \end{aligned}
  $$
  Indeed, for the symmetrized score form $T_4$ this kernel uses
  $\Pi(x,y)=12(T_4)_{x,y}(1,1)$. The first variation gives row sum
  $12C$ for $\Pi$. The second gives $\Pi[u,u]\le0$ on centered
  bounded functions, hence positivity of $M$ on all bounded tests.

Define two finite measures at each root, without normalizing them,
$$
 \mu_x(H)=\int W_{xv}1_{\{D_{xv}\in H\}}\,dv,\qquad
 \nu_x(H)=\int(1-W_{xw})1_{\{b_{xw}\in H\}}\,dw.
$$
Their masses are $f_x,1-f_x$. Define
$$
 A_x=\int [1_{\{r>s\}}+\tfrac12 1_{\{r=s\}}]\,d\mu_x(r)d\nu_x(s),
 \qquad H_x=f_x^2+\ell(T_x)+2A_x .
$$
The inner integral at a single root can have a positive tie part.
The factor $1/2$ will follow from averaging two nearby roots. It
does not prescribe how to break birth ties in an order.

**Theorem.** For almost every $x$, $H_x\le12C$. For each $m$ and
almost every tuple of $m$ independent labels, the following entire
matrix is positive semidefinite:
$$
 G_{ii}=12C-H_{x_i},\qquad G_{ij}=12C-\Pi(x_i,x_j)\quad(i\ne j).
$$
Consequently almost everywhere
$$
 |12C-\Pi(x,y)|^2\le(12C-H_x)(12C-H_y),
 \qquad 2\Pi(x,y)\ge H_x+H_y.                                    \tag{1}
$$
The theorem does not look up a graphon on its null diagonal.

## 2. Proof by shrinking cells

Take nested finite generating partitions of the standard vertex
space. For a typical $x$ let $U_n(x)$ be its positive-measure cell.
Draw $u,v$ independently from normalized measure on that cell.
All limits below are conditional on $x$ and refer to these draws.
For any countable collection of bounded measurable scalar functions,
their values at $u,v$ converge in probability to the values at $x$
for almost every $x$. Apply martingale differentiation to each
function and its square. We can include measurable functions of
roots with values in $L^1$ of the other vertex as well, using scalar
distances to a countable dense set and the triangle inequality.

In particular $f_u,f_v\to f_x$ and $T_u,T_v\to T_x$. Both
$W(u,\cdot)$ and $W(v,\cdot)$ tend to $W(x,\cdot)$ in $L^1$ in
probability. The common-neighbor mass thus tends to $f_x>0$ since
$W$ is binary. The pair $uv$ is a suffix pair with probability
tending to one by triangle-freeness. Also $T_x>0$ almost everywhere
by positivity of $f_x$ and absence of a death atom at zero.

We claim $b_{uv}\to T_x$ in probability. The upper direction follows
from $b_{uv}\le\max(T_u,T_v)$. For rational $s<T_x$, $s\ge0$, the
set of original neighbors of $u$ with $D_{uw}>s$ has mass converging
in probability to $\mu_x((s,S])>0$. Only a vanishing mass of these
neighbors can fail to be original neighbors of $v$, since the two
neighborhoods differ by vanishing mass in probability. On the
intersection $b_{vw}=0<D_{uw}$, supplying an obstruction above $s$.
Thus H28 (8) forces $b_{uv}>s$ with probability tending to one.
This also follows directly from the triple constraint. By continuity
of $\ell$ and boundedness, the mean of the piecewise term of $\Pi$
tends to $\ell(T_x)$.

### Exact limit of the cross comparisons

Write $\bar\mu_n,\bar\nu_n$ for the averages of the two measures over
the cell. The conditional mean of $R_{uv}$ is the product integral
of $1_{\{r>s\}}$ against $\bar\mu_n,\bar\nu_n$. Both measures converge
weakly to their root versions, by differentiation on a countable
uniformly dense set of continuous tests. For the lower bound on the
strict contribution use continuous functions
$\chi_\delta(r-s)=\min(1,(r-s)_+/\delta)$ and let $\delta$ tend down
to zero. This alone gives the strict part of $A_x$.

For the missing half of the tie contribution, enumerate without
repetition the common positive atoms of $\mu_x,\nu_x$ by measurable
labels $\tau_i(x)$. One construction takes in order the quantiles of
$\nu_x$ at a fixed enumeration of positive rationals less than its
total mass. Keep a quantile only on the measurable set where it is
a positive atom of both measures and has not occurred at a previously
kept index. Every common atom occurs because its jump contains an
interior rational. Put
$$
 a_i(x)=\mu_x(\{\tau_i(x)\}),\qquad d_i(x)=\nu_x(\{\tau_i(x)\})
$$
on that set and both weights zero elsewhere. Off the set use any
default time, with zero weight. Measurability follows by the rational
sublevel description of quantiles and integration of the equality
indicator. On the retained set $\tau_i$ has an atomless distribution
under vertex measure. Otherwise a positive-measure set with an
identical time and $d_i>0$ would supply an atom to the unconditional
suffix measure. Restricting further to any positive cell preserves
this property on the retained set.

Fix finitely many indices with $a_i(x)d_i(x)>0$. Include the times,
weights and membership indicators in the countable differentiation
tests. Both draws belong to each retained set with probability
tending to one. Thus
$$
 \mathbb E\big[a_i(u)d_i(v)1_{\{\tau_i(u)>\tau_i(v)\}}\big]
     \longrightarrow \tfrac12 a_i(x)d_i(x).
$$
Indeed the weights may be replaced in $L^1$ by their root values
and the two independent draws restricted to the retained set have
the same atomless time law. For each fixed $\delta>0$, the portion
of this contribution already counted by $\chi_\delta$ tends to zero,
since the two times tend to the same root time in probability.
The finitely many atom pairs are disjoint for each $u,v$. Apply
this argument to the nonnegative difference
$1_{\{r>s\}}-\chi_\delta(r-s)$, then let $\delta\downarrow0$ and
increase the finite selection to obtain
$\liminf\mathbb E R_{uv}\ge A_x$.

The reverse strict comparison $r<s$ gives the complementary lower
bound by exactly the same atom calculation with the opposite
inequality. Their sum is at most the product of total masses,
converging to $f_x(1-f_x)$. The two limiting lower bounds sum to this
value, proving $\mathbb E R_{uv}\to A_x$. This proof permits arbitrary
shared-endpoint ties. It also gives the same limit for $R_{vu}$ by
exchange of the draws.

### Passing the matrix to the limit

The average of $\Pi$ on $U_n(x)^2$ therefore tends to $H_x$. On
$U_n(x)\times U_n(y)$ for independent $x,y$ the average tends to
$\Pi(x,y)$ almost everywhere by the product partition martingale
theorem. Apply positivity of $M$ to the normalized cell indicators
for all entries of the finite matrix at once and take its entrywise
limit. The cone of positive semidefinite matrices is closed. The
two-point determinant and the vector $(1,-1)$ give (1).

## 3. Concrete restrictions on the history

For a suffix pair, (1) forces
$$
 \ell(b_{xy})\ \ge\
 \tfrac12[(f_x-f_y)^2+\ell(T_x)+\ell(T_y)]
   +A_x+A_y-R_{xy}-R_{yx}.                                       \tag{2}
$$
Thus nonnegative right sides give upper time constraints by inversion
of the strictly decreasing $\ell$, or a contradiction if above $h$.
For an original the same lower bound holds for $h+D_{xy}$.
For example, at the terminal endpoint time $b_{xy}=\max(T_x,T_y)$
the cross comparisons must satisfy
$$
 R_{xy}+R_{yx}-A_x-A_y
 \ \ge\ \tfrac12[(f_x-f_y)^2+|\ell(T_x)-\ell(T_y)|].
$$
This right side is strictly positive for almost every such suffix
pair. Indeed the event $T_x=T_y$ for independent labels lies up to
a null set in the countable set of atoms of $T$. A suffix birth
cannot coincide with one of those times on positive pair mass.

One way to force this terminal case is that the endpoint of larger
$T$ has, for every rational $s$ below its $T$, positive mass of
common original neighbors with death at that endpoint greater than
$s$. The triple inequalities give the lower bound on $b$ and H28
gives the upper. In particular this applies under inclusion of that
endpoint's original neighborhood in the other's modulo null sets.
It rules out positive mass of such suffix pairs with
$R_{xy}+R_{yx}\le A_x+A_y$. Neither neighborhood inclusion nor this
last sign follows just from positive defect.
