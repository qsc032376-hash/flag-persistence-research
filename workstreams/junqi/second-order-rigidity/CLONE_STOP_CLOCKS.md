# Cancellation between a clone's stopping time and direct two-root credits

**PROVED — ANALYTICAL.** Use the unit complete core, unordered masses, arbitrary contact clocks, and notation of the [core path analysis](CORE_ORDER_STABILITY.md) and [root-clock estimates](CORE_CHRONOLOGY_STABILITY.md). All exceptional original core neighborhoods lie on $A$, the smaller core side. Degrees may fill the entire interval $[0,a]$. Exceptional-to-exceptional originals may be arbitrary subject to triangle-freeness. These are continuum results as $a\to\alpha_*$ and the exceptional mass $t$ tends to zero in core units.

For a fixed law $p$ on the joint maximizing face at $a=\alpha_*$, let $T_z$ be the $A$ radius at the first positive $B$ contact of root $z$ (the infimum), and put
$$
 H(x)=\Pr_\nu(T_z\ge x),\qquad w(x)=2Y_*(x)-b,\quad v_*(x)=b-Y_*(x).
$$
The unnormalized upper reoptimization coefficient of PR #7 and the direct two-exception coefficient obey
$$
 \begin{split}
 K(p)&\le \frac12\int_0^a\frac{[v_*+wH]^2}{w}\,dx,\\
 P_2(p)&\le h/2+aD_1-D_1^2/2-
                 \int_0^a[v_*H+w H^2/2]dx ,
 \end{split}                                                       \tag{1}
$$
where $D_1$ is mean original degree into $A$. In particular $K$ alone need not have the same sharp upper for schedules with delayed perfect clones as for fast partial roots. The sum satisfies
$$
             P_2(p)+K(p)\le a/2-(a-D_1)^2/2+I_f(a)/2.             \tag{2}
$$
The two integral corrections depending on the stopping law cancel. The proof also gives a uniform $o(t^2)$ upper error along varying smaller-side degree profiles, without a degree tail assumption. This is an absolute error on the exceptional-mass scale.

## 1. A root with delayed first contact

In an arbitrary law let $s_0$ be the first positive $B$ contact coordinate of a root and set $T=x(s_0)$. Put $Y=Y_{\cal P}$, $\delta=F(a)-P_0$ and $\Delta=(Y-Y_*)_+$. Uniformly for all typical roots in the sense of an essential supremum, as $a\to\alpha_*,\ \delta\to0$,
$$
 J_z\le J_f(Y)+\int_0^T w(x)\Delta(x)\,dx+o(\sqrt\delta).       \tag{3}
$$
For positive deficit the uniformity means that the supremum of the positive remainder divided by $\sqrt\delta$ goes to zero; the zero-deficit convention is that of the root-clock theorem.

Indeed a violating sequence of roots has $\liminf J_z\ge4B_*$, since the integral on the right is nonnegative. Extract a limiting rooted maximizing-core law as in §1 of the root-clock estimates. If the limiting degree is strictly below $\alpha_*$, (3) follows from that theorem. If $m_0=a-d\to0$, the limit has no positive advance on $B$ but may delay its first $B$ contact; §5 there shows that the upper after $s_0$ still has only an $o(\sqrt\delta)$ positive error. This includes all late activations, repeated contact switches, support deficits and killing of core originals by the root.

Before $s_0$, refine the coarse estimate on the mass $r$ of protected active $A$ originals. Set $X=x+t_A$. Where $X\ge4m_0$, the internal hole bound $r(X-2m_0)\le X^2-x^2$ from that proof gives $r\le4t_A$ (set $r=0$ when $X=0$). Where $X<4m_0$, $r^2\le X^2-x^2\le8m_0t_A$, and $v$ is bounded below by a positive constant since $x\to0$ on this set and the limiting optimal path does not finish $B$ at $x=0$. Thus the integral of $r$ on this second region is $O(\sqrt{m_0\delta})$. On the entire clock we have $\int t_A ds=o(\sqrt\delta)$: outside $v<\epsilon$ use $v t_A\le2S$; on the remaining region use $\int t_A^2ds=O(\delta)$ and Cauchy–Schwarz. Its clock measure tends to zero as first the sequence index grows and then $\epsilon\downarrow0$, by uniform convergence to the path which finishes both sides together. Hence $\int r ds=o(\sqrt\delta)$.

The signed pre-contact gain left after subtracting the delay of the $B$ contact events is therefore at most
$$
 \int_0^T [f_a(x)-f_b(Y(x))]dx + o(\sqrt\delta)
 =-H_a(T)+\int_0^T\big[w(Y-Y_*)+(Y-Y_*)^2\big]dx+o(\sqrt\delta).
$$
Here we used the live-original bound $u+r$ and equation (3) of the root-clock note. Since $H_a\ge0$ and $\int (Y-Y_*)^2dx=O(\delta)$, this proves (3). At $\delta=0$ the same proof gives zero upper error. The argument by selection permits different original neighborhoods and different contact clocks on each member of the sequence.

## 2. Upper limit of stopping laws

For a sequence of laws $q_i$ let $H_i(x)=\Pr(T_z(q_i)\ge x)$. Average (3) over roots and add the sensitive row term for $J_f(Y)-J_f(Y_*)$. The row's positive inversion cost is at least $w\Delta^2/2$. Consequently
$$
 J(q_i)-J_f(Y_*)\le
  \sqrt{2\delta_i\int_0^{a_i}(v_*+wH_i)^2/w\,dx}+o(\sqrt{\delta_i}).\tag{4}
$$
In particular $J-J_f(Y_*)=O(\sqrt\delta)$ from above with a uniform constant; $w$ is bounded away from zero near the limiting split.

Suppose $q_i$ converges as a typed marked law to $p$ on the joint face. Then $\limsup H_i(x)\le H(x)$ for Lebesgue-almost every $0<x<a$ (one may use $x/a$ to identify varying intervals). To verify this, let $s_*(x)$ be the crossing time of this radius on the optimal internal clock. It is unique for every interior $x$, since the only nontrivial $B$-only initial segment is at $x=0$ and $Y_*$ is continuous on $(0,a)$. At each $r<s_*(x)$ with limiting $x_*(r)<x$, $T_z(q_i)\ge x$ implies no positive accumulated $B$ contact mass by $r$, for large $i$, by uniform convergence of the radii.

At a continuity point $r$ of the unconditional projected contact distribution, the laws over roots of these accumulated masses converge weakly. Indeed each power moment is a typed star integral (one exceptional vertex with independent $B$ samples). Projection to the internal clock is by the empirical-law CDF of core internal births. In the reference-ranked representation these CDFs converge uniformly to their continuous limit, since the conditional core birth law is bounded by a constant times the uniform reference law. Thus each sampled threshold predicate has null limiting boundary at such $r$. Bounded moment convergence gives weak convergence on the compact mass interval. The closed event that this mass is zero gives the upper probability inequality. Take continuity points increasing to $s_*(x)$; the limiting event is exactly that no positive mass was contacted at a strictly smaller projected coordinate. This is $T_z(p)\ge x$, up to null sets, regardless of an atom exactly at the crossing. The endpoint $x=0$ has zero integration mass. The bounded upper-limit integral inequality applied to (4) proves the first line of (1) when $a$ is fixed. The same limiting upper applies to changing splits after centering at their $J_f(Y_{*,i})$.

## 3. What the two-root count loses on the same limiting face

On the limiting joint face, the rootwise upper $4B_*$ is attained almost everywhere. A partial root has $s_z=0$ and its $B$ contact events occur at activation, by the equality theorem of PR #7. A perfect $A$-neighbor root has all $A$ originally and no advance on $B$. Write $s_z$ for its first positive $B$ contact in core coordinates. Its projected $B$ birth distribution has an atom of mass $y(s_z)$ at $s_z$ followed by $dy$ on the remainder of the core path. Indeed a full comparator may retain its originals until $s_z$, post all overdue active $B$ contacts there, and contact each remaining vertex at activation. It preserves all core live originals. The actual root cannot have greater original-edge reward than this comparator since all its originals lie in $A$ and no active $A$ endpoint can be live. Delaying a positive mass of $B$ events beyond the indicated positions strictly lowers their contact reward because $L$ is strictly decreasing along the interior core clock. The bound also covers $s_z$ at the final endpoint. The first positive reference-clock contact may occur inside a burst with constant $s_z$.

For two independent root types $i,j$ ordered by their first positive **reference** $B$-contact times, let $i$ be earlier and $j$ later. Ties can be ordered either way. Write $s_i\le s_j$, $x_i=x(s_i),y_i=y(s_i)$, and likewise on $j$. Every root has all $A$ contacts by core coordinate zero. The joint-face argument of [PR #7, §6](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md) implies that their exceptional-to-exceptional event is no earlier than $s_j$ in core coordinates. Otherwise a positive mass of earlier contacts of the later perfect root with other exceptional vertices would kill its inactive originals over a positive core time before its first $B$ contact, contrary to equality. A partial later root has $s_j=0$, for which there is no restriction.

The core-original reward from that exceptional pair is at most $L(s_j)$. Only originals of $j$ can earn on $B$-contact events of $i$ before $j$ loses all originals. The reverse direction gives zero because $i$ already loses its originals by its first positive reference contact. At a positive core coordinate, the available original mass of $j$ is at most $u(s)$, using the clique property if perfect and zero survival if partial. This remains true on projected bursts by limits from earlier core cuts. Thus the combined reward from these categories per unordered pair is at most
$$
 L(s_j)+y_i u(s_i)+\int_{s_i}^{s_j} u\,dy
     =h-b x_j+\int_{x_i}^{x_j}Y_*(x)\,dx .                       \tag{5}
$$
This bounds a tied-coordinate burst by counting its entire possible earlier contact mass. At coincident reference infima both directions of the extra root credits vanish under strict credited-death inequalities. When there is a reference-time tie over zero conditional event mass, it has no effect.

In independent samples of root types, $\Pr(\max(x_i,x_j)\ge x)=2H-H^2$ and the probability that $x$ lies strictly between the two stopping radii is $2H(1-H)$ for almost every $x$. Averaging (5) over the unordered pair space of mass $1/2$ gives $h/2-\int[v_* H+wH^2/2]dx$. The remaining two categories are the same as in PR #7: an exceptional-to-exceptional original cannot earn at core events (sorted prefix, then common $A$ witnesses), and exceptional-to-$A$ originals on exceptional-to-$A$ events earn at most $D_1^2/2+D_1(a-D_1)$. This proves the second line of (1) and hence (2).

## 4. Uniform second-order expansion and scope

In core units put $M_1=a-D_1$, the mean missing mass on $A$. For every family with $a\to\alpha_*$, $t\downarrow0$, and all exceptional original core neighborhoods on $A$,
$$
 V(t)\le (1+t)^4F(a/(1+t))-t^2M_1^2/2+o(t^2).                    \tag{6}
$$
If there are no internal exceptional originals, this is equality up to the displayed remainder. For the upper, a sequence violating (6) by a fixed multiple of $t^2$ has $P_0\to B_*$, $J\to4B_*$ by compactness and the first-order bound. More explicitly, bounded coefficients first give $F(a)-P_0=O(t)$; (4) and the supposed lower comparison then force $\delta=O(t^2)$ by completing the square. Every extracted limiting law lies on the joint face. Taking the upper-limit bound (4) in $-\delta+t(J-J_f(Y_*))$ yields the first term in (1) times $t^2+o(t^2)$ after completing the square. The direct coefficient $P_2$ is continuous along this sequence and gives the second term of (1). The higher polynomial terms are uniformly $O(t^3)$. The upper in (2), the uniform Taylor expansion of the complete split in the core note, and convergence of mean degrees give (6). For the lower, fill the $tM_1$ holes immediately and place all exceptional vertices first in the larger side's clique growth. The prefix-plus-fill loss is exactly $(tM_1)^2/2$. Missing originals can lose suffix credits only during the first $t^2/2$ internal mass, giving $O(t^3)$ uniformly.

A population of full $B$-neighbor roots may additionally be absorbed into the *smaller* core side. They form an independent set by triangle-freeness and are adjacent to every old $B$ vertex and no old $A$ vertex. All other, $A$-neighbor roots can now have only original contacts on the enlarged smaller side; any bridges to the absorbed population are included in these contacts. Normalizing the enlarged core to one and applying (6) proves the corresponding upper for these mixed flat families as well. The new aspect still tends to $\alpha_*$, and the exact completed split and actual cross omission masses are preserved when expressed in whole-graph units of the new comparison. Independent initial exceptional populations supply the matching expansion. This includes opposite positive atoms of genuine full-clone types with missing bridges. When $M_1\to0$ the absolute remainder $o(t^2)$ may dominate $t^2M_1^2$, including the case of defects of order $t^2$ between two clone groups. Equation (6) alone gives no uniform signed bound relative to those smaller defects.
