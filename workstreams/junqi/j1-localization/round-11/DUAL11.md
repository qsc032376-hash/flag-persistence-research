# H54. Signed matching on a single death order

The first result concerns **any fixed ranking**. The second tests
unrestricted attainment at that ranking. Neither requires an absolutely
continuous law of chronological deaths.

## 1. Full clock and guards

Use a standard atomless vertex presentation of a binary triangle-free
designation $W$ with unordered pair measure $di\,dj/2$. On a measurable
cut, originals of mass $h>0$ split as crossed $G$ and monochromatic $M$.
The remaining pairs are events $E$ of mass $S=1/2-h$. Fix a symmetric
rank $r$ pushing original measure to Lebesgue measure on $[0,h]$.
Event prices $p\in[0,h]$ extend by zero on originals. Feasibility means
$r_{ij}\le\max(p_{ik},p_{jk})$ for a.e. triple with $ij$ original. The
guarantee is
$$
 q_p=h^2/2+\int_{W\times E}1_{p_e<r_g}\,dg\,de .
$$
See [the rank theorem](../round-6/DEATH_RANK_DUAL.md). Sorting prices
protects this guarantee. It need not give equality on a trial. We use
only designated credits, including prefix credits.

For each $M$-triple assign the deadline to **one** event leg, measurably,
including the compulsory choice if only one is available. Such a leg
exists by triangle-freeness. The guard on each event is the essential
supremum of deadlines assigned to it, in both orientations. Combine
this by maximum with the essential supremum of $G$ deadlines forced by
an original other leg. Denote the resulting floor by $l_e$, with empty
suprema zero. All fiber operations use rational level tests. These are
full ranks, even on intervals containing only $M$. Every feasible price
belongs to at least one such system, by assigning a higher leg with
measurable ties. Conversely a price above the floors protecting the
remaining $G$ triples is feasible by Fubini. Thus a fixed guard may
restrict the optimizers. To range over all prices take the union over
assignments.

Use slots $(e,s)$ for $l_e<s<h$, of measure $de\,ds$. The conflict
measure $\xi$ is $di\,dj\,dk\,ds\,dt$ on
$$
 ij\in G,\quad e=ik\text{ internal event},\quad
 f=jk\text{ crossing event},\quad s,t<r_{ij}
$$
on the respective slots. There is a unique orientation as displayed.
Slot marginals have bounded densities by integration in the extra
label and rank. The two-slot law can be singular. For bounded
nonnegative capacities $w$ write $\mathcal M(w)$ for the supremal
mass of nonnegative densities against $\xi$ with both marginals
dominated by $w$ times slot measure. One budget per slot is shared
by all demands.

## 2. Exact signed price formula

Let $c_e(t)$ be any bounded jointly measurable real cost. Define
$$
 P_e(z)=\int_0^z c_e(t)\,dt,\qquad
 L_e(s)=\min_{s\le z\le h}P_e(z),\qquad w_e(s)=\partial_s L_e(s).
$$
Use the a.e. derivative, setting it to zero elsewhere. Then for
**this guard** and all remaining conflicts,
$$
 \boxed{\min_p\int_E P_e(p_e)\,de
      =\int_E L_e(l_e)\,de+\mathcal M(w).}                    \tag{1}
$$

Indeed $L$ is nondecreasing and Lipschitz with the same bound as
$P$, by moving a minimizer forward to the new left endpoint if
necessary. It is measurable by a countable dense search including
endpoints. The derivative is measurable via difference quotients.
At any feasible price one may separately raise each coordinate to
the first minimizer in its remaining closed interval. This is
measurable by comparing minima on closed subintervals cut off at
rational levels. Increases never violate a deadline. Thus minimizing
$P$ is equivalent to minimizing $L$.

For completeness, the weighted cover argument of [H51 §1](../round-10/MATCH10.md)
works unchanged with full ranks and these floors. On the two slot
spaces minimize the sum of the integrals of $w$ times functions in
$[0,1]$ whose sum across conflicts is at least one $\xi$-a.e. This
is weak-star compact optimization since all bounded nonnegative
integrated tests on $\xi$ push to $L^1$ slot densities. Rounding at
a shared uniform threshold and its complement yields a set cover
of minimum cost by averaging. To see duality, any cost level strictly
below the minimum already fails for finitely many tests by compactness.
Separate the compact convex cost/test image from the orthant of
cost at most that level and tests at least their targets. The cost
multiplier is positive since the tests are jointly feasible. With
it scaled to one, minimizing over the two function boxes gives a
nonnegative sum $z$ of test densities with
$$
 \int z\,d\xi-\int(z_1-w)_+-\int(z_2-w)_+
$$
strictly above the level, where $z_i$ are its slot marginals.
Scale down first at endpoint one and then at endpoint two by
$\min(1,w/z_i)$ on current positive marginals. The loss is at most
the two subtractions. Weak duality follows by integration.

**First gap.** A price above its floor pays a lower interval in
each fiber. Conversely keep from a set cover just the initial
interval up to the essential infimum of its complement, using $h$
if the complement is null. This is a subset modulo a null set.
If both resulting prices fall strictly below a common deadline on
positive triple mass, both old complements have positive length
below it, giving a positive uncovered product by Fubini. Hence the
prices work and cost cannot increase. This removes the monotonicity
restriction on nonnegative $w$ in the price equality of H51.
Integrating the derivative from the floors proves (1). This
argument proves attainment of prices, without assuming attainment
of the matching.

## 3. Exact compatibility of the two directions

Fix an old feasible $p$ respecting these guards. Color slots paid
when $s<p_e$ and unpaid otherwise. A proposal $X$ consists of paid
top intervals $(x_e,p_e)$ on **either or both** parities, with
$l_e\le x_e\le p_e$. Require
$$
               \xi(X_{\rm int},X_{\rm cross})=0.              \tag{2}
$$
Let $N(X)$ consist of unpaid slots with positive density of requests
from $X$, using both orientations of the conflict law. Set
$|X|_w=\int_X w$. Then
$$
 \int P_e(p_e)\,de-\min_{p'}\int P_e(p'_e)\,de
 =\int (P_e(p_e)-L_e(p_e))\,de
    +\sup_{X\text{ satisfying (2)}}(|X|_w-|N(X)|_w).          \tag{3}
$$

The fibers of $N(X)$ are bottom intervals above the old prices up
to the essential supremum of deadlines exceeding the new lower
endpoint on an incident genuinely lowered event, truncated below
by the old price. This follows by integrating the positive lengths
of source fibers below a deadline. No event is both lowered and
requested up to null sets. Otherwise a positive mass of requesting
triples sees the requested event with a nonempty lowering interval
entirely below its deadline, contradicting (2). Lower the proposed
events and raise the requested ones to those suprema. For each
newly unprotected deadline, the other event either already
protects it and still does so by (2), or is raised sufficiently.
Conversely the lowerings of any feasible change satisfy (2) and
its raises include $N(X)$ up to null sets. Apply nonnegativity of
$w$ to the change of $L$ costs and use §2 to obtain (3).

In particular two opposite directed improvements cannot generally
be added. Already with one unit deadline, two paid unit legs and no
unpaid leg, each single lowering saves one and the joint maximum
is one. The conflict in (2) accounts for that difference. The two
directed **matchings** in H52 can still be added on disjoint
marginals. In (1) and (3) monochromatic lengths are in the same
clock throughout, with no second charge for their lifts.

## 4. A common threshold with root information

Let $0\le\psi\le1$ be measurable, $m=4\int\psi-2$, and write
$k_\psi$ for the sum on the four labels. Tilt **every** credit
by $1+\lambda(k_\psi-2)$ for real $\lambda$. Define
$\psi_e=\psi_i+\psi_j$ and let $\nu(t)$ be the density of
$r_*(\psi_g\,dg)$ relative to rank Lebesgue measure, bounded by
two. For disjoint pairs write $c_e(t)=1+\lambda(\psi_e+\nu(t)-2)$.
Then the best tilted guarantee for this rank and guard is
$$
 U_\lambda=T_\lambda-\int L_e(l_e)\,de-\mathcal M(w),\qquad
 T_\lambda=\frac{h^2}2(1-2\lambda)+\lambda h\int_W\psi_g\,dg
                  +\int_E P_e(h)\,de.                        \tag{4}
$$
This tilt is applied to the protected indicators. With negative weights
it need not lower-bound the similarly weighted credit actually realized
by sorting. We use the signed functional only in the algebraic test.
The prefix term integrates over two originals with factor $1/2$.
On suffix credits this is disintegration in $r$ followed by (1).

**Joint obstruction.** If an unrestricted maximizing guarantee
$C$ uses this rank and guard then for every test
$$
       (1+m\lambda)C\ \le U_\lambda\ \le
       (1+m\lambda)C+3\lambda^2/4.                            \tag{5}
$$
Indeed bounded vertex density changes preserve the guarantee on
renormalization by sampling as in [H48](../round-9/SWAP9.md).
The derivative of the old homogeneous quartic is constant $4C$
by testing all bounded centered functions. Thus the old tilted
score is the left endpoint. For a new price let $J$ be its success
indicator minus the old one on $W\times E$, $\ell=-\int J$, and
$Z=\sup_U|\int(k_U-2)J|$ over vertex sets $U$. By
[H52 (3)](../round-10/EXCHANGE10.md) $\ell\ge Z^2/3$. This test
uses the same nonnegative old credit law at stationarity and
the density increase $1+(2Z/3)1_U$ on the positive part of the
summed root marginal of $J$. Layer cake on $\psi$ gives
$|\int(k_\psi-2)J|\le Z$. Hence the change of tilted score is
at most $-\ell+|\lambda|Z\le3\lambda^2/4$. This proves (5).

For example put $K_\lambda=T_\lambda-\int L_e(l_e)\,de$.
When $d=1+m\lambda>0$ and $B_-< C\le C_0$, a necessary interval is
$$
 K_\lambda-d C_0-3\lambda^2/4
 \le \mathcal M(w)<K_\lambda-d B_- .                          \tag{6}
$$
The same implications hold against a proposed stationary old
score with its own bounds. A matching **lower** certificate reaching
the right endpoint excludes that stationary signature. A true upper
below the left endpoint supplies a feasible better direction by
(1) and H52, or the old derivative itself already fails stationarity.
For $d\le0$ use (5) with the actual signs. A search producing little
matched mass has neither implication by itself.

This is a family of necessary tests. There is no assertion that
separate optimizing prices at different tilts yield one stationary
history. [The odd example](SHADOW11.md) uses a projection retaining a
single routed charge. The rational shortage at the optimal biclique
in [H52 §4](../round-10/EXCHANGE10.md) is unchanged. In particular
(6) does not invert the raw unweighted scoring threshold.
