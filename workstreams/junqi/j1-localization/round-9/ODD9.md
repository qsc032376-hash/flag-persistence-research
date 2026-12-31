# H46 · Pricing early odd edges and preserving the late matching

**PARTIAL globally.** For an attaining binary designated history of
density at least .24007 the dual below prices monochromatic lives,
their common-contact constraints and the crossed conflicts on one
system of rank slots. It can leave **all** the late slots available
even with a positive early price. [Two applications](ODD9_GRID.md)
give **CLOSED-ALL** on high-density classes admitting specified
test cuts, including genuine nonbipartite examples in L1L and H1L.

## 1. The common history

Use unordered pair mass on an atomless space. Take the globally
attaining marked presentation of [R7](../round-7/ODD7.md)
with $h\ge .24007$. Write $E$ for suffix events with time $b_e$
uniform in mass on $[0,S]$, $S=1/2-h$, and take time zero on
originals. Use original deadlines $D_g$ and dead mass $d(t)$.
By the [global death bound](../round-5/ZERO_DEFECT.md) and
[R7 (4)](../round-7/ODD7.md),
$$
 d(t)\ge\lambda t,\qquad h-d(t)\le S-t,\qquad \lambda=.538.
$$
We use continuity of $d$, allowing singular continuous mass.
Take the **single** [R8 terminal coloring](../round-8/ODD8.md)
and time $\tau$ with $h-d(\tau)=.0328$. Thus
$\tau\le T=S-.04754$. Write $G,M$ for the crossed and same-color
originals, $H=|G|$, $I=|M|$ and $d_G,d_M$ for their dead masses.
Almost every $g=xy\in M$ admits a set of witnesses $z$ of mass
at least $\omega=.000029$ with $b_{xz},b_{yz}\le\tau$. Larger
values allowed in R8 apply under the same hypotheses. In particular
$D_g\le\tau$. Every odd cycle has an $M$ edge, so
$I\ge t(C_j,W)/(2j)$ for odd $j$ by the union bound. We charge
the actual edge mass, regardless of how many cycles use it.

Put $r_g=d_M(D_g)$ on $M$, $R_g=d_G(D_g)$ on $G$, and
$p_e=d_G(b_e)$ on suffix events. Both rank laws are uniform in
mass on their own intervals $[0,I],[0,H]$ by continuity. Put
$\Theta(t)=\max(0,\lambda t-I,H-S+t)$. The paid crossed slots
are $(e,u)$ with $0<u<p_e$. Then $p_e\ge\Theta(b_e)$ and
$$
 q=h^2/2+HS-\int_E p_e\,de+\int_M D_g\,dg.                 \tag{1}
$$
This is Fubini on the actual deadlines. No price is paid twice.

## 2. Routing a portion of each same-color life

Select measurable $0\le\theta_g\le1$ on $M$ and write $Q=\int_M\theta$.
For each $g=xy$ in this part choose a probability density in $z$.
Send the incidence to the **later** of $xz,yz$, breaking ties by a
measurable label order, and denote its event law by $\rho_g$.
It lands in $E$ by triangle-freeness. The original guarantee
$D_g\le\max(b_{xz},b_{yz})$ holds almost everywhere, without any
requirement that a witness realize the essential infimum.

Choose $c_g\ge0$ and nonnegative slot prices $\xi_g(u)$, jointly
measurable, subject to this scalar test for $0\le t\le T$:
$$
 t\le c_g+\int_0^{\beta_g(t)}\xi_g(u)\,du,\qquad
 \beta_g(t)=\min(H,\max(0,\lambda t-r_g,H-S+t)).
                                                               \tag{2}
$$
Use integrable prices. For $t=D_g$, any routed $e$ satisfies
$p_e\ge d_G(D_g)\ge\beta_g(D_g)$. Let $L(e,u)$ denote the density
relative to $de\,du$ of
$$
 \int_M\theta_g\,dg\,\rho_g(de)\,\xi_g(u)\,du.
$$
Absolute continuity follows by Fubini on triples and the two
possible choices of later leg, even though a **single** $\rho_g$
can be singular. Consequently
$$
 \int_M\theta_g D_g\,dg\le
 \int_M\theta_gc_g\,dg+\int_E\int_0^{p_e} L(e,u)\,du\,de.       \tag{3}
$$

One choice with no late charge is
$$
 c_g=r_g/\lambda,\qquad
 \xi_g(u)=\lambda^{-1}{\bf1}_{u<(\lambda T-r_g)_+}.
$$
Indeed $H\ge h-d(\tau)=.0328$ and $\lambda T\le h$ need not
alone imply $\lambda T\le H$. To use this choice suppose
$\lambda T\le H$. Otherwise raise $c_g$ to
$\max(r_g/\lambda,T-H/\lambda)$, which pays the possible
shortfall from clipping at $H$ in (2). In the first case
$\int_M\theta_gc_g\le (IQ-Q^2/2)/\lambda$ by taking the highest
$Q$ of the uniform $M$ ranks. At $\theta=1$ this is $I^2/(2\lambda)$.

For example, route each $AA$ original uniformly over $B$, and
each $BB$ original uniformly over $A$ for color masses $a,b>0$.
Only crossing holes are used. With $m_\theta(i)$ the incident
$\theta$-weighted $M$ degree, at $i\in A,j\in B$ this gives
$$
 L(ij,u)\le
 \frac{{\bf1}_{u<\lambda T}}{\lambda}
 \left(\frac{m_\theta(i)}b+\frac{m_\theta(j)}a\right).
                                                               \tag{4}
$$
Fixing $ij$ leaves the other original endpoint as the only
variable in either direction. This proves the bound including
overlapping neighborhoods. A static majorant can replace $L$
in (3) and throughout the capacity test below.

## 3. The common-contact and crossed prices on the remaining capacity

On the complementary fraction of each $M$ edge take the R8
witness set of mass $w_g\ge\omega$, send density
$(1-\theta_g)\omega/w_g$ to the later leg, and call the resulting
event density $k_e$. Put $K=\max(\omega,2\|\deg_M\|_\infty)$.
The same incidence count gives $0\le k_e\le K$,
$\int k=\omega(I-Q)$, supported on $b_e\le\tau$. Therefore
$$
 \int_M(1-\theta_g)(\tau-D_g)\,dg
 \ge\int_{b_e\le\tau}(\tau-b_e)k_e/\omega\,de
 \ge \frac{\omega(I-Q)^2}{2K}.                                 \tag{5}
$$
For the second inequality pack the bounded density into the
latest interval of length $\omega(I-Q)/K$.

Take $0\le\pi_e\le k_e/K$ with
$w(e,u)=1-\pi_e-L(e,u)\ge0$ almost everywhere.
Form the [R8 crossed floors and conflicts](../round-8/ODD8.md#3-one-price-for-early-and-late-demands).
Specifically the floor $a_e$ is the essential supremum of $R_{ij}$
over crossed originals $ij$ with one leg to $z$ original and the
other leg $e$, over both orientations, or zero for an empty set.
Then $p_e\ge a_e$. Above the floors the two suffix slots
$(iz,u),(jz,v)$ conflict for $ij\in G$ if $u,v<R_{ij}$. The
legs are respectively internal and crossing in one order. Take
a matching of mass $m$ absolutely continuous in the conflict
measure (triple mass times $du\,dv$ restricted as above), whose
slot marginals are bounded by $w(e,u)\,de\,du$. Thus the
unmatched capacity is allowed and the two ranks need not agree.

**Joint price theorem.** For any such prices and matching, an
attaining signature must satisfy
$$
\begin{aligned}
 B_-< C=q\le {}&
 h^2/2+HS+(I-Q)T+\int_M\theta_gc_g\,dg \\
 &-\int_E\left[\int_0^{a_e}w(e,u)\,du+\pi_e\Theta(T)\right]de-m\\
 &-(1-\omega/K)\frac{\omega(I-Q)^2}{2K},
 \qquad B_-=.04372729422144104836 .
\end{aligned}                                                   \tag{6}
$$
At $\pi=0$ the factor $1-\omega/K$ can be replaced by one.
In particular at $\theta=1$ with (4), $\pi=0$ and
$m_\theta(i)/b+m_\theta(j)/a\le\lambda$ on holes, all slots above
$\lambda T$ retain full crossed capacity. If
$H-.0328\ge\lambda T$, this includes the entire last .0328
of crossed rank. The floor accounts for any part already forced.
The numerical lower on $C$ is from [the benchmark](../../e6-final/BENCHMARK.md).

Indeed the crossed triangle inequalities force at least one
paid slot on almost every conflict. Integrating its cover
indicator bounds the $w$-weighted payments below by the floor
integral plus $m$. The $L$ fraction was used in (3).
By monotonicity and the unit Lipschitz bound for $\Theta$,
$\pi_e p_e+\pi_e(\tau-b_e)\ge\pi_e\Theta(\tau)$ wherever
$\pi_e>0$. After this use of (5), the remaining witness density
is at least $(1-\omega/K)k_e/\omega$. Finally
$\int\pi\le\omega(I-Q)/K\le I-Q$, so
$(I-Q)t-\Theta(t)\int\pi$ is nondecreasing. This gives (6) by
rounding $\tau$ up **after** combining the signed terms.

Taking $\theta=0$ recovers the earlier witness-only test.
The new term (3) permits pricing an odd edge by **all** opposite
labels, including contacts later than the terminal cut, and
saturating at a chosen rank. The test uses a single capacity
bound for all such routes, witness discounts and matches.

## 4. Scope and obstruction

The [late-pentagon history](../round-7/ODD7.md) forbids imposing
the terminal witness condition on arbitrary suffixes. The
[matching counterexample](../round-8/HOLES8_BOUNDARY.md)
also prevents replacing crossed payments by the shortened Hall
comparison. The [applications](ODD9_GRID.md) use a separate
all-order specialization of (3), or the surviving odd graph
itself, without either additional premise. No claim that every
terminal cut has the requisite aspect or caps follows from the
coloring theorem. In general (6) still requires a matching
covering the resulting price shortfall. Bounds on the supply of
witnesses do not guarantee enough disjoint slot capacity.
