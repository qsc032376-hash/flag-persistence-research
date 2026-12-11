# Root-clock stability for uniformly partial smaller-side neighborhoods

**PROVED — ANALYTICAL.** All masses use a core of mass one, with sides $a,b=1-a$. Use the exact complete-bipartite core, the arbitrary marked chronologies, and $s,x,y,u,v,S,E,I,\delta$ from the [core deficit decomposition](CORE_ORDER_STABILITY.md). An exceptional vertex has original neighbors only on $A$, the smaller core side. Fix $\rho>0$ and assume each such degree is at most $a-\rho$, allowing degree zero. The contact clocks and identities of the neighborhoods may vary; no assumptions on the pattern of their intersections are required. Exceptional-to-exceptional originals, if present, must be admissible as usual. Time bounds are in the continuum (large-graph limit). Let $J$ be the one-exception coefficient of the law, averaged over the exceptional population.

**Theorem.** Uniformly along sequences with $a\to\alpha_*$ and $\delta=F(a)-P_0\to0$,
$$
 J\le J_f(Y)+o(\sqrt\delta)
 \le 4F(a)-aF'(a)+\sqrt{2I_f(a)\,\delta}+o(\sqrt\delta).          \tag{1}
$$
At zero deficit the first inequality means $J\le J_f(Y)$ on such sequences eventually. The assertion with little-oh means that no sequence can violate the upper with any fixed positive multiple of $\sqrt\delta$ in place of the little-oh. The leading constant in the second upper is explicit in [equations (6)–(7)](CORE_ORDER_STABILITY.md). The vanishing remainder is qualitative, uniform for fixed $\rho$. In particular for every fixed profile in this class the $K$ from PR #7 is bounded by $I_f(\alpha_*)/2$ at every jointly maximizing law. This uses the strict gap $d\le a-\rho$; no uniform bound as $\rho\downarrow0$ is asserted.

## 1. Near equality of a distinguished root

Suppose the first bound fails along a sequence. Retain a typical offending root $z$ with $J_z>J_f(Y)+\epsilon\sqrt\delta$ for a fixed $\epsilon>0$ (with strict excess if $\delta=0$), using the average over roots. All triangle and Fubini assertions below hold for the selected root. Write $C_A(s),C_B(s)$ for cumulative contact masses in the projected core clock, including original contacts. For Stieltjes integrals against continuous functions these may include any bursts at a single core position. When testing at core events, reference-time order specifies the cumulative mass there; the distinction at atoms has zero $ds$ measure.

Uniform convergence of the radius paths to the unique optimizer holds by the [core path estimate](CORE_ORDER_STABILITY.md). Thus $J_f(Y)\to4B_*$. After taking a subsequence of the selected degrees, the rooted compactness argument and [PR #7, flat-root equality](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md) imply
$$
 \sup_s|C_B(s)-y(s)|\longrightarrow0.                            \tag{2}
$$
Here and below varying compact clock intervals can be compared by linear rescaling to $[0,1]$. We give details because a star's conditional birth distribution need not be uniform in the original reference clock.

If starting with finite samples, retain the core pair marks and the unary contact marks of the distinguished root. Rank time by the mixture of a uniform core pair and a uniform root contact. Its maximum birth jump tends to zero. Any limit has atomless mixture birth marginal; the exact core and distinguished-root credit tests on disjoint vertex sets pass to limits, with triangle constraints retained. The projected internal coordinate of a contact is the mass of preceding core internal births. Their distribution function is continuous in this reranked clock, so projected unary labels converge in law as well. This is the [rooted compactness construction, §2](../exceptional-vertex-rigidity/HIGH_DEGREE_EXCEPTIONS.md). For a continuum order with a selected typical root one may first sample arbitrarily many core vertices, retaining their unary labels and all pair marks. In the original clock the internal core birth marginal is atomless and its empirical CDF converges uniformly in probability (pointwise variance by disjoint sampling, then a finite monotonicity grid). Therefore the empirical projected root-contact distribution converges weakly to its prescribed distribution, even for stars with atoms. Sorting the sampled births with ties broken preserves every strictly credited disjoint success, by the triple constraints; it can increase the score. For the lower bounds on the sampled scores the same tuple-variance argument applies. The finite upper is $F(a)+o(1)$ for core-only rewards; the error can be made arbitrarily small for each input law. This sampling is needed only for qualitative extraction, without division of a sampling error by $\sqrt\delta$. Consequently any candidate subsequential limit of the projected $B$-contact measures occurs in a maximizing-core single-root law with root reward at least $4B_*$. The limiting degree is at most $\alpha_*-\rho$. PR #7 gives equality and forces its $B$ contacts precisely at activation. Their CDF on the projected core clock is the continuous optimal radius $y_*(s)$. Weak convergence to a continuous CDF is uniform, giving (2). In particular, if $s_0$ is the infimum of projected coordinates with positive $B$ contacts, then $s_0\to0$, since $y_*(s)>0$ for every $s>0$.

## 2. Signed comparison to the radial contact functional

Write $m=a-C_A$, a nonincreasing missing-contact mass. Each root event at core coordinate $s$ can earn on at most $L(s)=u v$ core originals, irrespective of its contacts. At a burst this bound follows from the core-side internal pair capacity, also at earlier cuts tending to the given coordinate. The root's own originals earn at most $d s_0$ on internal core events: any positive mass of $B$ contacts kills almost every root original via the complete core. Core originals were sorted before root originals. Integration by parts against continuous $L$, including the initial bursts at $L(0)=h$, gives
$$
 J_z-J_f(Y)\le d s_0+
               \int (C_B-y-m)(-dL),\qquad -dL=v\,dx+u\,dy.        \tag{3}
$$
For instance $\int L\,dC_A-ah=-\int m(-dL)$ and $\int L\,dy$ is the $B$-contact term of $J_f(Y)$. Until $s_0$ we may drop $-m$ and use $C_B=0$. The part of (3) through $s_0$ is at most
$$
 \int_0^{s_0}(d\,x-yv)\,dx+(d-u)y\,dy,                 \tag{4}
$$
where $d$ is the original degree. For large sequence indices $u>d$ on this interval and $y(s_0)<k=.49<y_0$ uniformly. The early inversion bound (3) of the [core note](CORE_ORDER_STABILITY.md) gives $x(s_0)=O(\delta)$. Thus (4) is at most $d\,x(s_0)^2/2=O(\delta^2)$. This accounts for roots temporarily retaining their own originals; dropping the negative $-y$ term here would lose the estimate.

Put $W=(C_B-y-m)_+$. By (2), $\|W\|_\infty=o(1)$ and $m=o(1)$ uniformly on $W>0$. Also $W\le v$, and $m<v$ there. Let $p$ be the root's present contacts in the true internally inactive $B$ vertices, in mass units. Then $W\le p+t_B$. The true inactive $A$ contacts have mass at least $(u-m-t_A)_+$. At almost every core event,
$$
 E\ \ge\ p(u-m-t_A)_+.                                           \tag{5}
$$
Indeed the two inactive contact sets form a rectangle of core originals that cannot be credited in the presence of this root. Lift its conditionally sampled star mark to a unary label on each core vertex. Independent conditional marks and the triple constraint give the assertion by Fubini for almost every root and event. Conservative death tags can only increase $E$.

## 3. Charging the remaining gain

Choose fixed $c>1$ with $ca<b$ in a neighborhood of the optimal aspect. Pick a small fixed $u_0>0$ as specified below. On the region $u\ge u_0$ or $u\ge c v$ we have $v/u$ bounded, with the terminal point irrelevant. On $W>0$ there, $u-m\ge\gamma u$ eventually, with $\gamma=\min(1/2,1-1/c)$: use (2) on $u\ge u_0$ and $m<v$ on the other part. If $t_A\ge\gamma u/2$, we have $uW\le uv\le(2/\gamma)vt_A$. Otherwise (5) and $W\le p+t_B$ give $uW\le (2/\gamma)E+ut_B$. Hence on this region $uW\le C(S+E)$ for a constant depending only on $c$. Apply the radial inequalities
$$
 \int g\,dx\le 2\sqrt{\|g\|_\infty\int xg\,dx},
 \qquad \int g\,dy\le 2\sqrt{\|g\|_\infty\int yg\,dy}
$$
to $g=uW$ restricted to the region. They follow by splitting at any radius $r>0$, then minimizing $r\|g\|_\infty+\int xg\,dx/r$, and analogously on $B$. By (1) of the core note, $\int g\,ds=O(\delta)$; by (2), $\|g\|_\infty=o(1)$. Thus the contribution here to $\int W(v\,dx+u\,dy)$ is $o(\sqrt\delta)$.

On the complementary region $u<u_0$, $u<cv$, the optimal tail ratio is crucial. The following direct inversion estimate holds there:
$$
                     \int v^2(dx+dy)\le C I.                     \tag{6}
$$
Choose $ca<\beta<b$ with strict uniform margins, then $v_0>0$ so small that $y\ge b-v_0$ implies $G_b(y)=y(b-y)\ge\beta(b-y)$. Further decrease $v_0$ so $(c+\lambda)v_0<a$ with $\lambda=(\beta-ca)/(2a)$. The optimal path finishes both sides together and is continuous on the internal clock. Therefore one can take a fixed $u_0>0$ so that $u<u_0$ forces $v<v_0$ for all sufficiently advanced members of the sequence, by uniform path convergence. At an $A$ increment in the complementary region, the later ranks $y'\in[y,y+\theta v]$, $\theta=(\beta-ca)/(2\beta)>0$, have priority exceeding $G_a(x)\le a u$ by at least $(\beta-ca)v/2$. This charges a constant times $v^2$ per $dx$ to $I$. At a $B$ increment, the earlier $A$ ranks $x'\in[a-(c+\lambda)v,a-cv]$ have priority at most $a(c+\lambda)v$, below $G_b(y)$ by at least $(\beta-ca)v/2$. This charges a constant times $v^2$ per $dy$. Each orientation integrates separately to at most $I$, giving (6). Now $W\le v$, $u<cv$ on this region, so (6) bounds its contribution to (3) by $O(\delta)$. The argument remains valid when $\delta=0$, in which case both regional costs vanish. Combining with (4) contradicts the choice of root and proves (1).

## 4. Quadratic consequence

At a fixed optimal core split, a uniformly partial smaller-side profile has $J_*=4B_*$. By (1), $K(p)\le I_f(\alpha_*)/2$ for all laws on the joint maximizing face. For independent exceptional populations the [direct face coefficient](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md) has maximum $a/2-(a-D_1)^2/2$, where $D_1$ is the mean original degree into $A$. The clique paths $Y_t$ of the companion note, with all missing contacts to $A$ filled first and the exceptional population activated first, simultaneously attain the reoptimization correction through order $t^2$. Equivalently complete the biclique with side masses $a,b+t$, insert its $t(a-D_1)$ missing cross mass immediately, and activate the new population before old $B$. The initial loss is $t^2(a-D_1)^2/2$; missing originals with an exceptional endpoint can earn later only during the first $t^2/2$ internal slots, an $O(t^3)$ loss. Thus for core units
$$
 V(t)=(1+t)^4F(a/(1+t))-t^2(a-D_1)^2/2+o(t^2).
$$
Here $t$ is total exceptional mass in core units. The upper follows from (1), completion of the square, the joint-face bound, and (7) of the core note. Original edges among exceptions retain the upper bound, since their direct credits were already allowed in that face bound. They can affect attainment. The statement is not uniform as the degree margin $\rho$ vanishes.

## 5. Fixed distributions with arbitrarily near-perfect degrees

**PROVED — ANALYTICAL.** There is a uniform coarse bound $J_z\le J_f(Y)+C\sqrt\delta$ for *all* smaller-side degrees $0\le d\le a$, for $a$ sufficiently close to $\alpha_*$ and $\delta$ sufficiently small. The thresholds here are existential; the estimates below bound the limsup constant by the explicit support and inversion constants in the companion note and the optimal path separation at $x=a/2$. Consequently the sharp little-oh upper in (1) holds for a fixed conditional degree distribution with $d<a$ almost surely, even if $\operatorname{ess\,sup}d=a$. More generally it holds in averages along varying laws when
$$
 \lim_{\rho\downarrow0}\limsup_i\nu_i\{a_i-d<\rho\}=0.           \tag{8}
$$

**Proof of the coarse bound.** If no finite constant worked, select violating roots along a sequence with $a\to\alpha_*$, $\delta\to0$, passing to a subsequence of their degrees. The case with limiting degree strictly below $\alpha_*$ is covered by (1). In the other case $m_0=a-d\to0$. Rooted compactness again puts each limit on the one-root maximizing face since $J_f(Y)\to4B_*$. A perfect root on that face cannot contact $B$ ahead of activation by the strict first-advance inequality in PR #7. Its projected contact CDF may have jumps, but everywhere its right limit is bounded above by the continuous function $y_*(s)$. Weak convergence now gives $\sup_s(C_B-y)_+\to0$: take a fine grid of continuity points of the limiting contact measure and use monotonicity, using $y=b$ at the terminal point. This positive-part estimate is all that was needed after $s_0$, so §3 still gives $o(\sqrt\delta)$ there.

Before $s_0$ a root original can now survive past its endpoint's activation when the actual internal graph is incomplete. Let $X=x+t_A$, and let $r$ be the mass of actually credited root originals in the internally active $A$ set at a core event. This is interpreted on the vertex space with unary root tags. Its own live original mass is at most $u+r$. The internal $A$ square on those $r$ vertices is empty, since a present pair would witness the deaths of its endpoints' root edges. More generally these vertices have no present internal edges to any contacted $A$ original. Thus
$$
 r^2\le X^2-x^2\le2a t_A,\qquad
 r(X-2m_0)\le X^2-x^2 .
$$
For the second inequality, the ordered hole mass within the active square is at least $2r(X-m_0)-r^2$, and $r\le X$. Both estimates follow directly from the almost-sure triple constraints for the unary tags and hold for almost every event. On $x\le a/2$ the limiting optimal path has $v$ bounded below, and this persists along the sequence. There $\int t_A ds=O(\delta)$ by saturation and Cauchy–Schwarz yields $\int r\,ds=O(\sqrt\delta)$. On $x>a/2$, eventually $X-2m_0\ge a/4$, so $r\le 8t_A$ and (4) of the core note again gives this order after integration.

Substituting $u+r$ instead of $d$ for the own original mass in the pre-contact part of (3) leaves the signed term
$$
 \int_0^{x(s_0)}[f_a(x)-f_b(Y(x))]dx
 \le -H_a(x(s_0))+b\int_0^a|Y-Y_*|\,dx=O(\sqrt\delta).
$$
Here $f_b(Y_*)=G_a$, $|f_b'|\le b$, and (2) of the core note controls the row error. Together with the $r$ estimate this contradicts an unbounded quotient. The same proof excludes a strict excess when $\delta=0$ along the asserted sequences. This proves the coarse bound. For (8), split the expectation of $(J_z-J_f(Y))_+$ by the margin $\rho$, apply (1) to the first group and the uniform coarse bound to the other, divide by $\sqrt\delta$ and then send $\rho$ to zero. No uniform sharp rate at a full-clone atom is used.

For a **fixed independent** smaller-side exceptional population (no exceptional-to-exceptional originals), any positive fraction of perfect clones can first be absorbed into the larger core side. Their original edges to $A$ are complete and all incidences to the other larger-side vertices are nonoriginal. The nonperfect residual population, in the newly normalized core, satisfies (8) because the mass of the sets $\{0<a-d<\rho\}$ tends to zero. If there is no residual, the biclique formula applies exactly. Thus the second-order matching formula of §4 holds for every fixed independent mixture on this axis, including a full-clone atom. For precision with varying aspect: along $a_i\to\alpha_*$ use (1) relative to $F(a_i)$ and $J_f(Y_{*,i})$; the compact limiting face bounds $P_2$ by $a_*/2-(\lim[a_i-D_{1,i}])^2/2$ on any convergent subsequence of the mean deficits. Completing the square with $I_f(a_i)$ and applying the uniform Taylor expansion (7) changes this coefficient by $o(1)$. After absorption, multiplying by the fourth power of the new core mass restores the original normalization. The completed split and the unnormalized cross omission mass are exactly the same as before absorption. This reasoning does not replace (8) for an arbitrary diagonal family of increasingly near-perfect degrees.

A mixed flat family also follows. Suppose a fraction $\omega$ of a fixed independent exceptional population has all of $B$ originally, with the other roots having only $A$ neighbors and no atom at full $A$. Absorb the former into the smaller core side first. The enlarged core is exactly complete across that side and old $B$. The residual roots miss the absorbed small-side vertices, and (8) holds after renormalization. The completed smaller proportion is $(a+\omega t)/(1+t)$ and the unnormalized cross omissions are $t\int_{\rm residual}(a-d_z)d\nu(z)+\omega(1-\omega)t^2$. At $a=\alpha_*$ the resulting whole-graph loss is
$$
 B_*-q=\tfrac12\left[-F''(a)(\omega-a)^2+
            \left(\int_{\rm residual}(a-d_z)d\nu(z)\right)^2\right]t^2+o(t^2).
$$
The case $\omega=1$ follows from the pure biclique formula. Missing crosses between positive atoms of both *opposite* perfect-clone types need not satisfy (8) after absorbing one type.

The [stop-clock refinement](CLONE_STOP_CLOCKS.md) sharpens the combined upper coefficient for varying profiles outside (8) by accounting for the direct reward lost when full clones postpone their first contact.
