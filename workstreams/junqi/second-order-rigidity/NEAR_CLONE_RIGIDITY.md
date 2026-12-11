# Near-clone losses at the actual omission scale

All vertex masses are in whole-graph units and edge masses are unordered. Fix independent sides of masses $a,b=1-a$ with $.432\le a\le .433$. Write $W$ for the original cross-edge graphon, $D=\int_{A\times B}(1-W)$, and $V_W$ for the supremal ordered lifetime at that graphon over arbitrary interleavings. The extremal functional is the upper envelope over sequences with this cut limit; a finite sample of fixed size need not approximate it at a prescribed rate. [Ordered transfer and support purification](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)

## A marginal penalty without small column support

**PROVED — RESTRICTED CLASS, analytical; continuum.** Suppose $W>0$ almost everywhere on the cross. For $v\in B$ put $d(v)=\int_A(1-W(u,v))\,du$, and let $d^\downarrow$ denote its decreasing rearrangement on $[0,b]$. For *every* such original law,
$$
 F(a)-V_W\ \ge\ \frac{D^2}{2}
       +\frac12\int_0^b d^\downarrow(y)\min(y,1/8)^2\,dy.       \tag{N1}
$$
If $\operatorname{ess\,sup}_{u\in A}\int_B(1-W(u,v))\,dv\le1/20$, the cutoff $1/8$ may be increased to $1/4$. Neither assertion requires concentration of the union of the missing neighborhoods on $B$ or a common activation rank for different rows.

**Proof.** The support optimization identity allows every cross pair to be made present before the internal schedule. The original prefix and the intervening fills then have combined reward $(ab)^2/2-D^2/2$. The reward at an internal step is the original weight $W$ of the rectangle of endpoints with zero internal degree on their respective sides. This follows from completeness of the present cross. A positive-degree internally active vertex contributes a triangle witness at almost every original incident edge. In a finite realization it suffices to have one present internal neighbor.

For fixed interleaving of internal edge counts, give each side the ranking of its first internal activations. At radius $z=\sqrt{2i}$, where $i$ is that side's internal edge mass, the active vertices have mass at least $z$. Growing a nested clique in the ranking order uses just the first $z$ units of mass and preserves every originally inactive vertex. Activation ties may be split on an atomless extension. The replacement can only increase the positively weighted survivor objective. Alternatively perform the replacement first in finite active orders and pass to the continuum, with at most two endpoint vertices of discrepancy in clique size. Thus one may use nested cliques without fixing either vertex ranking or the side interleaving.

Let $t=1/8$ and let $x_0$ be the mass activated on side $A$ strictly before the $B$ radius reaches $t$. A path segment on $A$ at that boundary does not affect the integral through $t$. The full-biclique regret of this interleaving is at least $\gamma x_0$, with
$$
 \gamma=(2/5-t)\frac{3(b^2-a^2)}{16}.
$$
Indeed, on the $B$-radius interval $[t,2/5]$ the ironed priority is $3b^2/16$, since $2/5<3b/4$. Every early $A$ increment was scheduled before all these $B$ increments and has ironed priority at most $3a^2/16$. The integral of the wrongly ordered differences lower-bounds full-path regret. This follows by increasing the cumulative priority sums to the initial plateau on each side and comparing with the merge in decreasing priority order. [Pairwise path regret](../BIPARTITE_OPTIMUM.md)

For each $B$ event of radius $y\le t$, every unactivated $B$ vertex $v$ is missing original weight $d(v)$ relative to the full prefix. Omitted pairs already hidden by an activated $A$ endpoint have mass at most $M x_0$, with $M$ the maximum missing row mass on $A$. Integrating against $y\,dy$ through $t$ shows that the full-reference reward exceeds the weighted internal reward by at least
$$
 \frac12\int_B d(v)\min(\rho_B(v),t)^2\,dv-M x_0t^2/2 ,
$$
where $\rho_B$ is its uniform activation rank. Missing original credits outside this interval are nonnegative. For $t=1/8$, the inequality $\gamma\ge Mt^2/2$ follows from $b^2-a^2=1-2a\ge .134$ and $M\le b\le .568$. For $t=1/4$, the same inequality holds with $M\le1/20$. Add the full-path regret. The integral against the increasing rank cost is minimized by placing larger values of $d$ first. Layer cake proves this even with atoms and ties. This proves (N1). The truncation is what permits deficits to extend over the entire faster side. If instead all missing columns belong to a sufficiently short initial block after rearrangement, the earlier full-support formula gives an exact, untruncated integral. [Exact short-column formula (4a)](../exceptional-vertex-rigidity/SECOND_ORDER_RIGIDITY.md)

**Corollary (uniform near-clone diagonals).** Suppose all missing weights occur at vertices of $A$ in a set of mass $e>0$. Write $m=D/e$ for their mean missing mass on $B$. When $m\le1/8$,
$$
             F(a)-V_W\ \ge\ \frac{e^2m^2}{2}+\frac{em^3}{6}.  \tag{N2}
$$
In fact $d(v)\le e$ and $\int d=em$. The least rank-cost integral subject to this cap fills the first $m$ ranks to height $e$, by transferring mass downwards along the increasing cost. More generally, for any known column bound $0<C\le a$ and $r=D/C$, the extra term in (N1) is at least
$$
 C\left(\frac{\min(r,t)^3}{6}+\frac{(r-t)_+t^2}{2}\right).
$$
The constants in (N2) hold simultaneously as $e,m\downarrow0$, with no relative-rate assumption. Taking $e$ to be the actual support of the defective rows automatically quotients out complete clones. For $0<m\le1/8$ the bound is sharp as a supremum over full-support profiles at fixed $a,e,m$. Take deficit $\beta<1$ on the rectangle of side masses $e,m/\beta$, zero elsewhere. For $\beta$ sufficiently near one, $m/\beta$ satisfies condition (3) of the cited short-column formula: e.g. $m/\beta\le .14$ gives $(.14)^3/6 < (3b/4-.14)3(b^2-a^2)/16$. That formula gives additional loss $em^3/(6\beta^2)$. Let $\beta\uparrow1$ **through full-support laws**. At $m=0$ the biclique itself gives equality. This limiting argument does not identify the unrestricted value at the discontinuous binary endpoint.

## Structural zeroes together with fractional omissions

**PROVED — RESTRICTED CLASS, analytical; continuum.** Write $S=1_{W>0}$ and split the planted missing mass into $D_z=\int_{A\times B}(1-S)$ and $D_f=\int_{A\times B}(S-W)$. Whenever a binary theorem supplies $V_S\le F(a)-cD_z^2$, $c>0$, one has
$$
 V_W\ \le\ F(a)-cD_z^2-D_f^2/2
       \ \le\ F(a)-\frac{c}{1+2c}(D_z+D_f)^2.                 \tag{N3}
$$
The support-purification bound subtracts $D_f^2/2$ in unordered units. Completing that supported mass does not impose any chronology outside $S$. The second inequality is weighted Cauchy–Schwarz. Thus fractional omissions can have arbitrary support, size distribution and correlation with the genuine binary holes. For example this applies to the arbitrary binary hole patterns in the certified small support box and the separate rectangle intervals in this branch. The [maximum-degree theorem](MAXIMUM_MISSING_DEGREE.md) supplies $c=1/2$ even when this binary zero set has macroscopic projections onto both parts, if its two maximum missing degrees satisfy the stated asymmetric caps. Use the hypotheses of the corresponding binary theorem on the **zero set only**. [Local binary bounds](UNIFORM_LOCAL_RIGIDITY.md) · [Additional rectangle intervals](DELAYED_FILL_CHARGING.md)

Locally $B_*-F(a)\ge (a-\alpha_*)^2/5$ by the independently certified curvature near the optimizer. Moving $|a-\alpha_*|$ mass to prescribe the optimal split changes the candidate edit by at most this amount. Therefore (N3) implies a bound in $D_{\alpha_*}$ with coefficient $(5+(1+2c)/c)^{-1}$ throughout that curvature neighborhood. Formula (N1) gives the same aspect correction with $c/(1+2c)$ replaced by $1/2$ for full-support crosses. An artificial designation of extra exceptional vertices changes none of the quantities in (N1) or (N3). [Curvature bounds](../exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md)
