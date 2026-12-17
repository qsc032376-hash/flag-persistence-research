# J1: a common rank for a core with holes, and a 4/3 score gate

All scores here are limiting designated-original lifetime scores, not finite Betti totals. Inputs are the previous J1 package's MAX_HOLE_2_PERCENT, MACRO_BIREGULAR, SUPERLINEAR_GATE and OPTIMIZED_GATE; Junqi's CORE_ORDER_STABILITY, EFFECTIVE_ROOT_CLOCK, IDEAL_ROOT_MODULUS at 7c808e7 supply the pooling notation, forbidden-interval repair and ideal-star bound used there. We work with the actual four-ordinary credits (including suppression by all roots). The estimates are deterministic for atomless ordered limits, or for subsequential large finite schedules with vanishing collision errors. Entry ranks use an atomless tie-break as in EFFECTIVE_ROOT_CLOCK.

**Claim.** In ordinary units assume $a+b=1$, $.432\le a\le.433$, both relative omission caps are $.02$, ordinary missing mass $D$, and $R=F(a)-D^2/2-P_0$. When $R\le10^{-8}$ there are two fixed vertex ranks common to all exterior roots such that the integrated symmetric difference of the live ordinary mask and the nested inactive rectangles at the **actual** radii is at most $4\cdot10^6 R$ (in absolute ordinary pair units). The actual radii are uniformly within $10R^{1/4}$ of the ideal radii on the same internal clock. For each typical root, at every clock cut its simultaneous advance beyond the two **ideal** radii, measured by the smaller of the two contacted masses beyond the ranks, is at most $35R^{1/4}$. In particular for all $R$,
$$
 J\le4F(a)-aF'(a)+|F'(a)|+85R^{1/4}+8\sqrt D.                 \tag{1}
$$
The ranks, not the individually repaired star orders, are common. This does not assert joint realizability of the repaired stars.

## Radial synchronization

Here only use **absolute** radii $p,q$ with $ds=p\,dp+q\,dq$, and subscript $*$ for the optimal clock. In the two-cap proof the fill debit pays the early, central and paid-tail overrun, and the premature-tail overrun consumes less than $.9I$ of the pooled inversion cost. The pooling terms are untouched. Thus $I\le10R$ and $\int M\,ds\le40R/(ab)$ by SUPERLINEAR_GATE (here $M$ is the relative current hole mass). A cut with one relative radius $>.95$ and the other $<.7$ reverses the rectangle $[.7,.75]\times[.9,.95]$ or its reflection. By the exact integral in MAX_HOLE_2_PERCENT this gives $I>ab\cdot.000122/5>10^{-7}$. Hence there is no such cut. Now $I+\int H_a(p)\,dq\le R$ with $H_a(p)=p(3a/4-p)^2/3$ through $3a/4$, zero thereafter.

At a fixed $s$ put $z=|p-p_*|$, $w=|q-q_*|$. The opposite-corner rectangle and the row bound give $I\ge .02 z w^2$: on the intervening $p$-rows the boundary displacement is at least $w$. Also $2az\ge w^2$, $2bw\ge z^2$, so $w\le3R^{1/4}$. If $p+p_*\ge.1$ then $w\ge .087z$, hence $z\le10R^{1/4}$. Otherwise both $p$ coordinates are below $.1$ on the initial pool, where the optimal row height is $y_0$. If $p<p_*$ then $q_*=y_0$, and rows $[.1,.2]$ overshoot by at least $w$. If $p>p_*$ then $q\le y_0-w$. Either rows $[.1,.2]$ undershoot by at least $w/2$ or the actual path increases $q$ by at least $w/2$ while its first coordinate lies in $[p,.2]$, using the left limit at $.2$. The first alternatives give $I\ge .0005 w^2$; the last gives $\int H_a\,dq\ge z(.124)^2 w/6$. All imply the claimed radial bound.

## Current live mask and the switch of ranks

From now on $x=p/a,y=q/b,U=1-x,V=1-y$ are **relative**. Let $\ell$ denote the relative live original mask mass, $C=UV-\ell+4M$. Then $\int C\,ds\le(1+160)R/(ab)\le671R$ by the prefix/fill and path comparison. We show $C\ge0$ while bounding the mask pointwise.

In the central region $U,V\ge.05$ let $x+t_A,y+t_B$ be the positive internal-degree support masses. Write $L_A$ for live mass meeting active A. By the weighted missing-incidence calculation of MAX_HOLE_2_PERCENT, $L_A\le .04t_A+M$ (the exact multiplier before bounding by 1 is $\sqrt{(x+t_A)^2-x^2}/(x+t_A)$). If $x\ge.5$, the weak mass (positive internal degree $\le.02$) is at most $1.1t_A$, giving $L_A\le.022t_A$ since strong vertices are dead; similarly on B. Consequently, putting $S=Vt_A+Ut_B$,
$$
 C\ge .06S+2M.
$$
Indeed $Vt_A+Ut_B-t_At_B\ge S/2$; the charges $.04(t_A+t_B)$ are at most $.88$ of the left side if one residual is at least $.5$, by the corner test $.04(1/U+1/V)\le.88$. Otherwise use $.022$ on both sides.

In the tail (one residual below $.05$) both radii are at least $.7$. Let $X,Y$ be the strong masses (relative internal degree $>.02$), $U'=1-X,V'=1-Y$, $H=U'V'-\ell\ge0$. Put $m_A=\int_{d\le.02}d$ for the weak total internal degree, $g_A=(X-x)_+, z_A=(x-X)_+$, and similarly on B. Then
$$
 m_A V'\le.02H+M,\quad z_A\le1.5m_A,\quad m_A\le.02U',\quad z_A\le.031U.
$$
For the first bound integrate degree times missing live capacity over weak rows. Degree times live row mass integrates to at most $M$: at a live cross pair the opposite column currently misses every internal neighbor of the row. For the second, $x^2\le X^2+2m_A$ gives $X\ge\sqrt{.49-.04}$; the last follows by substitution. Put $S'=Vg_A+Ug_B$. Then
$$
 V z_A+U z_B\le .06H+3M+.031S',\qquad
 C\ge .469 S'+.94H+M .
$$
Indeed $z_A V\le1.5m_A V'+.031U g_B$ and similarly for B. If both deficits are positive use $U'V'-UV\le z_A V'+z_B U'\le .06H+3M$ directly. Otherwise expand $UV-U'V'\ge S'/2 -V z_A-U z_B$. Hence also $V(g_A+m_A)\le 3.3C$ by $m_A V\le .02H+M+.021 U g_B$.

Choose a switch separately on each side in the relative radius interval $[.5,.7]$. These intervals are central except possibly their endpoints. Their clock length is at least $.432^2\cdot.12$, so each has a cut where the weak mass $\delta_A$ or $\delta_B$ is at most $1.1\cdot671R/(.06\cdot.05\cdot.432^2\cdot.12)\le11.1\cdot10^6 R$. Rank the strong vertices at this switch first, **in order of their first positive activation**. Rank all others next by first strong entry. Before the switch the first $x$ ranks therefore miss at most $\delta_A$ of being inside the active set (the already active vertices omitted from the first group are weak at the switch). After the switch the strong set is an initial interval. In the central region after switching, $z_A\le.1t_A$, since weak mass is at most $1.1t_A$. These statements hold almost everywhere, with arbitrary tie-breaking, also on flats of the clock.

In the central region the part of the live mask outside the last $U,V$ ranks is at most
$$
 L_A+L_B+.1 S+\delta_A+\delta_B\le16 C+\delta_A+\delta_B.
$$
For this bound partition the live pairs meeting either active set first; among pairs with both endpoints inactive, a misplaced A row costs at most $V$, and similarly on B. In the tail the corresponding outside mass is at most $z_A V'+z_B U'\le .06H+3M\le 4C$. The relative symmetric difference is $UV-\ell$ plus twice the outside mass, proving the asserted integrated estimate since $ab\le1/4$ and clock length is at most $.26$.

## Root control and score

For a typical root let $P_A,P_B$ denote **absolute** contacted masses beyond the actual ranks. Their rectangle is uncredited. In the central region discard up to $a\delta_A,b\delta_B$ from these sets as follows: the rank-cut rectangle may miss live pairs inside the first $x,y$ ranks because some inactive rows or columns lie there. To bound its uncredited area without charging an additive switch error, compare instead with the inactive rectangle directly. Before switching the actual advance set can have at most $t_A+\delta_A$ active mass in relative units; afterwards at most $t_A+.1t_A$. Thus the product of the two advances reduced by the switch errors is bounded by the uncredited inactive area plus $1.1S$ in relative units. That uncredited inactive area is at most $UV-\ell+L_A+L_B-(S-t_A t_B)\le C$ by the central corner estimate. Consequently
$$
 \int (P_A-a\delta_A)_+(P_B-b\delta_B)_+\,ds\le 20ab\int C\,ds .
$$
The tail also satisfies this since its entire uncredited rank-rectangle area is at most $5C$. A minimum reduced advance $w$ persists at half height over the next $w^2/8$ time units by monotonicity of contacts and radial capacity. This much clock remains since both residuals in absolute units are at least $w$. Hence $w\le18.2R^{1/4}$ by $32\cdot20\cdot671/4<18.2^4$. Adding back at most $.568\cdot11.1\cdot10^6R\le6.31R^{1/4}$ and the radial error gives the claim by $18.2+6.31+10<35$.

For root-original credit let $w_A=t_A$ centrally and $w_A=g_A+m_A$ in the tail. We have $\int w_A^2 ds\le320000R$ on either side. Centrally use $t_A^2\le C/(.05\cdot.06)$. In the tail $w_A\le1.021U$, $Vw_A\le3.3C$. Where $V\ge.026U$ this suffices. Else $bV<.035aU$; the two wrong-priority rectangles in CORE_ORDER_STABILITY (4), with $\eta=.035,\beta=3a/16$, give $\int U^2 ds\le[8b/\beta+2a/(.035\beta)]I/a^2\le3000R$. The exchanged inequality is at least as strong.

Actually live originals inside the first $x$ ranks have relative mass at most $1.65\sqrt{w_A}+\delta_A$. Centrally those in the active set form an independent set, of squared mass at most $(x+t_A)^2-x^2\le2t_A$, and the remainder is at most $.1t_A+\delta_A$. In the tail the strong part has squared mass at most $X^2-x^2+2m_A\le2w_A$ and the remainder at most $1.5m_A\le1.5\sqrt{.02w_A}$. Replacing the radius by the ideal radius costs the uniform radial error. Thus the integrated absolute live-original excess on either side is at most
$$
 [.568\cdot1.65\cdot.26^{3/4}\cdot320000^{1/4}+.26(6.31+10)]R^{1/4}\le14R^{1/4}.
$$
Apply the same forbidden-interval repair as SUPERLINEAR_GATE with $\xi=35R^{1/4}$ and opposite threshold $\sqrt D$. Delayed-contact loss is at most $(4\xi+\sqrt D)ab$, demotion loss at most $.26(2\xi+\sqrt D)$, passage to ideal contact slots at most $10R^{1/4}+4D$ since $C\ge0$ at the contact states too. Original credits at fills and after repaired opposite contacts cost at most $D+\sqrt D$. Together $35+18.2+10+14<85$, giving (1). At zero use positive upper bounds tending to zero, or the zero-error rank construction above. For $R>10^{-8}$ the crude $J\le1/2$ suffices.

Finally run OPTIMIZED_GATE's economical cut unchanged. Maximizing $-R+85tR^{1/4}$ gives $3(85t/4)^{4/3}$. For $\sigma<10^{-11}$ in the near-split branch the error beyond $B_*-.1s^2$ ($s=D_*$ here) is at most
$$
 (.3\cdot450^2+6\cdot234^2)\sigma^2+3(85\cdot234\sigma/4)^{4/3}+16\cdot234\sigma^{3/2}.
$$
For larger $\sigma$ use $40\sigma$. Hence on the full designated domain
$$
 q_{\rm score}\le B_*-.1D_*^2+270000\sigma^{4/3}.
$$
In particular $\sigma\le6\cdot10^{-6}D_*^{3/2}$ gives loss at least $.068D_*^2$. This is a necessary gate for scores near $B_*$ (and hence near $C_*\ge B_*$), not a proof that $C_*=B_*$.

## Sharpness of the common-clock radial exponent

The $1/4$ in the uniform radial bound cannot be improved in general, even with no holes or roots. Take actual nested clique orders on the complete core with row boundary
$Y_\epsilon(p)=\max\{y_0+\epsilon,Y_*(p)\}$, $\epsilon>0$ small. Neither initial pool splits, so only the inversion cost contributes to regret. On the initial A plateau of width $3a/4$ this cost is exactly $(3a/4)[(2y_0-b)\epsilon^2/2+\epsilon^3/3]$. Beyond it the altered width is $O(\epsilon)$ since the right derivative of $Y_*$ at $3a/4$ is $a/[2(2y_0-b)]>0$, hence that part costs $O(\epsilon^3)$. At clock $(y_0+\epsilon)^2/2$ the actual A radius is zero while the ideal one is $\sqrt{2y_0\epsilon+\epsilon^2}$. Their difference is $\Theta(R^{1/4})$. This example does not assert sharpness for the root-score error or the global $4/3$ gate.
