# H46 + H47 · Sorted deletion with a reserve for odd edges

## A test cut theorem with no individual row condition

Let a triangle-free designated prefix have any cut $A,B$, with
$a=|A|\in[.4996,.5004]$, $b=1-a$. Write $w(i)$ for the original
omission fraction of row $i$ across $B$. Assume
$$
 \int_A w(i)\,di\le R=.0206,\qquad
 \int_A (1-W(i,j))\,di\le .045a\quad\text{on a.e. column }j.   \tag{1}
$$
Allow internal originals and arbitrary overlaps. Then
$$
                       C-V_W>6\cdot10^{-9}.                   \tag{2}
$$
This is **CLOSED-GLOBAL**. There is no bound on the mass of the
low-degree tail in the assumptions. In the Focus 2 density band,
one sufficient replacement for the first test is internal original
mass at most $.00036$. Indeed
$\int_A w=(ab-h+I_{\rm initial})/b\le(.25-.24007+.00036)/.4996
<.0206$. The column condition still matters.

## One ordering and one deletion

Use the nine rows below, starting at $e_0=0$. The deleted masses
are in whole-space units. The last three columns are outward bounds
on the retained normalized parameters.

| $1000 e_j$ | $480 k_j$ | $480 l$ | $10^4\alpha$ | $10^4 D$ |
|---:|---:|---:|---|---:|
|12|300|23|4935–4944|413|
|18|283|23|4904–4913|273|
|22|268|23|4883–4892|201|
|26|246|23|4862–4871|155|
|30|226|23|4841–4850|113|
|33|196|24|4825–4834|73|
|36|172|24|4809–4818|47|
|38|144|24|4798–4807|24|
|40|130|24|4787–4796|11|

Sort rows by decreasing $w$, resolving ties diffusely. Take the
first $j$ with $|\{w>k_j\}|\le e_j$. It exists since failure
through $j$ forces spending more than
$S_j=\sum_{i\le j}(e_i-e_{i-1})k_i$ on the first $e_j$ rows,
and $S_9=991/48000>R$. Use $S_0=0$. Delete exactly the first
$e=e_j$ rows. The remaining fraction of holes in the crossing
rectangle satisfies
$$
 \kappa\le\min\left(\frac R{.4996},
             \frac{R-S_{j-1}}{.4996-e}\right)\le D .
$$

The first estimate uses nonincrease of the mean, the second
uses only the disjoint bands preceding the successful rank.
With $c=1-e$, the smaller retained mass is $\alpha=(a-e)/c$
since $e>.0008$. Row omissions are at most $k=k_j$, column
omissions at most $.045\cdot .4996/(.4996-e)\le l$.

## Paying the internal originals before using the profile

Work on the normalized retained graph. Let $[a_0,A_0]$ be the
displayed enclosure of $\alpha$, $z_0=a_0(1-a_0)$,
$H_0=z_0(1-D)$. No column originals are possible by $l<1/2$.
If $k<1/2$, no row originals are possible either. Use
[the shared strip clock (3)](TAIL9.md) directly with lower
omission zero, obtaining an upper $U$.

If $k\ge1/2$, first demote retained internal originals of mass
$I$. By [the dynamic stock (1) and crossing price P](ODD9_GRID.md)
their entire contribution after demotion costs at most
$$
 I_0(1/2-2H_0-I_0/2)+\tfrac1{20}\int_{\rm holes}p_f\,df,\qquad
 I_0=\frac{(.5D)^2}{4k(1-k)} .
$$
Indeed $I\le I_0<1/2-2H_0$ by $\alpha\le.5$ and the scalar
checks. The crossing route has load at most
$l\alpha/(1-\alpha)\le1/20$. The same proof covers $k=1/2$.
Thus add just the scalar fee to the clock upper and keep $19/20$
of the negative fill debit in its calculation. The absolute fill
clock in [H47](TAIL9.md) is essential here. With $M$ the relative
unfilled mass use $v=1-M/D$, including the preliminary interval at
zero radii where the dead lower is zero. In the negative multiplier
round $19D/20$ down to the next multiple of $10^{-4}$ or keep it
if exact. All other terms retain $D$. This gives $U$ also in
the nonproper case.

The [integer reader](joint9.py) uses 480 radius and 120 fill
intervals with H47 interpolation, including all incident faces,
and signed endpoint selection. The extended strip numerator is
at most $480\cdot10^7\cdot413\cdot480^2\cdot120^2<10^{23}$
in signed 128-bit arithmetic, covering also the first cell's
$D>.040$. All other [R7 bounds](../round-7/FOCUS7_CLOCK.md#integer-bounds)
apply as in H47. The [log](certificates/joint9.log) gives the
exact terminal potential, fee and final $U$ rounded up to $10^{-15}$.
No extra time discretization error enters these inequalities.

## A prefix credit on two or more deleted labels

Write $P$ for the original mass touching deleted vertices in
the **initial** graph. Even just the deleted rows against all
columns give $P\ge P_0=.4996(e-R)_+$. For the reweighting of
[Round V](../round-5/UNIFORM_DELETION.md) use multiplier $v=1.001$
on the deleted vertices. The no-deleted-label contribution is at
most $c^4U$ by restricting the actual order, while terms with at
least two deleted labels include the original-original term
$P^2/2$. Indeed two independent such originals have disjoint
labels almost surely. Hence
$$
 (c+ev)^4 C\ge v q-(v-1)c^4U+v(v-1)P_0^2/2.
$$
This last term matters on the final band. It uses only the
gain over multiplying those contributions by $v$. The odd-edge
fee concerned the retained term alone. By $v>(c+ev)^4$ and
$B_-=.04372729422144104836<C$ we obtain
$$
 C-q\ge
 \frac{[v-(c+ev)^4]B_--(v-1)c^4U}{v}+(v-1)P_0^2/2 .
$$
The minimum of the nine rational right sides exceeds
$6\cdot10^{-9}$, proving (2) by taking a supremum. This argument
uses one deletion throughout each history and requires no
extremizer existence. It uses the same marked sampling assumptions
as H46 and H47. The slope comparison with $C$ gives no direct
all-order upper by $B_*$ on this full domain.

## Leaving a small exceptional set on either side

Suppose removal of **some** set of mass $\nu\le1/2500$ leaves a
normalized prefix satisfying (1) and the aspect hypothesis. Then
$$
                            C-V_W>2\cdot10^{-9}.               \tag{3}
$$
The exceptional set can have any legally allowed incident originals.
Apply the successful band choice in the normalized remainder, but
use a **single multiplier** on the union of both deletions. In the
last formula for $C-q$ replace $c$ by $(1-\nu)c$, $e$ by
$1-(1-\nu)c$, and $P_0$ by $(1-\nu)^2 P_0$ since the counted
originals lie entirely in the first remainder. The coefficient
on $C$ is still positive. These new bounds are smallest at
$\nu=.0004$. Indeed, with $t$ the combined deleted mass, the
derivative of the first term is
$$
 \frac{4(v-1)}v\big[(1-t)^3U-(1+(v-1)t)^3 B_-\big]<0
$$
since $U<B_-$ throughout, and the prefix correction cannot increase.
The exact minimum at that endpoint is in the same receipt.
Applying a second perturbation to an already global gap would lose
the retained score information used here.

In particular, on **any** Focus 2 signature one can exclude global
attainment if some cut has
$$
 .4996\le a\le.50019,\qquad I_{\rm initial}\le .00035,\qquad
 |\{j\in B:\text{cross omission at }j>.045a\}|\le .0004 .
$$
Remove just those columns. The retained normalized row mass is in
$[.4996,.5004]$ and the surviving column condition is unchanged in
relative units. The remaining normalized integral of row omissions
is at most
$$
 \frac{.25-.24007+.00035}{(.49981-.0004)(1-.0004)}<.0206 .
$$
There is no bound on individual omissions in the exceptional
column set or anywhere on the row side. This conclusion is
independent of whether low rows use the same columns.
