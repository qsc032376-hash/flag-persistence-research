# H31. A local balance law for conditional death and contact measures

This is a necessary condition for a global maximum. It prices
events by the derivative of the **whole** death curve but matches
them at each root. The result applies to mixed continuous and
atomic incident times. In particular the proof does not infer
absolute continuity of the aggregate death curve from continuity,
a window inequality or a lower bound anchored at zero.

## Statement

Use the [root test](ZERO_DEFECT.md), especially (1)–(3) and §7.
Write $\gamma$ for the Stieltjes measure of $d$ on $[0,S]$.
It is atomless. Extend $d$ constantly outside the clock.
Take a Lebesgue decomposition
$$
               \gamma=\rho(t)\,dt+\gamma_s,\qquad
               \gamma_s([0,S]\setminus N)=0,\quad |N|=0 .
$$
Use a Borel carrier $N$, setting $\rho=0$ there and on any
exceptional null set for differentiation. This does not alter
$\rho\,dt$. Let $\mu_x,\nu_x$ be the death and contact measures,
of temporal marginals $\int\mu_x\,dx=2\gamma$ and
$\int\nu_x\,dx=2\,dt$. Almost every root satisfies
$\nu_x(N)=0$ and $\int\rho\,d\nu_x<\infty$.

Fix such a root $x$ with its actual original neighbors $A$,
complement $B$, incident deadlines $D(v)$ on $A$ and contact
times $b(w)$ on $B$, using contact time zero on $A$ as well.
On $B$ take any protection floor $l\le b$ obtained by the old
original assignment in §7 of the root test. For $v\in A$ put
$$
 F^*(v)=\operatorname{ess\,inf}_{w:\, b(w)<D(v)} b_{vw},
$$
using $S$ on empty fibers. This includes earlier suffix contacts
as well as all original contacts when $D(v)>0$. In particular
$D\le F^*$ almost everywhere by the triple inequality. The use
of all **strictly earlier** contacts in this definition is important.

Let $\nu_x^\circ$ be the pushforward of the contacts $b>l$,
and $\mu_x^\circ$ the pushforward of the spokes $D<F^*$,
with the same masses as before restriction. For almost every $x$
the following two inequalities of **measures** hold simultaneously:
$$
 \boxed{\qquad
   \rho\,\nu_x^\circ\ \le\ \mu_x,\qquad
   \mu_x^\circ|_{N^c}\ \le\ \rho\,\nu_x .
 \qquad}                                                       \tag{1}
$$
For the first one the null exceptional set of roots does not
depend on the choice of protection assignment. In general the two
restricted measures refer to different populations. Equality between
the two full incident measures after pricing is not asserted.

At a time atom $\tau\notin N$ write $a,c$ for the masses of dying
spokes and new contacts, $a^\circ,c^\circ$ for the restricted
masses. Then $\rho(\tau)c^\circ\le a$ and
$a^\circ\le\rho(\tau)c$. If both restrictions include the entire
atom, $a=\rho(\tau)c$. This is in addition to the proportional
expansion theorem in [§3](ZERO_DEFECT.md). A contact atom at an
exceptional differentiation time need not be analyzed separately,
since for almost every root there are no such contacts.

## Simultaneous tests of arbitrary subsets

For a set $Z\subseteq B$ define $U_\epsilon(Z)$ to be the spokes
$v\in A$ with a positive measure of $w\in Z$ such that
$$
       D(v)\le b(w)<D(v)+\epsilon,\qquad b_{vw}<D(v).
$$
For $Y\subseteq A$ let $V_\epsilon(Y)$ be the contacts $w\in B$
with a positive measure of $v\in Y$ such that
$$
       D(v)\le b(w)<D(v)+\epsilon,\qquad b_{vw}<D(v)+\epsilon.
$$
Write $U_0,V_0$ for intersections over $\epsilon=1/n$,
not for substitution of zero into these strict inequalities.
These sets are measurable by integration. The stronger statement is
$$
 \begin{aligned}
 \int_Z \rho(b(w))\,dw&\le |U_0(Z)|
       &&(Z\subseteq\{b>l\}\text{ in }B),\\
 |Y|&\le \int_{V_0(Y)}\rho(b(w))\,dw
       &&(Y\subseteq\{D<F^*,\ D\notin N\}\text{ in }A).
 \end{aligned}                                                \tag{2}
$$
For example, if $Z$ has times in a compact set, the times of all
spokes in $U_0(Z)$ lie in that compact set. The same reasoning
applies to $Y$ and $V_0(Y)$. Restricting to compact time sets in
(2) and using inner regularity proves (1).

A union of several demands uses a union of available slots. For
finite partitions there are fractional matchings in each direction,
separately. In the first line allow a pair of cells if for every
$\epsilon>0$ the defining relation for $U_\epsilon$ has positive
product mass in their product. For any fixed union of demand cells,
the supply cells with no such adjacency contribute zero to the
right side, since the partitions are finite and the relations
nested. The usual weighted Hall criterion applies. Use the
corresponding relation for $V_\epsilon$ in the second line. This
does not add the prices paid by the two different perturbations.

## Proof of the first line

First suppose $b-l\ge\eta>0$ on $Z$. Advance all its contacts
by $\epsilon<\eta$. This keeps every old deadline protected by its
assigned endpoint. Use the earliest forced deadline when a spoke
must be shortened, keeping all other deadlines. A shortening can
only occur on $U_\epsilon(Z)$, by old feasibility. Its amount is
at most $\epsilon$ since each witness time decreased by at most
that much. Root optimality now gives
$$
  \int_Z\frac{d(b(w))-d(b(w)-\epsilon)}{\epsilon}\,dw
                 \le |U_\epsilon(Z)|.
$$
At almost every root Lebesgue differentiation applies at almost
every contact time, by the marginal of $\nu_x$. Fatou's lemma
gives the first line of (2). Exhaust $Z$ by the sets with
$b-l\ge1/n$, using monotonicity of $U_0$. No common time mesh
or independence of incident contacts is needed.

## Proof of the second line, including singular death measure

First suppose $F^*-D\ge\eta$ on $Y$. Increase all its deadlines
by $\epsilon<\eta$ and delay contacts according to
[the simultaneous delay formula](ZERO_DEFECT.md). A forced delay
can only come from $b(w)\ge D(v)$. Indeed if $b(w)<D(v)$, the
definition of $F^*$ gives $b_{vw}\ge D(v)+\eta$ almost everywhere
on these pairs. Consequently the contact delay is at most
$\epsilon$, and it can occur only on $V_\epsilon(Y)$. Hence
$$
 |Y|\le \int_{V_\epsilon(Y)}
                \frac{d(b(w)+\epsilon)-d(b(w))}{\epsilon}\,dw . \tag{3}
$$
A pointwise derivative alone does not bound this upper price.

Extend $\rho$ by zero off the clock. Its right interval averages
converge to $\rho$ in $L^1(dt)$ by continuity of translations.
By the contact marginal choose a common subsequence
$\epsilon_j\downarrow0$ so these averages converge to $\rho$
in $L^1(\nu_x)$ for almost every root. For instance make the
unconditional $L^1$ errors summable. The absolutely continuous
part in (3) then converges to $\int_{V_0(Y)}\rho(b(w))\,dw$
for every $Y$ at each such root, by nesting and integrability.

Choose compact $K_n\subset N$ with
$\gamma_s(N\setminus K_n)\le2^{-n}$. For each $n$ set
$$
 g_n(x)=\liminf_j \int
   \frac{\gamma_s((t,t+\epsilon_j]\setminus K_n)}{\epsilon_j}
                  \,d\nu_x(t).
$$
By Fatou, Tonelli and the marginal of $\nu_x$,
$\int g_n\,dx\le2^{1-n}$. Thus $g_n(x)\to0$ almost everywhere.
For any fixed $n$, first restrict the tested $Y$ further to times
with $\operatorname{dist}(D,K_n)\ge\eta$. When $2\epsilon_j<\eta$
every price interval in (3) misses $K_n$. Taking the lower limit of
the right side gives the second line of (2) with added error
$g_n(x)$, since the absolutely continuous contribution converges.
For this $n$ let $\eta\downarrow0$, exhausting any permissible $Y$,
as its times lie outside $N$. Bounding every $V_0$ by the one for
the entire $Y$ suffices. Finally take $n\to\infty$. All exceptional
sets of roots used in the proof came from marginal or unconditional
bounds and are independent of the subset being tested. This proves
(2).

## A consequence for early contacts

Write $P_x(t)=\mu_x((t,S])$. In the notation of
[the individual cutoff test](RECONSTRUCTION.md), a positive-edit
maximizer requires
$$
     0<\frac{J(s)^2}{2hS}\le I
         =\int\int P_x(t)\,d\nu_x(t)\,dx .
$$
Take a jointly measurable choice of assignment, for example orient
toward the later contact with a measurable tie break. Define
$\zeta_x=\nu_x^\circ|_{\{\rho>0\}}$ and
$\omega_x=\min(\zeta_x,1_{\{\rho>0\}}\mu_x/\rho)$, the common
part of the two measures (minimum of densities with respect to
their sum on each region $\rho\ge1/n$). Equation (1) implies
$\zeta_x=\omega_x$. In particular
$$
 \frac{J(s)^2}{2hS}
 \le\int\!\!\int P_x\,d(\nu_x-\zeta_x)\,dx+
        \int\!\!\int P_x\,d\omega_x\,dx .                     \tag{4}
$$
The common part is measurable by differentiation on generating
time partitions on each finite region. One can upper bound it
before asserting optimality of a proposed history. For example,
if almost all early contacts have $b>l,\rho(b)>0$, and the
restrictions of $\nu_x$ and $\mu_x$ to $[0,T_x)$ are mutually
singular at almost every root, both terms vanish. Such a history
cannot maximize at positive edit. This is conditional. The estimate
does not force the assignment floors to be slack on early contacts
or rule out overlapping incident profiles. Those are real
alternatives left in the zero-defect problem.

### Check on the complete biclique

In a nested clique schedule on a complete biclique of side masses
$a,b$, let $u,v$ be the two activated masses. At a typical
activation on side $a$ with both sides unfinished, the root contact
atom has mass $u$ and the death atom has mass $b-v$. The contacts
there are with earlier vertices on the same side, whose own old
deadlines end strictly earlier. The dying spokes go to later
vertices on the opposite side. An earlier contact strictly before
that root time must be an original, so each such later vertex has
$F^*$ at least its own later activation. Thus both restrictions
at the atom are full. The balance requires $\rho=(b-v)/u$.
At simultaneous motion of both sides it also requires
$\rho=(a-u)/v$, or $u(a-u)=v(b-v)$. These are exactly the merge
conditions on the simultaneous decreasing pieces of
[the optimum schedule](../../BIPARTITE_OPTIMUM.md). Indeed where
both move at positive rates their priorities in (3) of that
reference agree, and the prefix plateaux are served one at a time.
Differentiating $d=ab-(a-u)(b-v)$ with respect to
$t=(u^2+v^2)/2$ gives the asserted ratio there, and also gives
the appropriate single ratio when just one side moves. This is a
consistency check, without any new global attainment assumption.

## A joint comparison moving actual events, without a root assignment

There is also a balance law on **unordered events** at any optimal
suffix of a fixed binary prefix. This result does not assume global
maximality of the prefix. Keep the same notation, with atomless
$\gamma$ guaranteed by the [window comparison](../round-5/ZERO_DEFECT.md).
Write $dg$ and $de$ for unordered original and suffix mass.

Let $R$ be a measurable family of suffix events. For an original
$g=ij$ write $D=D_g$. Define $C_\epsilon(R)$ by requiring a positive
measure of witnesses $k$ for which each of $ik,jk$ satisfies the
following test, with at least one birth $\ge D$:
$$
      b<D\qquad\text{or}\qquad
      \big(\text{pair in }R,\ D\le b<D+\epsilon\big).
$$
Set $C_0(R)=\bigcap_n C_{1/n}(R)$. This includes simultaneous
obstructions. In particular witnesses need not attain their
essential infima and can vary with $n$.

For every Borel set $I$ of times,
$$
 \boxed{\quad
 \int_{e\in R,\ b_e\in I}\rho(b_e)\,de
 \ \le\
 |\{g\in C_0(R):D_g\in I\setminus N\}|.
 \quad}                                                       \tag{5}
$$
No single-death or contact density at a chosen root is used here.
The contact sensitivity of a whole union of event families is
priced against its **own** possible deaths. The union test respects
overlap and also permits new two-leg obstructions.

**Proof.** First consider $I$ compact and disjoint from $N$.
Advance the events $R'$ in $R$ with times in $I$ by $\epsilon$,
leaving all other priorities unchanged, then sort. Negative
priorities, if present, are still served after the prefix.
The new priority measure is atomless, with density bounded by two.
Every deadline can decrease by at most $\epsilon$. A strict
decrease requires membership in $C_\epsilon(R')$ by Fubini and
the old witness inequality. In particular $D$ must be within
$\epsilon$ of $I$. For a deterministic lower comparison one can
therefore protect the old deadlines, decreased by $\epsilon$ on
that set alone.

Before paying for possible reductions of the deadlines, the total
gain is exactly
$\int_{R'}[d(b)-d(b-\epsilon)]\,de$. The cost on each affected
original is bounded above by the new event mass in $[D-\epsilon,D)$.
Let $B'$ be the time distribution of $R'$ under the **old**
priorities. That cost is at most
$$
     \epsilon-B'([D-\epsilon,D))+B'([D,D+\epsilon)).
$$
Indeed all events in $R'$ are translated by the same amount. The
formula is valid as an upper bound also at the initial endpoint.
It does not assume the moved events see unchanged density in
a window. The cost divided by $\epsilon$ is at most two and tends
to one at Lebesgue-almost every $D$, since $B'\le dt$.
The indicator of possible loss tends to zero at every $D\notin I$.
In particular no singular mass remains in this limit, because
$I\cap N$ is empty. Dominated convergence bounds the limiting
normalized price by the right side of (5), using
$C_0(R')\subseteq C_0(R)$. By Fatou and absolute continuity of
$B'$, the lower limit of the normalized gain is at least the left
side. Optimality proves the comparison for this compact $I$.
The left measure has no mass on $N$. Inner regularity gives (5)
for every Borel set by testing compact subsets of $I\setminus N$.
The trial history is one legal chronology, with no changes of
witnesses or neighbors in computing its priorities.

### An exact obstruction for two-sided contacts on a proper split

On a proper bipartition take $R_1$ to be the internal events,
$R_2$ the crossing holes. A third vertex of an original sees
one pair of each kind of position. Consequently $C_0(R_i)$
requires an arbitrarily close blocker of kind $i$ with the
other witness pair **strictly earlier** than $D$. Write $Z_0$
for the originals in neither of the two sets and $Z_2$ for
the originals in both. A death in $Z_0$ must be realized at its
infimum by two births approaching together from at or above $D$.
Indeed for sufficiently small windows a strictly earlier leg is
impossible, while the definition of $D$ gives a positive measure
of witnesses inside each window.

Summing (5) for the two kinds uses all event mass once and gives
$$
 |\{g\in Z_0:D_g\in I\setminus N\}|
       \le |\{g\in Z_2:D_g\in I\setminus N\}|                 \tag{6}
$$
for every Borel $I$. This follows since the total demand on the
left of the two tests is $\int_I\rho\,dt$, exactly the death
mass in $I\setminus N$. Hence a positive simultaneous-only
population must be offset by a population admitting **both**
kinds of single-leg obstruction in the same time region on the
absolutely continuous part. This conclusion permits a death to
admit several witnesses. The right side is precisely the excess
multiplicity from summing these two alternative perturbations.
No multiplicity is silently identified with a distinct death.

More generally let $R$ have the property that almost no triangle
of positions around an original has both other pairs in $R$.
For a finite partition $R=\bigsqcup R_i$, and each union of
cells, $C_0$ of the union is the union of their $C_0$ sets.
This holds by the single moved leg, finiteness, and nesting in
$\epsilon$. Thus (5) gives simultaneous fractional allocations
of the cell demands on any time region into original death mass
of unit capacity. Refine the latter by the Boolean cells of
$C_0(R_i)$ and apply finite max-flow min-cut. The two separate
allocations for the two colors of a proper split cannot in
general be superimposed. With a proper $k$-coloring, classify
events by the sum of endpoint colors modulo $k$. Each class has
the same single-leg property, so the analogous zero-count bound
charges excess multiplicity $j-1$ to an original in $j\ge1$
classes. For arbitrary binary inputs (5) still applies with the
two-leg definition of $C_\epsilon$.

This does not prove that $Z_0$ or $Z_2$ is null. It also leaves
the singular component of (6) untreated by this argument.
A separate [window comparison](SINGULAR_CLOCK.md) gives constraints
on the whole death law, with an explicit imbalance term. No assumption that
$d$ has a density everywhere was used.
