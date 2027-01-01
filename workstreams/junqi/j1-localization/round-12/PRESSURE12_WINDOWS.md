# H61 · Joint root and rank restrictions on shared slots

Use [the pressure inequalities](PRESSURE12.md) and
[H55 §1](../round-11/NEUTRAL11.md). Assume unrestricted attainment
at $C$. In a rank window $(u,v)$ of width $w$ with originals on a
common cut $A|B$, lower internal paid top intervals $X$ and
minimally raise the union of crossing requests $Y$. Keep the old
guards and frozen legs. Write $x=|X|$, $L=|Y|-x$ and $O$ for
the overlap volume of the two source colors' requests. These
are volume in event measure times Lebesgue rank.

The following estimates can turn an **independent** bound on
$O$ into a strict linear time cost even at small $x$. They use
the same joint move in the test of that bound. The temporal
conditions below do not presume that such a bound is available.

## 1. One cluster and a conditional original law

For the $AA$ part suppose that every lowered pair belongs to some
$U_i^2$ with disjoint measurable sets $U_i\subset A$ of masses
$c_i>0$. An arbitrary source on this side always admits the
single cluster $A$. We will also use disjoint clusters in $B$,
with indices disjoint from the first list. Keep a finite or
countable family. Fix one $i$ in $A$. Put
$$
 \begin{aligned}
 X_i &= X\text{ on }U_i^2,&Y_i&=N(X_i),\\
 m_i&=|X_i|,&y_i&=|Y_i|,\qquad L_i=y_i-m_i .
 \end{aligned}
$$
All $Y_i$ on this side lie in $U_i\times B$, by the common
contact. They are disjoint within the side. The corresponding
statement with sides reversed gives the exact accounting
$$
                L_i\ge0,\qquad \sum_i L_i=L+O .               \tag{9}
$$
The first inequality follows from feasibility of each separate
move. The second is inclusion-exclusion **between** colors.
This argument requires the stated partition of sources. Overlapping
clusters do not supply independent copies of the loss.

For a.e. rank $s\in(u,v)$ let $X_i(s),Y_i(s)$ denote the masses
of event labels at that level in those two slot sets. Let
$\nu_i(s)$ be the density of original rank mass whose $A$ endpoint
lies in $U_i$. This measurable function is between zero and one
by uniformity of the full rank. The densities on the $A$ list
sum to at most one. Define
$$
 Q_i=\int_u^v [X_i(s)\nu_i(s)+Y_i(s)(1-\nu_i(s))]\,ds,
 \qquad
 \Omega_i=\int_u^v\min(X_i(s),Y_i(s))\,ds.
$$
If $R_i$ is the change of the summed root marginal on making
just this move, then
$$
              \int_{U_i} R_i=Q_i-2 L_i .                      \tag{10}
$$
Indeed gains use two labels of $U_i$ on the event and an
expected $\nu_i(s)$ on the original, while losses use one label
on the event and the same conditional law. These calculations
concern disjoint comparisons in the objective. Matching along
a witness need not have that conditional distribution.

**Cluster inequalities.** For $0<\lambda<1/2$ and $E$ of
[H61 (7)](PRESSURE12.md),
$$
 \boxed{\lambda Q_i-L_i\le C E(\lambda,c_i),\qquad
 \Omega_i\le Q_i\le2L_i+\tfrac{11}2 c_i\sqrt{C L_i}.}         \tag{11}
$$
The first test uses $\psi=1_{U_i}$ and (10). The first comparison
in the second test is pointwise. For the last one use weight
$1+t1_{U_i}$, retaining only the constant and linear terms of
the new polynomial, with old derivative $4C c_i$. This gives
$$
 Q_i\le 2L_i+L_i/t+C(6c_i^2t+4c_i^3t^2+c_i^4t^3).
$$
At $L_i=0$ take $t$ down to zero. Otherwise take
$t=\sqrt{L_i/C}/(3c_i)$. Since $L_i\le C$, the coefficient
on $c_i\sqrt{CL_i}$ is at most $3+2+4/9+1/27<11/2$.
In applying (9), bounds on $L_i$ from the two tests and (5)
can be combined by a maximum per cluster.

**Price interpretation.** Permit any top lowering in a band
$\mathcal D_i$ on $U_i^2$ down to given floors at least H55's
floors. Use the full unpaid request space. With $\lambda$ as
above, charge sources at $1+\lambda\nu_i(s)$ and targets at
$1-\lambda(1-\nu_i(s))$. Let $M_i$ be the supremum of the
directed matching with these capacities on the original conflict
law, and let $d_i$ denote total weighted source volume. Then
$$
                         M_i\ge d_i-C E(\lambda,c_i).          \tag{12}
$$
Indeed by [H52 §1](../round-10/EXCHANGE10.md) after common
weight scaling, $d_i-M_i$ is the supremum of weighted source
volume minus weighted request volume. Top expansion preserves
requests and does not decrease the source weight. For a top
set the difference is precisely $\lambda Q_i-L_i$ for its
move. This proves (12). Conversely a strict upper certificate
on $M_i$ below this bound gives a top set with strict violation.
The vertex reweighting in (7) then improves the score.
These tilted directional capacities do not give summable charges
in the untilted H51 accounting. Testing $M_i$ by
a small feasible matching cannot certify the required upper.

## 2. A lower bound on common rank occupancy

Let $e_i,f_i$ denote the masses of event labels with positive
fiber length in $X_i,Y_i$ respectively. Then
$$
          \Omega_i\ge\frac{m_i^2}{2w(e_i+f_i)}               \tag{13}
$$
with the right side zero at $m_i=0$. This conclusion uses
only absence of a profitable fixed-rank price change in this
direction. For positive $m_i$ we have $f_i>0$ by (9).

To prove it take any ordinary directed matching of mass $b$
from $X_i$ to $Y_i$ dominated by unit slot capacities. Write
the event intervals as $(a_e,p_e)$ for a source and
$(p_f,d_f)$ for a request. At almost every matched
$(e,s),(f,t)$ the common window original has deadline
$\alpha>\max(s,t)$. Old feasibility gives $p_e\ge\alpha$
since $p_f<t$. Also $d_f\ge\alpha$ by the compensator's
essential supremum over requesting triples. These a.e. claims
hold under the matching because it is absolutely continuous
with respect to the conflict measure. The two event intervals
therefore intersect in length at least
$$
                 \min(s-a_e,t-p_f).
$$
For $z\ge0$ the matching mass with this minimum at most $z$
is at most $(e_i+f_i)z$ by the two marginal capacities.
Integration of the positive tail gives integrated intersection
length at least $b^2/[2(e_i+f_i)]$.

For each rank $r$ the mass of matched tuples for which both
intervals contain $r$ is at most $w X_i(r)$ and $w Y_i(r)$.
Indeed projecting the matching onto an event label costs at
most the length of its own interval, bounded by $w$. Thus the
same integrated intersection length is at most $w\Omega_i$.
Finally the ordinary matching supremum is $m_i$ since any
deficient source subset, after top expansion, would already
improve the fixed-rank score. Use [H52 (1)](../round-10/EXCHANGE10.md)
with $X_i$ as the whole supply, then let $b$ tend to $m_i$.
No maximizing matching, or deadline attained by a positive
mass of incident labels, is used.

## 3. Consequences for balanced blocks

Suppose $w\le.0328$. This includes the terminal interval of
[H36](../round-7/ODD7.md) at global attainment when $h\ge.24007$.
Consider any clusters on either side satisfying
$$
               m_i\ge .004 c_i^2,\qquad e_i+f_i\le c_i^2/2.   \tag{14}
$$
Then $L_i>m_i/50000$. Indeed (13) gives
$Q_i/m_i\ge .004/.0328>.12$. If $L_i\le m_i/50000$, (11)
would imply
$$
 \frac{Q_i}{m_i}\le
 \frac{2}{50000}+\frac{11}2\sqrt{\frac{3/32}{50000\cdot.004}}
 <.12 .
$$
Consequently if the qualifying clusters have total positive
volume $x_0$, then
$$
                          L+O>x_0/50000.                     \tag{15}
$$
In particular if they carry all supply, a neutral move must
use more than $x/50000$ overlap, even for equal color volumes.
An independent $O\le x/100000$ in this situation forces
$L>x/100000$. The assumptions restrict positive-length supports
of the actual source and request intervals. No inference is
made from the mere number of witness triples.

A second version uses no small support bound on the crossing
requests. On any set of indices from **one** side put
$M=\sum m_i$, $T=\sum L_i$ and
$$
 D=\int_u^v\left[\sum_i Y_i(s)-
               \sup_i(Y_i(s)-X_i(s))_+\right]ds.
$$
Then
$$
 D\le\sum_i Q_i\le
        2T+\tfrac{11}2\sqrt{C T\sum_i c_i^2}.
$$
The first inequality uses $\sum_i\nu_i(s)\le1$ on this side,
and the second is Cauchy–Schwarz in (11). Thus if
$M\ge .004\sum c_i^2>0$ and $D\ge.12M$ then $T>M/50000$
by the same computation. This applies for **any** window
width. For instance it suffices in place of the $D$ test that
at a.e. rank no individual cluster carries more than $.88$ of
the total requesting volume at that rank. A candidate escaping
this estimate with small $T$ must concentrate requests on
separate portions of the common rank clock. A fresh independent
original marginal per cluster would lose this conclusion.

These comparisons do not force (14) or the dispersed-rank
alternative for arbitrary exchanges. Even when available,
(15) still charges common requests once. Turning it into a
loss for all balanced blocks needs information limiting the
actual overlap. The [regression reader](pressure12.py)
checks the constants and the incidence computations on finite
slot models. The proof above is analytical.

[The shared diagonal estimate](PRESSURE12_DIAGONALS.md) propagates
these charges through restorations and discarded deadlines.
