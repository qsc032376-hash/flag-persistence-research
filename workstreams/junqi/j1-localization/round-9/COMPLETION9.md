# H45 · An alternative completion with positive exterior degrees

All masses are whole-space masses. Pairs are unordered. We work in the
binary designated-prefix limit of [Round VI §1](../round-6/DEATH_RANK_DUAL.md),
including common pullbacks. In particular the argument bounds the
optimized envelope and so covers every legal suffix. No maximizing
assumption across prefixes is used.

## Theorem

Assume the triangle-free prefix induces a complete bipartite core
$A,B$ of masses $u\in[.432,.433]$, $b\in[.567,.568]$ and write
$E$ for the complement, $0<e=1-u-b\le10^{-9}$. Almost every $z\in E$
has original core neighbors $N_z$ in just one side or none. Indeed the
product of its two neighbor masses is zero by triangle-freeness.
Write $d_z=|N_z|$. Assume

* $d_z\le .20$ if attached to $A$,
* $d_z\le .05$ if attached to $B$.

Let $I$ count originals inside $E$, $P_B$ those from $E$ to $B$ and
$P=I+\int_E d_z$. Then
$$
 V_W\le F(u)-.0933e^2-.002P_B+.256I+eP+P^2/2.                \tag{1}
$$
In fact the nonnegative order losses in (6) below may also be retained
at a realizing rank. In particular the following are **CLOSED-ALL**.

* $P\le .025e$, allowing internal originals, gives
  $V_W\le B_*-.003e^2-.002P_B$. Use $I\le e^2/4$ by Mantel.
* $I=0$, $P\le .05e$ gives $V_W\le B_*-.042e^2-.002P_B$.
* For attachments only to $B$ and $I=0$ the sharper remainder
  $-.0933e^2-.001P$ holds in place of $-.042e^2-.002P_B$
  by $eP+P^2/2\le1.025eP$.

These are sufficient conditions. The [older theorem](../round-8/HOLES8_REPAIR.md)
also covers rare uncapped roots at much smaller total mass. For a union
version one can discard spokes violating the caps (remove all spokes
of such roots), apply (1) with the remaining parameters, and add half
the discarded mass by that note's deletion argument. Neither theorem
asserts an unrestricted linear rule based on $P$ alone.

## Exact decomposition retaining the exterior ranks

Write $h_0=ub,\ h=h_0+P,\ S_0=(u^2+b^2)/2$. Fix a feasible pair
$r,p$ from Round VI. Thus $r$ is uniform on $[0,h]$ on the originals,
$p$ is a suffix price in $[0,h]$ extended by zero, and
$r_{ij}\le\max(p_{ik},p_{jk})$ for a.e. triple with $ij$ original.
The rank objective is $q=h^2/2+\int_{\rm suffix}(h-p)$.
Use the nondecreasing compression
$$
 \chi(l)=|\{ij\in A\times B:r_{ij}\le l\}|,\quad
 v=\chi(r)|_{A\times B},\quad p^0=\chi(p).
$$
Then $v$ is uniform on $[0,h_0]$. Define $T_i$ as its essential
supremum on core edges at $i$. For internal core pairs
$p^0_{ij}\ge\max(T_i,T_j)$ by using all opposite core vertices.
Put
$$
 K_0=\int_{AA+BB}\max(T_i,T_j),\quad
 \Xi=\int_{AA+BB}p^0-K_0,\quad C_{EE}=\int_{EE}p^0,\quad
 K_z=\int_{A\cup B}p^0_{zi}.
$$

For each exterior original $g$ (at least one endpoint in $E$), put
$R_g=|\{f\text{ suffix}:p_f<r_g\}|$. By Fubini,
$$
 q=h_0^2/2+h_0(1/2-h_0)-K_0-\Xi-\int_E K_z-C_{EE}
             +P^2/2+\int_{\rm ext.orig.}R_g.                 \tag{2}
$$
Indeed the prefix cross term $h_0P$ cancels the reduction of the
suffix length times $h_0$. For an exterior spoke $g=zi$ let
$w_g=\chi(r_g)/h_0$ and $w_z=\mathrm{ess\,sup}_{i\in N_z}w_{zi}$
(zero on empty neighborhoods). Every core event counted by $R_g$
has both its $T$ values at most $w_gh_0$. Within either side the
fraction of such vertices is at most $w_g$ since all their incident
core originals have rank at most $w_g h_0$. Consequently
$$
 \int_{\rm ext.orig.}R_g\le eP+S_0 I+\int_E R_z,\qquad
 R_z=S_0\int_{N_z} w_{zi}^2\,di\le S_0d_z w_z^2 .           \tag{3}
$$
The three charges are for events touching $E$, core events against
internal $E$ originals, and core events against spokes, respectively.
In particular a root optimized in isolation does not get a separate
copy of any core loss.

Order the core by $T$ with diffuse private tie keys. Let $X,Y$ be
fractions passed on $A,B$ and
$U=h_0(X+Y-XY)$ at the respective vertex. This is the mass of core
edges touched by then, so $T\ge U$ by uniformity (apply Fubini
to the already passed endpoints). The excess of $K_0$ over the
internal price at $U$ is
$$
 L_0=\int_A u X(T-U)+\int_B b Y(T-U)\ge0
$$
by charging each pair to its later vertex. Complete instead on
$A$ versus $B\cup E$, with the $E$ vertices first and then the
above order. Let $J\ge0$ be this activation score's shortfall
from $F(u)$. In that comparator the core and $EB$ internal events
with later endpoint $i$ have credit $h_0-U_i$. Events inside $E$
contribute $\int_0^e l u(b+e-l)\,dl=h_0 e^2/2+ue^3/6$.
Expanding its prefix $(h_0+ue)^2/2$ in (2) gives exactly
$$
 q=F(u)-J-u^2e^2/2-ue^3/6-L_0-\Xi-C_{EE}
   +\int_E(K_B-K_z)+P^2/2+\int_{\rm ext.orig.} R_g,\qquad
 K_B=\int_B U.                                                \tag{4}
$$
Here $K_B$ uses the ideal activation price, even if the actual
compressed cap $T$ is substantially later.

## Common budget

We prove
$$
 \int_E(K_B-K_z+R_z)+.002P_B
 \le .9(J+L_0)+2e^3 .                              \tag{5}
$$
When $J+L_0\ge e h_0$ the left side is at most
$e(bh_0+.20 S_0+.002\cdot.05)<.9 e h_0$.
Otherwise use [the spoke lemma](SPOKES9.md) with the *same*
$v,T,U$ and contact prices at every level. For $s=t/h_0$ let
$X(s),Y(s)$ now denote the two fractions at cumulative mass $t$.
The continuous activation path determines a unique such position
for $0<s<1$, since $U$ increases until a side runs out.
At that position let $\alpha=u(1-X),\ \beta=b(1-Y)$ so
$\alpha\beta=h_0-t$. Set
$A'=|\{i\in A:U_i\le t<T_i\}|$ and analogously $B'$.
The spoke lemma bounds the left side of (5) by
$$
 e b h_0 X(.85) + e\left[
 2\int_{s\le .85} A'\,dt+\int_{s>.85} A'\,dt
 +\int_{s>.70}\big(B'+(\beta-\alpha)_+\big)\,dt\right].
$$
Here and below $dt=h_0ds$.

Use [the pooled inversion bound](../contacts/CONTACT.md).
For each inverted pair of whole vertex ranks its pooled priority
difference is a lower charge against $J$ per product mass. In
residual mass $m$ on a side of size $p$ the priority is $m(p-m)$
up to $p/4$ and $3p^2/16$ thereafter. Through $Y=.85$ the row
fraction is at most $.0001$. Otherwise the first $.0001$ of
rows invert against core columns $Y\in[.85,.86]$. The columns' enlarged
relative rank is at most $.861$, hence the column priority advantage
exceeds $.003$. This costs at least
$.0001\cdot.01\cdot.003h_0>eh_0$. In particular
$J\ge .00003h_0 X(.85)$ by using just the rows passed by $s=.85$
(since $Y\le s$). The first term and both copies of the early
row delays therefore cost at most $e(b+2u)J/.00003$.

If $s>.70$ and $\beta>\alpha$, then $\alpha^2<.30h_0$.
The last $.01\beta$ of earlier rows and first $.01\beta$ of later
columns exist. Their residuals are at most $1.01\beta$ on the row
side and at least $.99\beta$ on the column side. For $\beta\le.1$
the priority advantage of the columns is at least
$\beta[.99(.567-.1)-1.01\cdot.433]>.01\beta$. For $\beta\ge.1$
it is at least $.099(.567-.099)-3(.433)^2/16>.01\beta$.
Thus $J\ge10^{-6}\beta^3$ wherever the integrand is positive.
Such times satisfy $h_0-t\le\beta^2$, so multiplying the supremum
of $\beta$ by the length of the final window bounds the imbalance
term by $10^6eJ$. Together the coefficients of $J$ sum to less
than $.9$, even if the inversion rectangles overlap.

For $s\ge.20$, $Y\ge\min(s-.0001,.85)$ by the same early order.
The delayed columns are an interval ending at whole column rank
$bY$, since both $U,T$ are nondecreasing. Their mean rank is at
least $bY/2>.05$ if nonempty. Hence
$\int_{s\ge.20} B'\,dt\le L_{0,B}/.05$ using the column term of
$L_0$ only. For late row delays use two separate regions.

* At $X\ge 6e$ the delayed rows form an interval ending at rank
  $uX$, of mean rank at least $uX/2$. Thus $.9$ times that mean
  pays $e$ per delayed row. Integrating uses at most $.9L_{0,A}$.
* At $X<6e$ extend to the entire passage through these small row
  ranks and bound $A'\le uX$. Since
  $dt=h_0[(1-Y)dX+(1-X)dY]$,
  $$
   e\int_{\{X<6e\}} A'\,dt
       \le eu h_0\left(18e^2+\int_{\{X<6e\}}X\,dY\right).
  $$
  The first term is at most $2e^3$. For the second use the
  **pool splitting loss** of [identity (3)](../contacts/CONTACT.md).
  Its contribution to $J$ is at least
  $h_0\int_{\{X<6e\}}u^2 X(.75-X)^2\,dY/3$ after converting enlarged
  column increments to core increments. This covers the second term
  using less than $.001J$. These Stieltjes estimates use a single
  continuous path, including simultaneous changes. Any continuation
  after the first exhausted side has $dt=0$.

The inversion charges and pool charge still use less than $.9J$ in
total. This proves (5). Substitution in (4) yields
$$
 q\le F(u)-u^2 e^2/2+2e^3-.002P_B+.256I+eP+P^2/2
        -.1(J+L_0)-\Xi-C_{EE}.                               \tag{6}
$$
Since $u^2/2-2e>.0933$, this implies the displayed constants.
Take the supremum to get (1). All tests are on the binary limit,
so only upper limiting scores for finite sequences in that model
are asserted. No finite exact statement or fixed-prefix Betti
transfer is used. See [exact checks](completion9.py) and the [weighted and finite score corollaries](LIFT9.md).
