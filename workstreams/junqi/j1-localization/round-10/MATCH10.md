# H51 · Lower bounds on the remaining crossed matching

**PARTIAL in general.** The first three sections give a weighted
dual and feasible measurable constructions on the same remaining
capacity as [H46 (6)](../round-9/ODD9.md). Section 4 shows how to
insert them into the odd-edge comparison. A [second lower bound](MATCH10_BOXES.md)
prices the dual by **synthetic** crossed histories. It gives
two **CLOSED-ALL** regions under explicit cap and aspect tests.

## 1. Weighted matching on the post-payment slots

Use unordered pair mass on the atomless vertex presentation. Fix
a single measurable cut, a triangle-free binary designation,
crossed originals $G$ of mass $H>0$, same-side originals $M$
of mass $I$, and suffix pairs $E$ of mass $S=1/2-H-I$. Use any
measurable symmetric rank $R$ on $G$ with Lebesgue pushforward
on $[0,H]$. Write $A$ for the **internal suffix pairs** and $B$
for the **crossing holes** in this section, so $E=A\sqcup B$.
The same-color originals are absent from $A$. Define $a_e$
on $E$ by the essential supremum of $R_{ij}$ when $ij\in G$,
one leg to the third label is an original (possibly in $M$)
and the other is $e$. Take both orientations and zero on empty
fibers. These functions are measurable by rational level tests.

The two slot spaces use pairs $e\in A$ and $f\in B$, respectively,
with $a_e<u<H$ and $a_f<v<H$. Conflict measure $\xi$ has the
following parametrization, counting a conflict once.
$$
 di\,dj\,dk\,du\,dv,\qquad
 ij\in G,\quad e=ik\in A,\quad f=jk\in B,\qquad u,v<R_{ij}.
$$
The orientation is fixed by which endpoint of the original is
on the side of the common contact $k$. There is no factor $1/2$
on the triple. Both marginals have bounded densities against
unordered pair mass times rank Lebesgue measure by integrating
over the missing label, both orientations and one rank.
The conflict itself need not have a density on the independent
product of the two slot spaces.

Fix a measurable $0\le w_e(u)\le1$ on $E\times(0,H)$. An example
is $w_e(u)=1-\pi_e-L(e,u)$ after routing and witness payments in
H46. Use only choices with nonnegative residual. A matching is
any nonnegative density against $\xi$ whose slot marginals above
the floors have densities at most $w$. Let $\mathcal M(w)$ be the
supremum mass. Define
$$
 A_w=\int_E\int_0^{a_e} w_e(u)\,du\,de,\qquad
 W_e(z)=\int_0^z w_e(u)\,du.
$$

**Weighted dual.** The infimum cost of a cover of $\xi$ above
floors with cost density $w$ is $\mathcal M(w)$. If additionally
$w_e$ is nondecreasing almost everywhere in rank for almost every
event, then
$$
 \boxed{A_w+\mathcal M(w)=\min_p \int_E W_e(p_e)\,de .}       \tag{1}
$$
The prices are in $[0,H]$, zero on originals, and obey
$R_{ij}\le\max(p_{ik},p_{jk})$ for almost every triple with
$ij\in G$. This test does not impose deadlines on $M$.
No cap truncation is needed. A decreasing charge $L$ as in
[H46 §2](../round-9/ODD9.md) gives nondecreasing $w$ at any
fixed witness discount $\pi$. For general $w$ the infimum over feasible
prices in (1) is an upper bound on the left side.

**Proof.** Adapt [R6 §4](../round-6/DEATH_RANK_DUAL.md) on the
two unweighted slot spaces. Fractional covers are functions
$0\le f,g\le1$ with $f(x)+g(y)\ge1$ for $\xi$-a.e. $(x,y)$.
They form a weak-star compact set, since the constraints integrate
against arbitrary bounded nonnegative densities on $\xi$, whose
pushed marginals have $L^1$ densities on the slot spaces. A common
threshold $t\in(0,1)$ on $f$ and $1-t$ on $g$ yields a cover.
Averaging gives the same weighted cost, so the minimum is attained
by a set cover. The cost is weak-star continuous.

For any level strictly below the minimum, finitely many integrated
constraints already rule out the cost sublevel by compactness.
Separate the compact convex image of the two unit order intervals
in these constraint coordinates and the cost coordinate from the
closed orthant of feasible values at that cost or below. The
coefficient on cost is positive since the all-one cover satisfies
every constraint. Normalizing it to one and minimizing the linear
form separately on the two intervals gives a bounded nonnegative
density $z$ on $\xi$ with
$$
 \int z\,d\xi-\int(z_1-w)_+-\int(z_2-w)_+
$$
above that level. Here $z_1,z_2$ are the two marginal densities.
Trim $z$ at its first endpoint by $\min(1,w/z_1)$ on positive
marginals, then at the second by the same operation with the new
marginal. This loses at most the displayed subtractions and leaves
both marginals feasible, including wherever $w=0$. The reverse
bound follows from integration against a cover.

Every feasible price pays its floor and covers all conflicts by
its open lower intervals. Conversely, from a set cover with fiber
length $l_e$ above the floor take $p_e=a_e+l_e$. If a triple with
two events violated the constraint, both fibers would leave
uncovered positive length below $R_{ij}$. Positive triple mass
would therefore yield positive uncovered conflict mass. The
floor handles one-event triples. At nondecreasing price density
the bottom intervals are cheapest at their given lengths, proving
(1), including attainment on the same vertex space.

## 2. Same-rank demand can be routed without losing its limiting mass

Here $w$ may be nonmonotone. Put $c_e(s)=w_e(s)1_{a_e<s}$.
At each $0<s<H$ use the triple law $\nu_s=di\,dj\,dk$ restricted
as in §1 with $R_{ij}>s$, both legs above floor at $s$. Let
$\alpha_e(s)$ be the first marginal density of
$c_f(s)d\nu_s$ relative to $de$. Let $\beta_f(s)$ be the second
marginal density of $c_e(s)d\nu_s$ relative to $df$. For example
$\alpha_{ik}$ sums the two orientations of the internal pair and
integrates the crossing-leg capacities over the remaining label.
All densities are jointly measurable by Fubini. Define
$$
 d\gamma=
 \frac{c_e(s)c_f(s)}{\max(\alpha_e(s),\beta_f(s))}
                    \,d\nu_s\,ds,\qquad 0/0=0.                 \tag{2}
$$
Use zero wherever the denominator vanishes, which can only discard
a null set of positive numerators. Its two marginals on slots
$(e,s),(f,s)$ have densities $h_e(s),h_f(s)$ bounded by the
corresponding $c$ by integration. In particular this is a finite
measure. Although (2) uses the singular diagonal of the two ranks,
we have
$$
 \boxed{\mathcal M(w)\ge |\gamma|+\mathcal M(c-h).}           \tag{3}
$$
Here $h$ denotes just the two slot marginal densities of (2).

To prove (3) partition $[0,H]$ into intervals of mesh $\epsilon$.
Keep only incidences of (2) for which the upper end of the bin
containing $s$ is at most $R_{ij}$. At each retained triple and
rank independently resample the two slots inside that bin with
density proportional to $h_e(u)$ and $h_f(v)$, respectively.
Zero bin denominators arise only on null incidence sets since
the original slot marginals were exactly $h$. The new law
is absolutely continuous with respect to $\xi$ by its conditional
densities and original absolute continuity on triples. Each
marginal is still bounded by $h$ since the retained demand in
a bin on each event fiber can only decrease. All original
inequalities are strict, so discarded mass tends to zero by
dominated convergence. Adding any matching against $c-h$
preserves both constraints. This proves (3) without claiming an
attaining absolutely continuous matching.

Any other measurable diagonal rule with dominated marginals
works in place of (2). For example, at each $s$ let $B_0$ be
the larger cut mass and set the coefficient to
$c_e(s)c_f(s)/(2B_0)$. At most two opposite-label fibers of
length $B_0$ contribute to either marginal. If $w=1$ on late
slots above $s_0$, this gives the concrete lower bound
$$
 \frac1{2B_0}\int_{ij\in G,\,ik\in A,\,jk\in B}
     (R_{ij}-\max(s_0,a_{ik},a_{jk}))_+\,di\,dj\,dk .          \tag{4}
$$
One may first use (4) on the terminal band alone and then use
the remaining capacity for mixed earlier and later ranks. In
particular no positive density of **exactly** maximizing witnesses
or absolutely continuous death law is required.

## 3. A residual rule with unequal slot times

Let $b=c-h$ after any routing in §2, or simply use $b=c$.
Restrict $\xi$ to any measurable rank and label pairs of interest
to obtain $\xi'$. For instance, one can impose $u\ge s_0>v$
to route terminal internal requests to a reserve of early hole
slots. For $x=(e,u)$, let $d(x)$ be the density of the first
marginal of $b(y)d\xi'$ at $x$. Form
$$
 d\Pi=\mathbf1_{d(x)>0}\frac{b(x)b(y)}{d(x)}\,d\xi',
 \qquad y=(f,v).
$$
This has first marginal $b(x)1_{d(x)>0}$ and is finite.
If the second marginal is $\ell(y)$ against hole slot measure,
trim by $\min(1,b(y)/\ell(y))$ wherever positive. This gives
$$
 \mathcal M(b)\ \ge\int\min(b(y),\ell(y))\,dy
   =\int_{d>0} b(x)\,dx-\int(\ell(y)-b(y))_+\,dy.               \tag{5}
$$
Thus the loss from routing many demands into the same hole
depends on their aggregate overload. Applying (5) to each
window with a fresh supply $b$ and then adding can be invalid.
One may instead form a single restricted law or debit the actual
two marginals after each application. Equations (2)–(5) give
explicit measurable lower bounds when the post-payment capacities
are known, even for singular conflicts on pair labels.

## 4. Combining with odd-edge prices

For an attaining binary designated history let $D_g$ be the
deadline of an original in suffix-time units. Let $d_G,d_M$
be the respective cumulative death masses, $b_e$ the actual
suffix times, $p_e=d_G(b_e)$ the crossed prices and
$R_g=d_G(D_g)$ on $G$. The [fixed-prefix window result](../round-5/ZERO_DEFECT.md)
gives atomless aggregate deaths, hence the crossed rank is
uniform if $H>0$. For actual rank costs, (1) gives
$\int_E W_e(p_e)\ge A_w+\mathcal M(w)$ even without price
monotonicity. Use either a primal lower bound above or the
clock bound below. They cannot both be subtracted in full.

**On the terminal coloring** at unrestricted global attainment,
the [joint price theorem](../round-9/ODD9.md) uses this same
matching. Take $\lambda=.538$, $T=S-.04754$, $h=H+I\ge.24007$.
For routed monochromatic edges $g$ one may sharpen the support
of the H46 slope charge by using **their actual deadline** in the cutoff.
$$
 c_g=d_M(D_g)/\lambda,\quad
 \xi_g(u)=\lambda^{-1}
       \mathbf1_{0<u<(\lambda D_g-d_M(D_g))_+}.
$$
Indeed $d_G(D_g)\ge\lambda D_g-d_M(D_g)$ and the later leg $e$
has $p_e\ge d_G(D_g)$ almost surely. Thus this entire charge
lands on already paid slots, and $D_g\le c_g+\int_0^{p_e}\xi_g$.
This direct check at the actual deadline replaces H46's
all-trial-times test (2). No truncation penalty is needed for
this choice. Its aggregate load is nonincreasing in rank and
vanishes above $\lambda T$, so (1) applies if total capacity is
respected.

In detail choose any routed fraction $\theta_g$ and witness
discount $\pi_e$ as in H46 with $Q=\int_M\theta_g\,dg$.
Write $L(e,u)$ for the aggregate routed load including $\theta$
and impose $w_e(u)=1-\pi_e-L(e,u)\ge0$. Write $\omega$ for
the guaranteed terminal witness mass,
$K=\max(\omega,2\|\deg_M\|_\infty)$ and
$\Theta(t)=\max(0,\lambda t-I,H-S+t)$. With any lower bound
$m_0$ on $\mathcal M(w)$,
$$
 C\le h^2/2+HS+(I-Q)T+\int_M\theta_gc_g\,dg
        -A_w-m_0-\Theta(T)\int_E\pi_e\,de
        -(1-\omega/K)\frac{\omega(I-Q)^2}{2K}.
$$
This follows as in H46 (6) because that deduction needs only
the integrated routed charge proved above. The unused fraction
$1-\theta$ supplies the common-contact witnesses for $\pi$.
At $\theta=1$, necessarily $\pi=0$ and all late slots above
$\lambda T$ retain full capacity. At intermediate $\theta$
one must retain $1-\pi$ there. When $H-.0328\ge\lambda T$,
this includes the terminal $.0328$ crossed rank interval.
A right side at most $.04372729422144104836$ excludes the
corresponding globally attaining history. This uses the
[benchmark](../../e6-final/BENCHMARK.md).

**With any test cut** at fixed-prefix attainment, a second version
requires only that all monochromatic originals are on the row side
of masses $a,b=1-a$ and $\deg_M(i)\le \rho b$ there, $0\le\rho<1$.
The geometric estimate $h-d_G(t)-d_M(t)\le S-t$ from
[H46, price P](../round-9/ODD9_GRID.md) gives $D_g\le S-H+p_e$
for any later leg of an $M$ original. Route each such original
uniformly over columns. Only crossing holes receive these routes.
At $e=ij$ in row-column order the density is at most
$\deg_M(i)/b\le\rho$, integrating over other endpoints with
the same row $i$. This even counts collisions from distinct odd
cycles sharing legs. Thus the fixed-prefix optimum satisfies
$$
\begin{aligned}
 V_W &\le h^2/2+HS+I(S-H)
          -\int_A p_e\,de-(1-\rho)\int_B p_e\,de\\
 &\le H(1-H)/2+I(1/2-2H)-I^2/2-A_w-\mathcal M(w),             \tag{6}
\end{aligned}
$$
for $w=1$ on internal events and $1-\rho$ on holes.
The first line is Fubini on actual deaths and the second follows
from (1). This price need not preserve all late capacity.
The [companion applications](MATCH10_BOXES.md) use (6).

The [late pentagon](../round-7/ODD7.md) still rules out assuming
terminal bipartiteness for every history. The [R8 connected
counterexample](../round-8/HOLES8_BOUNDARY.md) blocks dropping
the ranked comparison loss on the demoted proper graph. A weak
value of (4) or (5) proves no actual shortage and by itself
supplies no profitable exchange. The general obstruction is
the possible concentration of all admissible routing on the
same hole fibers or their compulsory floors, beyond the cap
range of the next theorem.

## 5. A floor contribution forced by the odd-edge incidence

A cut with same-color originals already consumes part of the hole
capacity before residual matching. This gives a second way to
bound the impact of odd cycles on a proposed pricing scheme.
For $M$ of positive mass let $m_i$ be the same-color original
degree and put $K_0=2\|m\|_\infty$. For crossed originals
set $n_{ij}=(m_i+m_j)/K_0$. At $0\le s<H$,
$$
 \left|\{f\in B:a_f>s\}\right|
 \ \ge\ \int_{\{ij\in G:R_{ij}>s\}} n_{ij}\,d(ij).             \tag{10}
$$
Indeed for each such $ij$ and same-color partner $k$ at $i$,
the pair $kj$ is a crossing hole by triangle-freeness and
$a_{kj}\ge R_{ij}$ almost everywhere. Route density $1/K_0$
there, also using the analogous path from $j$. A fixed hole
$kj$ has incoming density at most $(m_k+m_j)/K_0\le1$.
This proves (10) and works simultaneously at all thresholds.
It exhibits an obstruction to any routing that allocates the
whole hole interval to post-floor demand.

If $w\ge\beta$ on crossing holes, integration gives
$$
 \int_B W_f(a_f)\,df
 \ge \beta\int_G R_{ij} n_{ij}\,d(ij)
 \ge \frac{\beta}{2}\int_0^1|\{ij\in G:n_{ij}>z\}|^2\,dz
 \ge \frac{\beta}{2}\left(\frac{2I d_0}{K_0}\right)^2,        \tag{11}
$$
where $d_0$ is any nonnegative lower bound on crossed degree at almost every
endpoint of $M$. For the middle inequality the smallest rank
integral on an edge set of mass $v$ is $v^2/2$ by uniformity.
Then apply Jensen and
$\int_G n=\int m_i\deg_G(i)\,di/K_0$. Any odd cycle density
$t(C_j,W)$ supplies $I\ge t(C_j,W)/(2j)$ as in H46. At $I=0$
take zero throughout. The lower (11) replaces the corresponding
floor term, never an additional charge against it. It can be used
alongside any above-floor matching.

For instance, if [(7)](MATCH10_BOXES.md) is available with a **larger** reserved
fraction $\rho'\ge\rho$, its price weight is smaller on holes.
Monotonicity of the feasible matching set and (8) give
$$
 A_{w}+\mathcal M(w)\ge H(1-H)/2-U_{\rho'}
                    +(\rho'-\rho)\int_B a_f\,df
$$
for $w=1-\rho$ on holes and one elsewhere. Here only the
difference of reservations funds the explicit extra floor
credit, for which (11) can be applied with $\beta=1$.
The §2 numerical boxes of the companion note use no such
extra credit.
