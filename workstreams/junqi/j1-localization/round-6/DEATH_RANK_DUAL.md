# Optimizing all insertion times at fixed original death ranks

**H29, H30, M33, M35, M36, M40.** This theorem applies to binary
triangle-free prefixes on standard atomless spaces with pullbacks
allowed. On bipartite prefixes it eliminates the entire suffix
optimization at a fixed death ranking by one bipartite matching
problem. The matching uses pairs **and time**.

## 1. A rank formulation

Use unordered pair masses throughout. For originals $W$ of mass
$h>0$ let $E$ be their complement of mass $S=1/2-h$. A death ranking
$r:W\to[0,h]$ is symmetric measurable and pushes original mass
to Lebesgue measure. For each $r$ assign numbers $p:E\to[0,h]$
symmetrically and measurably, extended by zero on originals.
The constraints are
$$
 r_{ij}\le\max(p_{ik},p_{jk})
       \quad\text{for almost every triple with }ij\in W.       \tag{1}
$$
Write $K(r)=\inf_p\int_E p_e\,de$ subject to (1). Then
$$
 \boxed{V_W=h^2/2+hS-\inf_r K(r).}                            \tag{2}
$$
The infimum includes common extensions of the vertex space. No
independent randomization for different uses of one pair is permitted.

Take a deterministic attaining presentation of the binary prefix,
[as justified here](PROOF_DEPENDENCIES.md). In the notation of
[the death clock](SIGNED_TIME.md), set $r=d(D)$ and $p=d(b)$.
The death distribution is atomless at this optimum by the
[window inequality](../round-5/ZERO_DEFECT.md). The probability
integral transform gives the required Lebesgue ranking even if $d$
has plateaux. The triangle constraint implies (1), and the rate at an
event is $h-p$. Conversely sort the suffix by $p$, using fresh private
vertex keys to break ties, placing the originals first. At a disjoint
event $e$ an original $g$ with $r_g>p_e$ survives, since every witness
requires a later pair by (1). Independence and uniformity give $h-p_e$
as guaranteed rate. In finite samples the triple constraints hold
almost surely, so this lower bound passes to the limit by disjoint
sampling. Incident ties are never used for strict survival. This
proves (2) and joint attainment on a suitable extension. A trial $r$
need not be the actual rank in the reconstructed order.

## 2. The conflict relation on time slots

Put $T_i=\operatorname{ess\,sup}_{j:ij\in W}r_{ij}$ and
$t_e=\max(T_i,T_j)$ for $e=ij\in E$. Empty suprema are zero. Define
$a_{ik}$ on $ik\in E$ as the essential supremum over common original
neighbors $j$ of $\max(r_{ij},r_{kj})$. This is the exact compulsory
floor for constraints with one other original. Clearly $a_e\le t_e$.
Clipping $p$ to $t$ preserves (1), as every incident deadline is at
most this cap. Floors and caps are measurable by rational superlevel
tests. Use the slot space
$$
 \mathcal A=\{(e,u):e\in E,\ a_e<u<t_e\}
$$
with measure $de\,du$. For a triple with sole original $ij$ let
$e=ik,f=jk$. Put conflict measure on the slot pairs
$$
                 (e,u),(f,v),\qquad u,v<r_{ij}.              \tag{3}
$$
Use ordinary triple measure times $du\,dv$ restricted as indicated.
Only its null sets matter. It is generally **singular** on the
product of the slot spaces because the events share a label. Both
marginals are absolutely continuous with bounded densities by Fubini.

A cover is a measurable subset of slots containing at least one
endpoint of almost every conflict for this measure. Then
$$
 K(r)=\int_E a_e\,de+\inf\{|\mathcal C|:\mathcal C
                                   \text{ covers (3)}\}.      \tag{4}
$$
Indeed $u<p_e$ supplies a cover. Conversely move the covered
volume in each fiber to the bottom, setting $p_e=a_e+|\mathcal C_e|$.
If a positive measure of triples still violated (1) with two events,
the two fibers would have uncovered lengths at least $r_{ij}-p_e>0$
and $r_{ij}-p_f>0$ below the deadline. Their product yields positive
measure of uncovered conflicts. This proves (4). The two slot times
in (3) are free to differ. Selections at different times constrain
one and the same edge priority.

## 3. Exact signed comparison for a proper bipartition

Let the parts have masses $a,1-a$, $a\le1/2$. Write $I$ for the
internal pairs and $F$ for the crossing holes, $D=|F|$.
Every conflict joins an internal slot to a hole slot, and the
compulsory floor for holes is zero. Write $\mathcal I,\mathcal F$
for the two slot spaces. Orient conflicts from $\mathcal I$ to
$\mathcal F$. For measurable $X\subseteq\mathcal I$ let $N(X)$
be the positive-density support in $\mathcal F$ of the second
marginal restricted to $X$. Define
$$
 \delta(r)=\sup_{X\subseteq\mathcal I}\big(|X|-|N(X)|\big).
$$
The empty set is available. Every cover leaving $X$ uncovered
on the first side must include $N(X)$ up to null sets. Conversely
$(\mathcal I\setminus X)\cup N(X)$ is a cover. Therefore
$$
 K(r)=\int_I t_e\,de-\delta(r),\qquad
 V_W=\sup_r\{h^2/2+hS-\int_I t_e\,de+\delta(r)\}.              \tag{5}
$$
This is a signed *net* gain. Freeing one unit of internal advance
can require many hole slots, and overlapping requirements cost
only their union. Equivalently a proposed internal price $p_e$
in $[a_e,t_e]$ forces a hole $f$ to the essential supremum of
deadlines $r_g$ for which the paired internal price is strictly
below $r_g$. The minimum choice on every hole is feasible
simultaneously. All sets here depend just on $W,r$.

Rank vertices by $T_i$ with private continuous ties. Write $s_i$
for these ranks, $z(v)$ for the mass of internal events with
both ranks at most $v$, and $m_e=\max_{i\in e}s_i$,
$n_g=\min_{i\in g}s_i$. Put
$$
 H_r=\int_F z(n_g)\,dg,\qquad
 L_r=\int_I\int_W
       [1_{\{m_e<n_g\}}-1_{\{t_e<r_g\}}]\,dg\,de .
$$
Both are nonnegative by $r_g\le\min_{i\in g}T_i$ on originals.
Let $Q^+_r$ be the **ranked** score of the complete biclique at
these vertex ranks. By [rank exactness](COUNTEREXAMPLES.md),
$$
 V_W=\sup_r\{Q^+_r-D^2/2-H_r-L_r+\delta(r)\}.                 \tag{6}
$$
Indeed completing adds $hD+D^2/2$ to the prefix, while (5) already
has $hD$ from the holes. Each original formerly credited against
mass $\int_I1_{t_e<r_g}$ is now credited against $z(n_g)$, and
each new original earns $z(n_g)$. Thus a sufficient test at the
induced ranking of an attaining order for $D>0$ is
$$
 \delta(r)< D^2/2+H_r+L_r+B_*-F_{\rm split}(a).              \tag{7}
$$
It implies $V_W<B_*$. A uniform strict margin over all measurable
rankings suffices if no attaining order is known. In particular if
a matching saturates the internal slots at an attaining rank, the
loss is at least $D^2/2$ from the split optimum. At $D=0$ the floors
equal the caps and the deficiency vanishes. The general sign of
(7) at incomplete bipartite extremizers is open.

## 4. Pricing by a measurable matching, with no duality assumption

In the proper case the minimum cover mass is the supremum mass
of nonnegative densities against the conflict measure, with each
marginal dominated by the respective slot measure. This permits
overlapping witnesses but gives each slot capacity one. A supremum
need not be achieved.

First allow fractional covers $0\le f,g\le1$ on the two spaces
with $f(x)+g(y)\ge1$ almost everywhere for conflict measure $\xi$.
Threshold at a shared uniform $\lambda$ by $f\ge\lambda$ on
the first side and $g\ge1-\lambda$ on the second. Each is a
cover up to null conflicts and the expected mass is the fractional
cost. Thus there is no integrality gap.

Put the fractional functions on the weak-star compact product of
the two unit order intervals of $L^\infty$. The constraint is
the intersection of the closed linear tests
$\int u(f+g-1)d\xi\ge0$ for bounded measurable $u\ge0$.
Indeed the pushed weighted marginals have $L^1$ densities by
absolute continuity. The cost is continuous. At any number $b$
strictly below the minimum, compactness gives finitely many tests
already incompatible with cost $\le b$. Separate the compact
convex image (cost, test values) from the closed orthant (cost
$\le b$, test values $\ge0$). The cost coefficient is strictly
positive in the orientation giving a lower bound on cost minus
nonnegative multiples of tests, since the all-one cover passes
every test. Normalize that coefficient to one. Combining the
test multipliers gives a bounded density $u\ge0$ with
$$
 \int u\,d\xi-\int (u_1-1)_+-\int(u_2-1)_+>b ,
$$
where $u_i$ are its marginal densities relative to the slot laws.
This follows by minimizing separately on $0\le f,g\le1$.
Trim the first marginal by multiplying by $\min(1,1/u_1)$ on its
positive set, then trim the new second marginal likewise. The
lost mass is at most the two subtractions and the second trim
cannot increase the first marginal. This gives a matching of
mass greater than $b$. The reverse bound follows by integrating a
cover. This works for the actual incidence measure (3), without
creating contacts between independent pair samples.

Thus in (7) one may replace $\delta$ by $|\mathcal I|$ minus the
mass of **any** such matching. For a nonbipartite prefix (4)
still holds. A fractional cover dual then gives a lower bound
on the cost but there is no general integrality argument. In
a finite graph, even at a single time, the conflict graph on
contacts of an isolated vertex with the five vertices of an
original pentagon contains an odd cycle. A single global ranking
optimizing (2) remains essential.

## 5. The general premature mass and a structural version of H30

On any binary prefix write $\Gamma(r)$ for the supremum of the
measures of independent slot sets, meaning sets with zero internal
conflict measure. By (4), $K(r)=\int_E t_e\,de-\Gamma(r)$.
Define $L_r^{\rm all}$ by the same integral as $L_r$ with $I$
replaced by all of $E$. Now (2) becomes
$$
 V_W=\sup_r\{Q_{\rm v}(W,s_\bullet)-L_r^{\rm all}+\Gamma(r)\}.
                                                               \tag{8}
$$
Count ranked successes as in §3. The two prices
$\Gamma,L_r^{\rm all}$ require **no suffix times** at fixed $r$.
A fractional matching through conflicts (total incident density at
most one) bounds $\Gamma$ above by $|\mathcal A|$ minus its mass.
Conversely take all slots of pairs between two disjoint independent
vertex classes. These slots are independent since a conflict there
would give an original inside a class. As in [the saturation proof](COUNTEREXAMPLES.md),
almost all vertices can be covered by countably many independent
sets, including the isolates. Disjointify this cover. Each within-class
slot set is also independent by the same argument. Thus
$$
 \Gamma(r)=0\quad\Longleftrightarrow\quad
 a_e=t_e\text{ for almost every suffix pair}.                 \tag{9}
$$
A proper $k$-coloring, when available, yields
$\Gamma\ge 2|\mathcal A|/[k(k+1)]$ by the same cell count.

In an attaining globally optimal deterministic order, the price
$p=d(b)$ is capped by $t$ by the [Round V obstruction](../round-5/ZERO_DEFECT.md).
Since (2) is saturated, its total advance
$\int_E(t_e-p_e)$ equals $\Gamma(r)$. Strict increase of the global
death curve gives $t_{ij}=d(\max(T_i^{\rm time},T_j^{\rm time}))$
where the superscript denotes actual last death. Consequently
**absence of premature contacts in this order is equivalent to (9)**.
If some minimizing rank in (2) satisfies (9), (8) and
[sharp ranked stability](SHARP_RANKED.md) force $D_*(W)=0$ at a
global maximizer. Such a prefix admits an optimal clean presentation
by the complete biclique schedules. Thus one can ask H30 entirely
as an optimal **death-ranking** question. Existence of such a
minimizing rank for every maximizing prefix is open.

## 6. Finite theorem and independent check

For a fixed finite triangle-free prefix with $m$ originals and
$n'$ suffix events use arbitrary permutations of the originals giving
distinct ranks $1,\ldots,m$. The exact optimum is
$$
 \binom{m+1}2+mn'-\min_r K_{\mathbb Z}(r),
$$
where (1) holds on every triple, and prices are integers from zero
to $m$. In an actual order rank by increasing death, splitting
simultaneous deaths arbitrarily. Price each event by the number
dead **including** that event's deaths. This gives (1) and exact
credit. Conversely sort integer prices, breaking ties arbitrarily.
Every original above the event price survives that event. This
proves equality after minimization. Use death at infinity for an
original with no possible witness. For bipartite graphs the cost
above the floors equals the maximum matching size in (3), with
slots $a_e<j\le t_e$ and conflicts $j,k\le r_g$. The initial segment
proof of (4) and ordinary bipartite matching duality apply. Thus
with fixed death permutation the inner problem has a polynomial
size exact solution. The outer permutation count can be factorial.

[The finite reader](dual6.py) compares this method with an independent
DP on installed sets. The continuous theorem was proved separately.

## 7. A strict continuous gap against separate time slices

Testing covers only at equal slot times gives a valid **lower**
bound on $K$. Indeed at level $s$ each feasible price covers the
events with $p_e\ge s$ among available slots at that level. By (1)
these cover all conflicts of deadlines above $s$ almost everywhere,
with a common exceptional triple set. Integrate the layer costs,
or any measurable lower bounds on them. This does not require
restricting a product-a.e. condition to its null diagonal. The
following binary example proves a strict gap in that relaxation.

Work for this paragraph on five unit intervals $A,C,B_2,B_3,D$
with parts $A+C$ and $B_2+B_3+D$. Divide vertex masses by 5,
ranks by 25 and costs by 625 to return to probability units.
The only originals are $CD,AB_2,AB_3$. On those rectangles give
ranks respectively $0,1,2$ plus the fractional part of the sum of
the two local coordinates. Thus ranks have uniform mass on $(0,3)$
and are uniform within their unit band conditional on **either**
endpoint. The ranked caps of $A,C,B_2,B_3,D$ are $3,1,2,3,1$.
On within-class pairs and $B_2B_3$ all internal floors equal their
caps (take the common neighbors), with total integral 8. The
remaining internal slots are on $L=AC,R_i=B_iD$, and all hole slots
are on $M=AD,N_i=B_iC$. Their floors vanish. The caps on each
list in order $(L,R_2,R_3)$ and $(M,N_2,N_3)$ are $(3,2,3)$.
Here $D$ denotes the fifth class only.

Separate slice covers cost at most 7 above the floors. Up to time
one take all three internal cells. From one to three, only $AB_i$
originals can constrain a pair of slots, so take $L$ and $M$.
In contrast the true cost above floors is **8**. The following
matching table uses subscripts in parentheses for slot bands
$(j,j+1)$.

| Internal | Hole | Original |
|---|---|---|
| $R_2(0)$ | $N_2(0)$ | $CD$ |
| $R_3(0)$ | $N_3(0)$ | $CD$ |
| $L(0)$ | $N_2(1)$ | $AB_2$ |
| $L(1),L(2)$ | $N_3(1),N_3(2)$ respectively | $AB_3$ |
| $R_2(1)$ | $M(0)$ | $AB_2$ |
| $R_3(1),R_3(2)$ | $M(1),M(2)$ respectively | $AB_3$ |

For $0<\epsilon<1$ shorten every unit slot interval in **both** columns at its upper end
by $\epsilon$ and require the original to lie in the last
$\epsilon$ of its band. Each row uses actual triples with the
common vertex. Use product density $1/[\epsilon(1-\epsilon)]$
on this restricted triple and two-time set in the indicated
orientation. The conditional band property gives unit density
on each used marginal, and all slot bands are distinct on each
side. Both times are strictly below the deadline. Thus matching
mass $8(1-\epsilon)$ is available. The full internal slots give
the reverse bound 8. This proves a discrepancy of at least
$1/625$ in normalized cost **at the specified ranking**.

The [finite regression](certificates/dual6.log) has the same effect
at ranks $(14,02,03)$ in edge notation on five vertices numbered
from zero. There the correct cost is 11 against 10 with only
diagonal conflicts. All 399 graph tests agree with independent
chronological optimization after minimizing over permutations.
This example rules out a universal exact reduction to independent
cuts. It does not preclude a sharp upper from a relaxation in a
more restricted region.
