# H39 · Paying for two witness families on one death order

This is a fixed binary prefix result in the [rank model](../round-6/DEATH_RANK_DUAL.md).
All pair masses are unordered. Test a **single** feasible $(r,p)$, with
uniform original ranks in $[0,h]$, suffix prices there and original
prices zero. Each original $g=ij$ requires
$r_g\le\max(p_{ik},p_{jk})$ for almost every third label $k$.
A strict reduction in total price improves the rank objective.
At a joint optimizer it is impossible. For a trial chronology one
compares against the guaranteed score $h^2/2+h(1/2-h)-\int p$,
which equals the score for the exact representation at attainment.
We use [H38 §§1–2](../round-7/RANK7.md) for the latter assertion
and the secondary minimizer. No unrestricted root stationarity is needed.

## 1. Exact cost of a common demotion

Fix $0\le u<v\le h$ with no price atoms at the endpoints except
possibly zero. Ignore price zero. In the rank window $(u,v)$ write
$Z=\{u<p<v\}$ and take any measurable $X\subset Z$.
Write $A_X$ for the window originals on which a positive measure
of third labels have **all** their eligible legs in $X$, where
a leg is eligible if its price is at least $r_g$. This uses an
integral of an indicator, never a point selected from a null fiber.
Let $A_X\subseteq A$ within the window, and let $B$ be the rest.
Stably move $A$ to the low end (earlier death), in increasing rank
order, then $B$. Use $a(s)=|A\cap\{r\le s\}|$, $b(s)=s-u-a(s)$
on the window. Replace the ranks on the two blocks and the prices by
$$
 r'_A=u+a(r),\quad r'_B=u+|A|+b(r),\qquad
 p'_X=u+a(p),\quad p'_{Z\setminus X}=u+|A|+b(p).               \tag{1}
$$
Keep all other coordinates. Restricted rank measures are atomless,
so the two quantiles concatenate to a uniform rank. On $A$ any
formerly eligible leg suffices. On $B$ almost every list has an
eligible leg outside $X$, at which the upper map in (1) or an
unchanged price above the window suffices. Outside the window no
new violation is possible. Thus an exact **guaranteed saving** is
$$
 S(X,A)=\int_X b(p)\,de-\int_{Z\setminus X}(|A|-a(p))\,de
 =\int_X(p-u)\,de-\int_A K_X(r_g)\,dg,                        \tag{2}
$$
$$
 K_X(s)=|X\cap\{p\ge s\}|+|(Z\setminus X)\cap\{p<s\}|.
$$
The second equality is Fubini. $A_X$ maximizes this guarantee.
At a primary optimizer $S\le0$. At equality the new pair is also
optimal. At a secondary minimizer one must then have
$\int_E\max_{i\in e} T'_i\ge\int_E\max_{i\in e} T_i$, using the
essential last incident rank before and after (1) and zero on
empty fibers. Both price integrals are equal and the advance is
the cap integral minus the price integral. This is an additional
test only at equality. Clipping prices after (1) can give more
improvement, so failure of strict positivity never proves optimality.

## 2. A forbidden overlap and simultaneous windows

Suppose all originals in the window cross a fixed coloring, as
on [the common terminal cut](../round-7/ODD7.md) under its hypotheses.
Take internal $X$ and crossing $Y$ in $Z$. With
$D=A_X\cap A_Y$ put $T=A_{X\cup Y}\setminus(A_X\cup A_Y)$.
The $D$ originals have two single-moving-leg obstructions, possibly
using completely different third labels. $T$ needs joint service.
The union pays for $D$ once and includes $T$. In particular if
$Z$ has positive mass put
$$
 d_X=|A_X|-|Z|^{-1}\int_X(p-u)\,de,\qquad d_Y\text{ similarly}.
$$
Then every optimizer satisfies
$$
          |D|\le |T|+d_X+d_Y.                                  \tag{3}
$$
Indeed $K\le |Z|$ in (2). A strict reverse inequality improves
the score by at least $|Z|$ times its excess. Even equality requires
$K_{X\cup Y}(r)=|Z|$ a.e. on the forced union. Thus, for example,
positive double mass with no joint-only mass and with the two
individual budgets tight is impossible. If either side of the
window contains unclaimed lower-price savings, use (2) directly.
One can also restrict either event type to a spatial block. These
are finite-width statements. The forward double fraction from
[H34](../round-7/RIGHT7.md) by itself gives neither $T$ nor $K$.

For simultaneous changes across overlapping windows, choose any
measurable lowered prices $0\le l_e\le p_e$, zero on originals.
For instance take the minimum of a countable family of proposed
cuts. Put
$$
 s_g=\min(r_g,\operatorname{ess\,inf}_k\max(l_{ik},l_{jk})),\quad
 A(t)=|\{g:s_g\le t<r_g\}|.
$$
Replace ranks by uniform quantiles of $s$, splitting ties in the old
rank order. Atoms are countable and each restricted old rank has no
atoms. Give events price $l_e+A(l_e)$, the inclusive CDF of $s$ at
$l_e$. On triples at least one leg reaches $s_g$. If this is only
a zero-price original, the other leg is a suffix leg reaching zero
by triangle-freeness. Thus the construction is feasible even at
zero. The saving is exactly
$$
              \int_E(p_e-l_e)\,de-\int_E A(l_e)\,de.          \tag{4}
$$
This charges the union of pushed originals at the **new** price
measure, including atoms. Using an old price density, summing over
separate proposals, or charging only at the old price misses this
coupling. Both (2) and (4) work for singular continuous death laws.
For a single clip to $u$, one can use the conservative deadlines
$u$ on $A_X$ and unchanged deadlines elsewhere in (4). Formula (1)
additionally uses the internal order of the moved block.

The [isolate theorem](DOUBLE8_EXAMPLE.md) gives a strict application
of the exchange and a limitation on any attempt to eliminate all
positive double mass.

## 3. A strictly joint test even when separate exchanges are neutral

Use $F_R(s)=|R\cap\{p<s\}|$ for any event set $R\subset Z$,
$S_X=S(X,A_X)$, and similarly for $Y$ and $X\cup Y$. For
the disjoint pools of §2 one obtains the **exact** cross term
$$
\begin{aligned}
 S_{X\cup Y}-S_X-S_Y
  ={}&\int_D F_Z(r_g)\,dg-\int_T K_{X\cup Y}(r_g)\,dg\\
   &+\int_{A_X\setminus D}(2F_Y(r_g)-|Y|)\,dg
    +\int_{A_Y\setminus D}(2F_X(r_g)-|X|)\,dg .               \tag{5}
\end{aligned}
$$
Indeed $K_R=F_Z+|R|-2F_R$. The gross savings add and the costs
split over the four disjoint sets as displayed. This keeps the
effect of changing the service order of the other pool.

For example, at a joint optimum suppose at least half of $Y$
is priced below almost every rank in $A_X\setminus D$ and the
reverse condition holds on $A_Y\setminus D$. For $u<s<v$,
$$
       |D\cap\{r\ge s\}|\,F_Z(s)
         \le -S_X-S_Y+|Z||T| .                                \tag{6}
$$
By full price support $F_Z(s)>0$. With two neutral exchanges
and no joint-only block this precludes **any** positive overlap
by taking $s\downarrow u$. Either individual exchange could have
passed an equality check. More generally (5) measures exactly how
far from neutrality the separate tests may be for a simultaneous
strict improvement.

There is also a strict refinement of (3) without any median
assumptions. Write $A=A_{X\cup Y}$. Reduce its right hand side
by
$$
        |Z|^{-1}\int_Z\min\{a(p),|A|-a(p)\}\,de .
$$
For each event, the integral of $|Z|-K_{X\cup Y}$ over $A$
counts one of these two sides of the rank cut in its Fubini
expansion. This proves the refinement. If $|A|>0$ the reduction
is strictly positive since $a$ is continuous and the price law
charges every open interval. This gives a quantitative cost for
spread over distinct price windows even at singular times.

## 4. A continuous history on which both individual switches lose

Here is a proper binary prefix and a **trial** order with strict
inequalities in opposite directions for the two individual switches
and their union. All three switched histories use exactly rule (1).
Set $t=1/10$. Take disjoint complete components $P_iQ_i$, $i=0,1$,
with row masses $2t,2t$ and column masses $q_0=3t,q_1=2t$.
The remaining mass $t$ is an independent isolate set $L$, colored
with the columns. Thus $h=10t^2$.

Use uniform vertex order within each population. First retire
$t$ of $P_0$, then $t$ of $P_1$, then the remaining four groups
in parallel at the same relative speed through their residual
mass. Equivalently use the common quantile within each remainder
to order them together. Give each vertex the cumulative mass
of originals with a retired endpoint at its retirement, denoted
by $T_i$ here with $i$ a vertex. Give each original the lesser
of its endpoints' values. The minimum retirement quantile has no
atoms, so these ranks are uniform, and every nonisolated vertex
has positive remaining opposite mass at almost every retirement.
Prices are as follows.

* Within a component price each internal event at the larger $T$.
* From $L$ to rows use the row $T$, to columns use zero, and
  within $L$ use zero.
* Between components use $v+(h-v)\max(T_i,T_j)/h$, where
  $v=t(q_0+q_1)$. These prices dominate both ranks and are
  strictly above $v$ a.e.

This is feasible by the triangle test. Price sorting has exact
rank credit. Indeed for a.e. original, in the part of its first
retired endpoint there is positive mass of earlier vertices
giving an internal witness at exactly its rank with the other
leg original. All positive price levels are atomless in aggregate.

Use $(0,v)$ as the window. Write $R_i$ for the initial $t$ rows
of $P_i$. Its two blocks of originals are $R_i\times Q_i$ in
increasing order. Its only positive event families are internal
$R_i^2$ in unordered units and $R_i\times L$. Take $X$ the
internal family for $i=1$, $Y$ its isolate family. In all three
switches $A_X=A_Y=A_{X\cup Y}=R_1\times Q_1$. Earlier rows in
$R_1$ give strict internal witnesses, isolates give strict
crossing witnesses, and neither moving family touches the other
component. Thus the whole second block has double witnesses.

The gross benefit after moving that block down is $tq_0$ per
selected event. The common cost from events of the first block
is $tq_1\cdot 3t^2/2$. If $Y$ stays upstairs the extra cost
is $q_1t\int_0^t(t-s)\,ds$. If $X$ stays upstairs it is
$q_1\int_0^t s(t-s)\,ds$. Consequently
$$
 S_X=-5q_1t^3/4,\qquad S_Y=-q_1t^3/6,\qquad
 S_{X\cup Y}=3q_1t^3/4=.00015 .
$$
The rank savings here are the actual score changes for these
three sorted price lists. In the moved block the selected family
still witnesses every rank on a positive fiber. The other block
retains both its witnesses at its new ranks. Later ranks still
have their earlier same-part witnesses with unchanged prices
on those internal pairs. For a.e. original its rank avoids any
price atom, even though an unselected family can now tie. Thus
death occurs exactly at the mass of strictly cheaper prices, and
integration gives the rank score. This is a comparison of specified
chronologies, with no claim of optimality after a switch. The
[reader](double8.py) also checks (1)–(5) on finite unit ranks,
where no conclusion about the continuum follows by enumeration.
