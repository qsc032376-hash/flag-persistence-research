# H61 and H59 · From localized pressure to diagonal capacity

Under the global-attainment assumptions of [H59](DIAGONALS12.md),
take the same two-color move, loss $L$, width $w$, event mass $S$,
mutable crossing mass $D$, and **one** physical matching supremum
$M_\delta$. Use the [disjoint cluster decomposition](PRESSURE12_WINDOWS.md)
on each side. In particular every source event has both endpoints
in the same cluster, and a single whole side is always a permitted
cluster. For a positive-volume cluster use the pre-restoration data
$$
 c_i=|U_i|,\quad m_i=|X_i|,\quad e_i,f_i
   =\text{source and request event support masses}.
$$
Define
$$
 b_i=\max\left\{
   \frac{m_i}{2w(e_i+f_i)},\quad
   1-\operatorname*{ess\,sup}_{u<s<v}\nu_i(s)
   \right\}.
$$
Here $\nu_i$ is the conditional original mass fraction at rank $s$
with its same-side endpoint in $U_i$. Thus $0\le b_i\le1$.
For $0\le\lambda_i\le\lambda_*<1/2$ put
$$
 A=1+3\lambda_*,\qquad
 P=\sum_i[\lambda_i b_i m_i-C_0 E(\lambda_i,c_i)]
$$
using [H61 (7)](PRESSURE12.md) and $C\le C_0\le3/32$. We may
choose $\lambda_i=0$ on any cluster. The sum is absolutely
convergent since the fees are bounded by a constant times $c_i^2$.

## A robust inequality

For every $0<\delta<w$ and $\theta>0$,
$$
 \boxed{
   L+\delta D+AS\theta+
   \left(1+\frac{2wA}{\theta\delta}\right)M_\delta\ge P .
 }                                                             \tag{16}
$$
This is an alternative to H59 (1). No copies of the diagonal
capacity should be added across these two bounds.

**Proof.** Use the common threshold construction in H59 §§2–3,
denoting the first and second marks by $U,V$. Restore all
lowerings at marked vertices, of total restored volume at most
$2w|V|/(\theta\delta)$. Let $r_i$ be the restored volume in
cluster $i$. In each color trial H59 discards certain originals.
Split its discarded set by the endpoint on the source side, giving
$G_i$ when that endpoint lies in $U_i$. Set
$$
 d_i=r_i+S|G_i|,\qquad
 \sum_i d_i\le 2w|V|/(\theta\delta)+S\theta .                 \tag{17}
$$
Indeed a restored row-side event has both endpoints in its one
row cluster. Only a window original with row endpoint there can
become unprotected when that cluster alone lowers. The column
version is identical. Hence each cluster trial need forget only
its own $G_i$. Within a side these sets are disjoint. Over the
two sides the upper quantile bound already charges both sets,
including their intersection with multiplicity two if necessary,
for a total mass at most $\theta$.

Call the surviving top intervals $X_i^*$ and their minimal
requests from retained originals $Y_i^*$. These sets decrease
from their original versions. Define $Q_i^*$ by the formula
of (10) using $X_i^*,Y_i^*$ and the **original** $\nu_i$,
before forgetting any comparisons. The changed price test
$1+\lambda_i(k_{U_i}-2)$ formally gains
$$
      m_i-r_i-|Y_i^*|+\lambda_i Q_i^* .
$$
When we forget suffix successes on $G_i$ the price trial
becomes a guaranteed comparison. The extra cost is at most
$(1+\lambda_i)S|G_i|$ since each such original has just one
label in $U_i$. Consequently (7) gives
$$
 |Y_i^*|-m_i\ge \lambda_i Q_i^*-C_0 E(\lambda_i,c_i)
                              -(1+\lambda_i)d_i .              \tag{18}
$$

One cannot simply use $Q_i$ in place of $Q_i^*$. A small
restoration could suppress many requests. We claim instead
$$
                    Q_i^*\ge b_i(m_i-2d_i).                  \tag{19}
$$
For the second term in $b_i$, use
$|Y_i^*|\ge m_i-d_i$ by comparison without tilt. For the
first term use the **remaining** ordinary matching between
$X_i^*$ and $Y_i^*$ with only retained deadline conflicts.
Its supremum is at least $(m_i-d_i)_+$. Indeed every
measurable source subset can be top-expanded and compensated
on its retained neighbors. Forgetting $G_i$ costs at most
$S|G_i|$ and suffices by the endpoint assignment above. Any
larger Hall deficiency would therefore improve the old score
at fixed prefix, contradicting attainment. Use
[H52 (1)](../round-10/EXCHANGE10.md). For a retained
conflict the time-interval argument of (13) still applies,
using old feasibility and the essential supremum over
**retained** deadlines in $Y_i^*$. The event supports have
masses at most $e_i,f_i$. Thus
$$
 Q_i^*\ge\int_u^v\min(X_i^*(s),Y_i^*(s))\,ds
     \ge\frac{(m_i-d_i)_+^2}{2w(e_i+f_i)}
     \ge\frac{m_i(m_i-2d_i)}{2w(e_i+f_i)} .
$$
This proves (19), including when its right side is negative.

Substitute (19) in (18). The coefficient of $d_i$ is at most
$1+\lambda_i+2\lambda_i b_i\le A$. The requests of different
clusters of the same color remain disjoint by their common
contact. The overlap **between** the two colors is at most
$|U|+\delta D$ by H59 (6). Hence
$$
 \sum_i |Y_i^*|\le x+L+|U|+\delta D.
$$
Sum the trial inequalities, apply (17), and average the shared
cover threshold as in H59 (4). This gives (16). The ordinary
matchings used inside (19) enter solely as bounds on rank
occupation in alternate trials. They require no further
allocation of the physical diagonal budget.

## Linear loss or a cubic packing requirement

Call a cluster qualifying if
$$
                 m_i\ge .004 c_i^2,\qquad b_i\ge .12 .
$$
This includes (14) for $w\le.0328$. It also covers any width
if the rank fraction is a.e. at most $.88$ and the same volume
condition holds. Let $x_0>0$ be total qualifying volume.
Take $\lambda_i=1/2500$ on these clusters and zero otherwise.
With $\lambda_*=1/2500$, $A=1+3/2500$, $\alpha=1/40000$ we get
$$
 P>\alpha x_0
$$
by $E(\lambda_*,c_i)\le c_i^2 E(\lambda_*,1)$ and
$.12\lambda_*-(3/32)E(\lambda_*,1)/.004>\alpha$.
Choose
$$
             \delta=\frac{\alpha x_0}{4D},\qquad
             \theta=\frac{\alpha x_0}{4AS} .
$$
Here $0<\delta<w$ since $0<x_0\le wD$. Then
$$
 L\le\alpha x_0/4\quad\Longrightarrow\quad
 M_\delta>
 \frac{(\alpha x_0)^3}{4[(\alpha x_0)^2+32w A^2 S D]}
 > (\alpha x_0)^3.                                            \tag{20}
$$
For the final strict comparison use $x_0\le1/64$. For $w\le1/32$
use $wD\le1/128$ and $S\le1/2$. For larger $w$ use
$wD\le1/64$ and $S\le 1/2-w<15/32$. Both denominator bounds
are below one by the [rational checks](pressure12.py).

In particular a certified $M_\delta\le(\alpha x_0)^3$ forces
the strict time loss $L>x_0/160000$. The conclusion is
conditional on the measured clusters and on a true capacity
upper. It does not require finding a matching which attains
the supremum, nor does it infer a small supremum from a failed
search. The [exact-trigger control](COLLISION12.md) still
prevents replacing the enlarged H59 relation by just the
actual triggering pairs.

## A fixed time gap and a linear packing requirement

There is a stronger estimate when the lowering endpoints themselves
are concentrated. Let $A_+$ be the vertices of $A$ with positive
incident volume of lowered slots, $B_+$ its transpose, and
$z=|A_+|+|B_+|$. By Fubini, a.e. lowered pair has both endpoints
in these sets. Then (16) has the following variant for the
**same** common capacity:
$$
 L+\delta z^2/4+ASz\theta+
     \left(1+\frac{2wAz}{\theta\delta}\right)M_\delta\ge P .   \tag{21}
$$

Indeed a crossing hole $kj$ requested by both colors has
$k\in A_+$ and $j\in B_+$ up to null fibers. Thus the top-slot
allowance in H59 (6) is at most $\delta |A_+||B_+|$.
In the row trial discard an original $ij$ in H59's upper
quantile only if $j\in B_+$. In the column trial discard
$k\ell$ in the corresponding quantile only if $k\in A_+$.
The proof of H59 (6) needs those exclusions only at common
requests, so the same replacement by all qualifying neighbors
works. Originals outside those quantiles remain protected as
before. The two trial charges now sum to at most $z\theta$ in
original mass. Keep the mark rule itself unchanged. Each marked
row touches lowering pairs of mass at most $|A_+|$, and each
marked column at most $|B_+|$. This bounds the restored volume
by $2wz|V|/(\theta\delta)$. Reusing (17)–(19) with these three
bounds proves (21).

Take the same qualifying volume $x_0>0$ and suppose $z^2\le K x_0$
for a specified $K\ge1$. Test the **fixed** separation parameter
$\delta=\alpha/K$, and take $\theta=\alpha x_0/(4ASz)$.
Since $x_0\le x\le w z^2/2$, one has $0<\delta<w$.
Equation (21) gives
$$
 \boxed{L\le x_0/160000\quad\Longrightarrow\quad
 M_{\alpha/K}>
 \frac{\alpha^3 x_0}{4(\alpha^2+8w A^2 S K^2)}
 >\frac{\alpha^3 x_0}{4K^2}.}                                 \tag{22}
$$
Here the two scalar costs are at most $\alpha x_0/4$ each.
The last comparison follows from $wS\le h(1/2-h)\le1/16$
and $\alpha^2+A^2/2<1$. This is a direct test on the relation
at the stated parameter. The two time bands defining relations
at different parameters need not be nested.

In particular, if **all** source volume lies in $N$ qualifying
clusters in total, then
$z^2\le N\sum_i c_i^2\le250 N x$. A move of loss at most
$x/160000$ forces a joint physical packing of mass greater
than $x/(16\cdot 10^{18}N^2)$ at $\delta=10^{-7}/N$.
The two slots must be separated by more than $\delta/2$.
The constant is small, but for bounded $N$ both the fractional
packing requirement and the time gap are independent of $x$.
A positive lower bound on the supremum with a strict inequality
here gives packings above the stated threshold by approximation.

## Linear requirement with all six pair budgets

The same localization strengthens [H60](SIX12.md). Use its
six-resource capacity $P_\delta$, distinct from the scalar $P$ above.
Let
$$
 H_z=\max\left(2A,\ 1+\frac{4wAz}{\theta\delta},\
                  \frac{2w A}{\delta}+\frac{8wz}{\theta\delta}\right).
$$
Then for the active endpoint mass $z$ in (21),
$$
 L+\delta(1+A)z^2/4+ASz\theta+6H_zP_\delta\ge P.             \tag{23}
$$

Use the six-resource cover of H60 with marked volumes $c_H,c_I,c_G$
there. In each of the two colors assign the marked originals to
clusters by their endpoint of that color. After removing the marked
originals take upper quantiles as for (21), still testing all
remaining incident window originals at an active opposite vertex.
Thus the total charge for discarded originals in (17) is bounded
by $2c_G+Sz\theta$. Each marked row is incident to lowered pairs
of mass at most $|A_+|$ and each marked column at most $|B_+|$.
Also the source event support has mass at most $z^2/2$. Thus H60's
total restored volume is at most
$$
  \frac{4wz c_H}{\theta\delta}+\frac{2w c_I}{\delta}
                 +\delta z^2/4 .
$$
This includes the final partial restoration at the lower ends
of the source intervals. Each surviving interval is still a top
interval. As in (21), every common request uses active endpoints on
both sides. H60's bound for the overlap of the restored requests
therefore becomes
$$
                  \delta z^2/4+c_H+\frac{8wz c_I}{\theta\delta}.
$$
Indeed an endpoint with incident marked internal volume at least
$\theta\delta/4$ touches common slots of volume at most $wz$.
Outside these allowances the H60 replacement still works. Its
later trigger has an active opposite vertex by the common request,
so the quantile test there was enforced. The replacement neighbor
need not itself be active. Apply (18)–(19) with the new trials and
use $c_H+c_I+c_G\le6P_\delta$ to obtain (23).

Under $z^2\le Kx_0$ with $x_0>0$ and $K\ge1$, put
$$
 \delta=\frac{\alpha}{(1+A)K},\qquad
 \theta=\frac{\alpha x_0}{4ASz}.
$$
As before $0<\delta<w$. The two additive allowances cost at most
$\alpha x_0/2$ together. Since $wS\le1/16$, $w\le1/4$,
$$
 \frac{\alpha^2 H_z}{K^2}
 \le\max\{2A\alpha^2,\ \alpha^2+A^2(1+A),\
                 A(1+A)(2+\alpha/2)\}<5.
$$
We conclude
$$
 \boxed{ L\le x_0/160000\quad\Longrightarrow\quad
 P_{\alpha/((1+A)K)}>\frac{\alpha^3 x_0}{120K^2}. }           \tag{24}
$$
In the $N$-cluster example after (22) this gives six-resource mass
greater than $x/(480\cdot10^{18} N^2)$ at gap parameter
$1/(20012000 N)$. This is a lower input to
[H60's guarded comparison](BRIDGE12.md) at the same parameter.
Use a single packing in that comparison. Equations (22) and (24)
are separate tests.
