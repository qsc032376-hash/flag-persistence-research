# H41 · Paying for early monochromatic edges on the terminal cut

This note concerns a **globally attaining** binary designated history
in the marked model. The [attachment theorem](ODD8_ATTACHMENT.md)
gives separate **all-order** exclusions on explicit high-density
nonbipartite families. Neither result closes the general nonbipartite case.

## 1. A positive supply of witnesses

Use unordered pair mass, suffix time $b$ uniform in mass on
$[0,S]$, $S=1/2-h$, and $b=0$ on originals of mass $h$. Write $D_g$
for the original deadline, $d(t)$ for the mass dead by $t$, and
$\ell=h-d$. Work on an attaining pullback as in
[H36](../round-7/ODD7.md), including its hypotheses of global
attainment. In particular $d$ is continuous and strictly increasing.
Write $C$ for the unrestricted designated supremum and use
[the benchmark](../../e6-final/BENCHMARK.md)
$C\ge B_*>B_-=.04372729422144104836$.
Set $\ell(\tau)=.0328$ throughout. Assume $h\ge.24007$.
Put $p_*=\operatorname{ess\,sup} f$ for the maximum original degree.

**Theorem.** There is a single measurable two-coloring such that
almost every monochromatic original $xy$ has at least $\omega$
common contacts $z$ with both $b_{xz},b_{yz}\le\tau$. One may use
any applicable row.

| additional condition | $\omega$ |
|---|---:|
| none | .000029 |
| $p_*\le.501$ | .0012 |
| $h\ge.245$ | .015 |

This gives a quantitative version of the terminal coloring. Witnesses
may occur strictly later than the first possible death.

Take an original pivot neighborhood of typical mass $p>p_*-10^{-8}$
and its complement. Let $B=\max(p,1-p)$. We have $B\le.6$ since
$p_*\ge 2h$ and the neighborhood is independent, with
$h\le p(1-p)$ if $p>1/2$ by [H36 §3](../round-7/ODD7.md).
Under $p_*\le.501$ use $B\le.52$. The mass $D_0$ of pivot crossing
omissions satisfies $D_0\le2B(1-B)-2h+10^{-8}$.
For each label take $U_i=\{z:b_{iz}\le\tau\}$.
Let $z_i$ be the larger of the two masses it meets on the pivot sides
and $D_i$ the pivot crossing omissions inside $U_i$. Color by the
larger side with a fixed tie convention. The contact bound of
[H36 §§1–4](../round-7/ODD7.md) gives, for $m=.305576747$,
$$
 z_i\ge m/2,\qquad D_i\ge z_i(m-z_i)_+.
$$
Specifically $.0328+(.5-.0328)m-.023m^3<4B_-$ and the polynomial
is increasing through $.4$.

Take same-color endpoints. Let $\theta$ be the intersection mass
of their $U$ sets in their shared majority side. Then
$z_1+z_2\le B+\theta$. The omitted rectangles can overlap by at
most $\theta\min(z_1,z_2)\le\theta(B+\theta)/2$. This is a union
bound on the actual omissions shared by the two labels. If
$\theta<\omega$,
$$
 D_0\ge (B+\theta-m)(2m-B-\theta)-\theta(B+\theta)/2.
$$
Indeed cap each $z_i$ at $m$. When $B+\theta\le2m$, the minimum
sum of the two concave costs on $[m/2,m]$ occurs at total
$B+\theta$ with one coordinate $m$ since $B\ge3m/2$.
For $B+\theta>2m$ the product is nonpositive. Consequently
$$
 2h\le 2B(1-B)-(B-m)(2m-B)+10^{-8}
                 +\theta(5B/2-3m+3\theta/2).
$$
The first two terms give a concave quadratic peaking at $1-3m/2$.
Use this peak or the right endpoint $.52$ when smaller.
The last term is increasing on the test range. Even using the
upper endpoint $\omega$ contradicts each density floor by
[exact arithmetic](odd8.py). This proves the assertion simultaneously
up to null pairs. The original triangle constraint gives
$D_{xy}\le\max(b_{xz},b_{yz})$ for almost every witness, so every
later live graph is properly colored as before.

## 2. How far in advance of the terminal cut must they die?

Use $M$ for the monochromatic originals, $I=|M|$, and
$G=W\setminus M$, $H=h-I$. Every original odd cycle contains an
edge of $M$. In particular
$I\ge t(C_j,W)/(2j)$ for odd $j$ by a union bound on the $j$
edge positions. Suppose $I>0$ and put
$K=\max(\omega,2\|\deg_M\|_\infty)$.

For each $g=xy\in M$ use the witnesses just constructed, of mass
$\theta_g$. Take density $\omega/\theta_g$ on them. Send each
incidence to the later leg $e$ at $b_e=\max(b_{xz},b_{yz})$,
breaking ties by a measurable total label order. This leg is a
suffix event since the original is triangle-free. The pushforward
has density $k_e$ in event mass with
$$
 k_{uv}\le\deg_M(u)+\deg_M(v)\le K,\qquad
 \int k_e\,de=\omega I,\qquad k_e=0\text{ for } b_e>\tau .
$$
Indeed fixing the event leaves one variable, the other endpoint
of a monochromatic original through either $u$ or $v$. The density
on each such incidence is at most one. Fubini gives the assertion
in unordered units. At every time $s\le\tau$,
$$
 \omega|\{g\in M:D_g>s\}|\le\int_{s<b_e\le\tau} k_e\,de .
$$
In particular the lost time has a strictly positive lower bound
$$
 A=\int_M(\tau-D_g)\,dg
 \ \ge\ \int (\tau-b_e) k_e/\omega\,de
 \ \ge\ \frac{\omega I^2}{2K}.                                  \tag{1}
$$
The second inequality fills the latest possible interval of length
$\omega I/K$ with density $K$. Equivalently, integrate the bound
$\int_{b\le\tau-v} k\ge(\omega I-Kv)_+$ in $v$.
The same incidence measure works in every window. No Lebesgue
density of deaths or point of attainment of an essential infimum
is required.

## 3. One price for early and late demands

Here is a joint test using the same labels and times. Let
$d_G(t)=|\{g\in G:D_g\le t\}|$, $r_g=d_G(D_g)$, and
$p_e=d_G(b_e)$ on actual suffix pairs $E$. Extend prices by zero
on all originals. The ranking $r$ is uniform on $[0,H]$ since
the restriction of an atomless death law is atomless. It can have
gaps in event time. A crossed original requires
$r_{ij}\le\max(p_{iz},p_{jz})$ almost everywhere. Use floor $a_e$
equal to the essential supremum of $r_{ij}$ when $e=iz$ and $jz$
is original, taking both orientations and zero for an empty fiber.
The other original can itself belong to $M$.

The remaining conflicts have $ij\in G$, $iz,jz\in E$. Slots are
$(e,u)$, $a_e<u<H$, with event mass times Lebesgue measure. A
conflict joins $(iz,u),(jz,v)$ when $u,v<r_{ij}$. Its measure is
triple mass times $du\,dv$ restricted to these conditions. In
particular $u$ and $v$ can differ. One event is internal and one
crossing in the chosen colors, so this is a single bipartite
relation over **all** crossed deadlines.

Take any $0\le\pi_e\le k_e/K$, and a nonnegative matching measure
absolutely continuous with respect to the conflict measure with
slot marginals at most $1-\pi_e$. Denote its mass by $m_\pi$,
counting each match once. Put
$$
 \bar\tau=S-.04754,\qquad
 \Theta(t)=\max(0,.538t-I,H-S+t).
$$
Then a necessary condition for global attainment is
$$
\boxed{\begin{aligned}
 B_- < C \le {}& h^2/2+HS+\bar\tau I\\
 &-\int\big[(1-\pi_e)a_e+\pi_e\Theta(\bar\tau)\big]\,de
   -m_\pi
   -(1-\omega/K)\frac{\omega I^2}{2K}.
\end{aligned}}                                                  \tag{2}
$$
For $\pi=0$ the last term may use the full debit (1).
A certificate giving a right hand side at most $B_-$ excludes
the given maximizing signature. Prices in (2) can use the actual
earlier witness load. Alternatively $\pi=0$ gives a test using
only the cut, original graph and crossed death ranking.

To prove (2), the exact score is
$$
 h^2/2+HS+\tau I-\int_E p_e\,de-A .
$$
The paid slots $u<p_e$ cover every conflict almost surely, so
$\int(1-\pi_e)p_e\,de\ge\int(1-\pi_e)a_e\,de+m_\pi$ by
integrating the cover indicator. On the remaining price fraction
use the [global slope bound](../round-5/ZERO_DEFECT.md) and
$\ell(t)\le S-t$ from H36. They imply $p_e\ge\Theta(b_e)$.
As $\Theta$ is nondecreasing and 1-Lipschitz, for $\pi_e>0$,
$$
 \pi_ep_e+\pi_e(\tau-b_e)\ge\pi_e\Theta(\tau).
$$
The part of (1) left over has density
$k_e/\omega-\pi_e\ge (1-\omega/K)k_e/\omega$.
Finally [H36 (4)](../round-7/ODD7.md) gives
$S-\tau\ge1/4-2(1/4-.0328)^{3/2}>.04754$ (immediate if
$S-\tau>1/4$). Since $\int\pi\le\omega I/K\le I$,
$tI-\Theta(t)\int\pi$ is nondecreasing. This justifies rounding
$\tau$ upward only **after** the two terms are combined.

## 4. Relation to the proper-split Hall comparison

Equivalently, keep the crossed originals as a proper prefix and
put $M$ at the beginning of its suffix. Every edge there has
crossed price zero. Write $a$ for the smaller color mass, $D$ for
the crossing omission of this cut, $U$ for **all** internal pairs
including $M$. Use caps $t_e$, slot sets, neighborhoods $N$ and
losses $H_r,L_r$ from
[the proper-split identity](../round-6/DEATH_RANK_DUAL.md#3-exact-signed-comparison-for-a-proper-bipartition)
on $G$. In this paragraph floors are computed on $G$ alone.
All internal slots $Z$ over $M$ are free, with zero compulsory
floor by triangle-freeness. Thus all of $N(Z)$ must be paid.
Define
$$
 \delta_0=\sup_{X\subset\mathcal I\setminus Z}
             (|X|-|N(X)\setminus N(Z)|).
$$
With $\mathcal I$ denoting all internal slots, the resulting test is
$$
 C\le F(a)-D^2/2-H_r-L_r
       +|Z|-|N(Z)|+\delta_0
       +I^2/2+\bar\tau I-\omega I^2/(2K).                         \tag{3}
$$
Indeed clip prices at the caps on $G$, which can only increase
the guaranteed crossed score. The signed internal advance minus
hole delay is at most the free internal volume minus its required
hole neighborhood. The free set has form $Z\cup X$. The union
of the two neighborhoods counts all shared holes once. Applying
the ranked biclique comparison gives the first line of terms.
Before clipping, the crossed score including the early $M$ block
was $H^2/2+HI+\int_G D_g\,dg$. Its difference from the full score
is exactly $I^2/2+\int_M D_g\,dg$, proving (3) by (1).
In fact $|Z|-|N(Z)|+\delta_0$ equals the Hall objective restricted
to free sets containing $Z$. This restriction is essential when a
monochromatic original already occupies the beginning of the clock.
Equations (2) and (3) are alternative tests, never additive.

**Scope and obstruction.** As in H36, compactness is used only
to choose an attaining presentation for a globally optimizing
sequence. All color and contact tests then use that single space,
including any singular continuous death component. The legal
late-pentagon order of [H36 §6](../round-7/ODD7.md) still obstructs
removing global optimality in §1. General exclusion would need to
bound the *remaining* deficiency together with $|Z|-|N(Z)|$ in
(3), or construct enough jointly feasible matching mass in (2).
Positive witness supply alone does not give either. The companion
[explicit family](ODD8_ATTACHMENT.md) pays for the earlier gains
without assuming a maximizing history.
