# Splitting off the first deaths

Consider one triangle-free original graph with edge mass $h$, on $n$
vertices of mass $1/n$. Each unordered pair and each slot has mass
$\Delta=1/n^2$. Let $q_n$ be the post-insertion live-original score
in units of $n^4$, and write $\bar q=q_n-h\Delta/2$.
A completion may put the nonedges in any order. For every fixed cut
retain both internal edge lists, the nested unions of their endpoints
and the inserted cross pairs. In particular, if no edge is inserted
on side B in a window, its internal list and endpoint union are
identical at the two ends. The estimates below observe these same
states, without any rule that a path of projected counts is realizable.

For $\gamma>0$ call an original nonedge strong if it has at least
$\gamma$ mass of common **original** neighbors. Let $W_\gamma$ be
the total mass of other original nonedges. Put $v=\gamma^2$ and
$$
 G_\gamma(y)=
 \begin{cases}
 y^2/(2v)&0\le y\le 4v/5,\\
 3y-2v&4v/5<y\le v,\\
 2y^2/v-y&y>v .
 \end{cases}                                                     \tag{1}
$$

**Capacity.** At any suffix snapshot with dead original mass $y$,
at most $G_\gamma(y)$ mass of strong pairs has been inserted.
Indeed let $s$ be the mass of their endpoint union. Each endpoint
has dead original degree at least $\gamma$, witnessed by the
original common neighbors at its first such insertion. Hence
$s\le 2y/\gamma$. The mass of dead originals inside the union is
at least $(\gamma s-y)_+$ by incidence counting, at most $s^2/4$
by Mantel, and disjoint from the strong pairs. Thus their installed
mass is bounded by
$$
 s^2/2-(\gamma s-y)_+ .
$$
For $y\le v$ we have $s\le2\gamma$ and the quadratic constraint
implies $s\le 2(\gamma-\sqrt{v-y})$. Maximizing the two convex
pieces at endpoints gives the larger of $y^2/(2v)$ and
$(\gamma-\sqrt{v-y})^2$. The former dominates through $4v/5$
because $1+\sqrt{1-y/v}\ge\sqrt2$ there. On $[4v/5,v]$ both
are convex and bounded at the endpoints by the line $3y-2v$.
For $y>v$ use $2y/\gamma$ as the upper endpoint, giving the last
branch of (1). The resulting majorant is nondecreasing, including
its upward jump just after $4v/5$.

**Rank inequality.** For an integral number $x/\Delta$ of originals,
$0\le x\le h$, let $U(x)$ upper-bound the corrected score for all
prefixes at mass $x$. Then for every positive piecewise constant
threshold schedule,
$$
 \bar q\le U(x)+(h-x)^2/2+
 \int_0^{h-x}\min\{1/2-h,\ W_{\gamma(y)}+G_{\gamma(y)}(y)\}\,dy.     \tag{2}
$$
Keep the $x$ longest-lived mass by last live slot, breaking ties by
labels. Place these first in the prefix, followed by the other
originals, then the **unchanged** suffix. This permutation leaves
the total credit unchanged by triangle-freeness. On designating
only the first group, their own corrected credit is at most $U(x)$.
For the other originals assign intervals of length $\Delta$ in
increasing order of last live slot, starting at rank zero.
Throughout each interval the actual dead mass at that edge's last
live slot is at most the rank $y$, even for simultaneous deaths.
Thus its last live time is at most $h$ plus the integrand of (2).
By the inclusive-slot identity
[levels (1)](../../e6-chain/levels/README.md), subtract
$(h^2-x^2)/2$ from the integral of these times for their corrected
credit. This proves (2). Each threshold is used to bound a time,
and each original contributes at just its own ranks. In particular
dead degrees are never charged additively across thresholds.

We will use the following inputs, all in corrected units.

* For $h\le .1997$ the [levels certificate](../../e6-chain/levels/README.md)
  gives $U_{\rm low}=.043725083654649687$.
* For $n\ge1000$ choose $x=\lfloor .194n^2\rfloor/n^2$.
  The same proof with 14000 levels on $[.193999,.194]$ gives
  $.043399378833354607<.0434$. In (2) through any rank $Y\le h-x$
  we may use $U=.0434$ and integrate $y+W_\gamma+G_\gamma(y)$.
  At later ranks use $y+1/2-h\le1/2$.
* Demoting a final mass $l$ of the original block always costs
  at most $l/2$, by the last-time identity alone. The suffix may
  now begin with edges creating no triangle, which is permitted.

These are finite inequalities. The
[marked representation, Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
passes uniform bounds along converging prefixes to the optimized
limiting envelope $V_W$. This passage needs a bound for the actual
approximating sequences or a separate continuity argument for the
hypotheses. In particular a minimum-degree condition need not pass
from a limit back to its approximants.
