# H60. A comparison with the guarded matching on the same order

This is a **necessary test at unrestricted attainment**. It works
with nonbipartite prefixes on a crossed window, including the
last .0328 ranks under the [H36 hypotheses](../round-7/ODD7.md).
One can also use the entire rank interval for a proper cut.
Nothing in this argument infers a profitable deviation from
a small *found* matching.

## 1. A four-slot conflict cycle

Use [the six-pair packing](SIX12.md) of mass $q$ at lag $\delta$.
The letter $q$ denotes transported mass in this note only.
For each tuple the four slots are
$$
 e_1=(ki,y),\quad e_2=(j\ell,z),\qquad
 b_1=(kj,t),\quad b_2=(i\ell,s).
$$
They lie strictly below both original deadlines. Every $e_i$
conflicts with every $b_j$. The straight pairing uses original
$ij$ through two different labels. The other pairing uses
original $k\ell$ through two different labels. All four
projections onto incident slots are absolutely continuous against
the corresponding triple and slot-time law, by Fubini. Each pair
with a slot below a floor is treated by that floor instead of an
above-floor conflict.

Let $N_\delta$ be the supremal mass for the diagonal-only problem
[H59](DIAGONALS12.md) with the **extra** restriction
$p'_{j\ell}<\beta$ on the chosen replacement itself. Thus both
internal events must actually trigger the common request.
Keep the joint diagonal capacity. For every packed tuple the
old price pays both $e$ slots, and the new price pays both $b$
slots. At least $q-N_\delta$ mass, if positive, also pays $e_2$
on the **new** order. Indeed the tuples where $e_2$ is unpaid
there satisfy $p'_{j\ell}\le z<\beta$ and project to a feasible
restricted diagonal packing. Therefore on the two orders together
the integrated number of paid incidences is at least
$$
                      4q+(q-N_\delta)_+.                     \tag{3}
$$
An old payment at $b_2$ is additional if present. We did not
require it. The orientation and the leg $e_2$ can vary with
each tuple. The common sum of the four marginal densities is
bounded by one, so the count does not spend any slot twice
on a single order.

## 2. Reserving the matching

Use a **single** assignment of monochromatic deadlines for
[H54](../round-11/DUAL11.md) valid for both $p,p'$.
Such a choice exists. Below the window all changed legs still
reach the original deadline, and above it only unchanged legs
could have protected it. Monochromatic originals inside the
window have zero mass. Assign any common eligible leg measurably.
Use the original full ranks, floors $l$, and all crossed conflicts
above them. Lowering a price does not remove a constraint.

Take $0\le\psi\le1$, $c=\int\psi$, $|\lambda|<1/2$ and
$d=1+\lambda(4c-2)>0$. Let $T_\lambda$ be the H54 (4) total
before prices and floors. Write $\omega(e,t)$ for the
nonnegative price rate there,
$1+\lambda(\psi_e+\nu(t)-2)$ with $\psi_e$ the sum on the
two event endpoints and $\nu$ the conditional mean sum on
the two original endpoints. This is bounded below by
$\omega_-=1-2|\lambda|$. Let $z_*$ be the sum of all four
projected slot densities from the packing, extended by zero.
Define
$$
 \begin{split}
 B&=\int \omega z_*,\qquad b=\omega(1-z_*),\\
 R(b)&=\int_E\int_0^{l_e} b(e,t)\,dt\,de+\mathcal M(b),
 \end{split}
$$
where $\mathcal M$ is the H54 matching above the same floors,
with residual capacities $b$. This is a price lower bound for
**each** order from just the remaining slots. It can be replaced
by any verified lower, including any feasible matching with these
marginals. If an earlier matching is available, trim it to $b$
or certify disjoint supports. Its full value cannot be added
after charging all the rectangles.

The guaranteed tilted score at the old order is $d C$ by
stationarity. On the new one it is $d C-L+\lambda\Xi$, where
$\Xi=\int(k_\psi-2)\,dJ$ for the changed credits.
With $K=[2+(4c-2)^2]C_0$ and $C\le C_0\le3/32$,
[H61 (4)](PRESSURE12.md) gives $|\Xi|\le\sqrt{K L}$.
The old and new price costs sum to
$2(T_\lambda-d C)+L-\lambda\Xi$. By (3) on the reserved
slots and by the residual bound on their complement this yields
$$
 \boxed{
 L+|\lambda|\sqrt{K L}\ \ge\
 2(d C+R(b)-T_\lambda)+B+\omega_- (q-N_\delta)_+ .
 }                                                            \tag{4}
$$
In particular $C$ on the right may be replaced by the strict
[lower benchmark](../../e6-final/BENCHMARK.md)
$B_-=.04372729422144104836$, making the inequality strict.
If the resulting right side has certified lower $\Lambda\ge0$,
$$
 L>\left[\frac{\sqrt{\lambda^2 K+4\Lambda}
                         -|\lambda|\sqrt K}{2}\right]^2 .
$$
This is a new test with a controlled charge for a common contact,
including the case of an opposite hole raised in the switch.

For **any** feasible price, even one different from both trials,
the packed $2$ by $2$ conflicts force a cover of each four-slot
cycle. Thus H54's full minimum at rate $\omega$ is at least
$$
 R(b)+\int \min(\omega(e_1)+\omega(e_2),
                \omega(b_1)+\omega(b_2))\,d\pi ,              \tag{5}
$$
where $\pi$ is the packed measure. Here a slot notation in
$\omega$ includes its time. An unpaid internal slot would force
both crossing slots. Formula (5) also follows from the signed
dual since the rate is nonnegative. Formula (4) uses the
specific **complementary** roles on the two orders, including
the possible fifth incidence. These are alternative estimates.

## 3. A criterion before constructing a packing

For the unit rate write $T=h(1-h)/2$. Suppose a known collection
of slots $\mathcal S$ contains the four roles of a.e. permitted
tuple. This may be obtained from the chosen window, ranks and
trial. Let $R_0$ be a certified floor-plus-matching lower on
its complement, with zero capacity on $\mathcal S$. Suppose
$N_\delta\le N_0$ is certified, for instance by the projection
area of possible exact opposite holes times their eligible
rank widths. Define
$$
 A=\kappa(m^2+n^2)-\delta(D+A_0 E_X/2)-A_0 S\theta,\qquad
 q_0(\ell)=(A-\ell)_+/(6H),
$$
using [H60 (1)](SIX12.md). If $L\le \ell$, then
$P_\delta\ge q_0(\ell)$. Passing to a sequence of packings
approaching the supremum in (4) with $R(b)\ge R_0$ gives the
necessary condition
$$
 \ell>2(B_-+R_0-T)+4q_0(\ell)
                           +(q_0(\ell)-N_0)_+.                \tag{6}
$$
The strict sign persists because $C-B_->0$ is independent of
the approximating sequence. This test specializes to $\ell=0$
for neutrality. It can also use a certified direct packing
lower in place of $q_0$ by monotonicity. As an illustration of
the threshold, if $N_0\le q_0/4$ and
$T-B_--R_0\le(9/4)q_0$ for $q_0=q_0(0)>0$, equality of the
two orders is impossible. The two-slot cost $2q_0$ alone would
not cover that outer endpoint. This arithmetic comparison is
conditional, without an assertion of a realized extremizer.

## 4. Windows, time and limitations

The lag in [H60](SIX12.md) refers to actual rank comparisons, and
to old suffix mass time by the inverse modulus. The loss $L$ is
the **integrated change of guaranteed comparisons**. The new
chronology might earn additional credit. At neutrality equality
of the guarantee and unrestricted optimum forces attainment on
the new order too. A positive price loss alone gives no upper
bound on the true score of another order.

For finitely many disjoint rank windows with a common cut,
disjoint assignments of endpoint events and the same original
ranking, the changes can be performed simultaneously. At a
deadline in one window, legs changed strictly earlier remain
below it, and legs changed later remain above it. Thus the
window's test is unaffected. At other deadlines eligibility
does not change. Slot times and event changes are disjoint,
and original allocations lie in disjoint windows. Each event changes in at most one window. With a single common
guard map as in §2 and a single common tilt one may use
(4) with total $L$, the summed reserved densities, and the sum
of the separate excesses $(q_i-N_{0,i})_+$, but just **one**
residual matching and **one** derivative bound. Different
colorings do not automatically share such a guard.

The raw shortfall in [H52 §4](../round-10/EXCHANGE10.md) is
still automatic at a hypothetical benchmark competitor.
Equations (4)–(6) instead require actual disjoint payment,
or a certified upper on exact-trigger capacity. We have no
universal lower on $R_0$ sufficient to meet (6), and positive
rectangle volume alone does not give one. [Checks](bridge12.py)
test the slot bookkeeping and a failure of double subtraction.
