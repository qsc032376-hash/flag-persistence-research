# J1 — A superlinear triple-error comparison on arbitrary orders

Let `q` be the limiting designated-original lifetime score, on a triangle-free original prefix with any admissible suffix. Write $h$ for unordered original mass, $Q$ for the second normalized degree moment, $\sigma=h-Q$ for unordered one-edge triple mass and $s=D_*$ for actual unordered edit distance to a spanning complete biclique of smaller mass $\alpha_*$. Then

$$
 q\le B_*-\tfrac1{10}s^2+150000\,\sigma^{8/7}.                  \tag{1}
$$

In particular **$\sigma\le 10^{-6}s^{7/4}$ implies $q\le B_*-0.075s^2$**, also on $s\ge\rho$ with $\sigma\le10^{-6}\rho^{7/4}$ and loss $0.075\rho^2$. This extends rather than replaces the $\rho^2/1000$ cutoff of PR9 (larger allowed $\sigma$ when $\rho<10^{-12}$). For near attainment $q\ge B_*-\epsilon$, the actual edit obeys $s^2\le10\epsilon+1500000\sigma^{8/7}$. There is no condition on the number of roots, the ratio of ordinary holes to root mass, or the ordering of the suffix. This does not exclude larger $\sigma$ at the same $s$ or solve the global problem.

References below in Junqi's tree are relative to [workstreams/junqi at 7c808e7](https://github.com/qsc032376-hash/flag-persistence-research/tree/7c808e7/workstreams/junqi). The local companion input is **MAX_HOLE_2_PERCENT.md** with **MACRO_BIREGULAR.md** (the activity and premature-tail estimates). This is an analytical deduction from those estimates, not a formal verification.

## 1. Unused inversion and fill budgets on the trimmed core

Normalize the surviving ordinary core to mass one. Assume $a\in[.432,.433]$, $b=1-a$, maximum cross omissions at most .02 of the opposite side on each side, and let $D$ be its absolute missing area. Sort ordinary originals first within the triangle-free prefix as in EFFECTIVE_SIGNED_SQUARE. Let $P_0$ be the actual four-ordinary credit including any suppressions by exterior roots, and $R=F(a)-D^2/2-P_0$. Use **absolute** internal radii $x,y$ and clock $ds'=x\,dx+y\,dy$; let $M$ be absolute current unfilled cross area, $I$ the absolute pooled inversion cost from second-order-rigidity/CORE_ORDER_STABILITY. We need
$$
 I\le 10R,\qquad \int M\,ds'\le40R.                               \tag{2}
$$
Indeed in MAX_HOLE_2_PERCENT, $z=\max(x/a,y/b)$, and the dead fraction at a fill is $W\ge .96z$. The early, central, and paid-tail charges there use at most $.97$ of each fill debit $abW$ per **absolute** hole (in the note's relative comparison the exposure and debit both have the matching normalization). The three ratios are bounded by
$$
 \frac{.52/8}{.24\cdot.96},\quad
 \frac{.07\cdot.52}{.24\cdot.96/4},\quad
 \frac{.07\cdot.52+1.22(.375\cdot.36+.05\cdot.16)}{.24\cdot.96\cdot.95}.
$$
The unpaid premature-tail charge uses at most $.000105/.000122<.9$ of the pooled inversion cost when present: its reversed rectangle has the stated priority gap. Both quantities there were divided by $ab$. Thus $R\ge .1 I+.03ab\int W\,d(-M)$; additional root witnesses cannot increase the ordinary score. Finally $s'\le .26z^2$, so Fubini gives $\int M\,ds'=\int s'\,d(-M)\le40R$.

## 2. Projection paid by regret, not by the initial holes

For each typical root, let $J$ be its one-root credit in ordinary units. We prove
$$
 J\le4F(a)-aF'(a)+|F'(a)|+70R^{1/8}+8\sqrt D.                 \tag{3}
$$
Use the heavy-rank construction of effective-local-radius/EFFECTIVE_ROOT_CLOCK, with the following changes. Write $0<R\le1$ (a positive upper bound tending to zero suffices at zero), $\eta=\sqrt R$, and $K(s')=\max(|x-x_*|,|y-y_*|)$ for the optimal radii at the same clock. By the row inequality, the area $T$ between the two monotone paths is at most $\sqrt{2aI/.04}\le15\sqrt R$. The opposite-corner rectangle gives $\sup K\le 6R^{1/6}$. More importantly,
$$
 \int K\,ds'\le T\le15\sqrt R:
$$
in polar coordinates area is $ds'\,d\theta$, and the coordinate displacement is bounded by angular displacement since the radius is at most one.

Call vertices with current internal degree $>\eta$ heavy and rank by entry as in the cited projection. Let $X_A,X_B$ be their masses and $g_A=(X_A-x)_+$, $d_A=(x-X_A)_+$, with analogous notation on $B$. Capacity gives $x^2\le X_A^2+2a\eta$. Thus $d_A\le K$ when $x_*=0$ and otherwise $d_A\le2K+4\eta/x_*$ by splitting at $x=x_*/2$. The integral of $1/x_*$ on $x_*>0$ is at most $a+.26/(3a/4)<1.5$, by the initial pure-$A$ growth followed by $x_*\ge 3a/4$. For $y_*$ the same bound uses $b+.26/.49$. Therefore $\int d_A\,ds',\int d_B\,ds'\le36\sqrt R$.

Put $u=a-x,v=b-y,L=uv$. Let $P_A,P_B$ be the root's contacted masses outside the heavy sets. The ordinary live mass at an internal cut is at most
$$
 L-(vg_A+ug_B)/2-P_AP_B+d_A+d_B+2M/\eta.
$$
Indeed a live pair with a heavy endpoint requires its opposite endpoint to be currently missing at least $\eta$. The light-light product loses the contacted rectangle; expanding each positive light-set deficit costs at most one per unit. This is the heavy inequality with **current** missing area. Prefix plus fill credit is at most $(ab)^2/2-D^2/2$, and the reference integral plus $(ab)^2/2$ is at most $F(a)$. Hence by (2)
$$
 \int[P_AP_B+(vg_A+ug_B)/2]ds'\le153\sqrt R.                    \tag{4}
$$

For the same heavy ranks, contact masses ahead of actual radii are at most $\min(u,P_A+g_A)$ and $\min(v,P_B+g_B)$, so their product is at most $P_AP_B+vg_A+ug_B$. Replacing actual radii by ideal ones increases the product by at most $2K$. Thus the ideal advance product integrates to at most $336\sqrt R$. Simultaneous advance of size $w$ persists at half size for $w^2/8$ clock units, so the instantaneous minimum is at most $\xi=11R^{1/8}$.

Apply the forbidden-interval postponements of EFFECTIVE_ROOT_CLOCK §2 with this $\xi$, retaining originals on the larger original-degree side, and opposite-contact threshold $\zeta=\sqrt D$ (or take a positive threshold tending to zero for $D=0$). The unchanged proof bounds each side's postponed mass by $2\xi$ before the threshold step. The ideal contact loss from delay is at most $(4\xi+\zeta)ab$. At contact slots the actual ordinary live mass is at most $L+4\sqrt D$: in the two-weight inequality of e6-joint/LINEAR use the weight on each side whose radius is at least $\sqrt D$ and zero otherwise. Large radii cost at most $2(a+b)\sqrt D$ and the two small radii at most $2\sqrt D$. For $D=0$ this holds directly. The passage to ideal $L_*$ costs at most $2\sup K$.

For root originals, ordinary fills cost at most $D$, demotions cost $2\xi+\sqrt D$, and slots with a repaired opposite contact cost at most $D/\zeta$ by the unfilled rectangle. At remaining slots only the ideal-active originals require a bound. On the chosen side $A$ the mass $r$ of actually live heavy originals satisfies $r^2\le 2g_A+2\eta$ by the independent-set capacity in EFFECTIVE_ROOT_CLOCK §3. Since $g_A\le u\le10v+11K$ (ideal residual ratio), (4) gives
$$
 \int g_A^2 ds'\le(10\cdot306+11\cdot15)\sqrt R=3225\sqrt R.
$$
The reverse side has the same bound. Thus $\int r\,ds'\le(\sqrt2\,3225^{1/4}+\sqrt2)R^{1/8}<13 R^{1/8}$. The remaining ideal-active, nonheavy mass costs at most $\sup K+\sqrt{2\eta}\le8 R^{1/8}$. Summing gives at most $(11+12+22+13+8)R^{1/8}+(.25+4+1+1+1)\sqrt D$. The ideal-root upper in IDEAL_ROOT_MODULUS yields (3). No mutual realizability of projected roots is needed.

## 3. Return to prescribed-size edits

Choose a neighborhood cut of cost at most $3\sigma$ by averaging, and let $p$ be its smaller side and $x_0=|p-\alpha_*|$. Then $s\le x_0+3\sigma$. By e6-joint/LINEAR and SPLIT_CURVATURE,
$$
 q\le B_*-.2x_0^2+39.5\sigma\le B_*-.1s^2+40\sigma
$$
using $\sigma\le1/4$. If $\sigma\ge10^{-10}$ this implies (1). For smaller $\sigma$ and $x_0\ge.00035$, $39.5\sigma+.1(x_0+3\sigma)^2\le .2x_0^2$, also sufficient.

In the remaining case delete vertices missing more than .019 of their opposite side. Their total mass $e\le(3\sigma/.019)(1/.432+1/.567)\le645\sigma$. The retained ordinary sides are internally independent by common original neighbors and satisfy the .02 cap. Renormalizing gives $a\in[.432,.433]$, $t=e/(1-e)\le650\sigma$, $D\le4\sigma$, $z=|a-\alpha_*|$ with $s\le z+660\sigma$ since $|a-p|\le e$.

The four-endpoint expansion, with $P_2\le3/4,P_3\le1/3,P_4\le3/32$, and $|F'(a)|\le .4887z$ (EFFECTIVE_EDIT), gives
$$
 (1+t)^4 q\le (1+t)^4 F(a)-D^2/2-R+t(z+70R^{1/8}+8\sqrt D)+t^2 .
$$
Maximizing $-R+70tR^{1/8}$ gives $7(70t/8)^{8/7}$. Dropping the square and dividing, $tz\le .05z^2+5t^2$ implies
$$
 q\le B_*-.15z^2+6t^2+7(70t/8)^{8/7}+8t\sqrt D .
$$
Using $.1s^2\le .15z^2+.3(660\sigma)^2$ proves (1) by the rational checks in the companion script. The assertion at $\sigma=0$ follows directly from a complete biclique on the chosen cut. This is an asymptotic designated-score statement; no finite Betti conclusion is implicit.
