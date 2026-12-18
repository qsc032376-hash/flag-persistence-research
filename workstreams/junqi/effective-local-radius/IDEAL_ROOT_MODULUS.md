# Quantitative stability on an exactly maximizing ordinary core

Normalize the ordinary core to mass one, let $.432\le a\le.433$, $b=1-a$, $h=ab$. The ordinary original graph is complete bipartite and its internal history is the nested-clique maximizer of the restricted score. Root contacts preserve the full ordinary score; the positive mass of present inactive contacts on one side excludes such contacts on the other. Use $x,y,u=a-x,v=b-y,L=uv$ in the ordinary internal clock $d\sigma=x\,dx+y\,dy$. Let $C_A,C_B$ denote the cumulative rooted contact masses including originals, with reference order retained inside bursts. Put $J_f=4F(a)-aF'(a)$, the fast comparator. The slow comparator has upper $4F(a)+bF'(a)$ by augmenting the smaller side instead. The derivation follows by replicating one star with full original neighbors on that side, using an optimal complete ordinary core, and taking the one-sided derivative of the complete-biclique formula. It applies at every split in this interval. [Complete-core first variation](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md) · [Fast marginal formula](../second-order-rigidity/CORE_ORDER_STABILITY.md)

**Ideal-star lemma.** Suppose the star misses at least $\rho$ of each ordinary side, $0<\rho\le1/4$. Its degree on side $S$ is $d_S$. If $J\ge J_f-g$, let $e=g+|F'(a)|$ with $g\ge0$. For $0< e\le10^{-9}\rho^3$,
$$
 d_B\le100e,\qquad
 \sup_\sigma |C_B-y|\le(10^7 e/\rho)^{1/3},\qquad
 a-C_A\le10^5e/w\quad\hbox{at every cut with }y\ge w,\quad 0<w\le .47.       \tag{1}
$$
No independence of star profiles is needed. A supplied root reward may use conservative death marks. Improving that reward to actual survival on the same schedule preserves its lower bound. For $e=0$ take a decreasing external tolerance. The proof also gives $J\le J_f+|F'(a)|$ unconditionally.

**Reducing the orientation.** A root with nonzero originals on $B$ has none on $A$. Apply the proof of the slow-side loss bound in PR #7, §§2–3 with the two comparator heights just given. All radius and priority margins used there hold on the full stated split interval. This gives
$$
 J\le J_f+|F'(a)|-\min\{a^2d_B-ad_B^2/2-d_B^3/6,(b-d_B)^3/6\}.
$$
The second entry is at least $\rho^3/6$. The first entry is at least $.01d_B$ throughout $0\le d_B\le b$ by substitution at the rational endpoints. Hence $d_B\le100e$. Demote the $B$ originals to contacts at the same zero internal coordinate, after the ordinary prefix. This preserves the contact rewards (the ordinary originals are sorted first) and costs at most $d_B$ on ordinary internal events. We may therefore treat an empty star or a star with positive $A$ degree under tolerance $s=101e$. The ordinary cut geometry and the two contact CDFs are unchanged. [Rational comparison margins](../exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md)

**Infima of advances.** On the unary lift a strictly advanced endpoint is present before its activation on a nonempty interval, so positive mass of strict advances is detected at some rational cut. For the first-advance comparison take cuts decreasing to the infimum $T$ at which the advanced mass is positive (or include $T$ itself if attained). At such cuts the other side's inactive contact mass is zero, so its contacted mass at $T$ is at most the limiting active radius by persistence and continuity. All strictly advanced endpoints in this comparison have activation coordinate at least $T$. Thus they fit in the remaining ranks there, however many subsequent switches occur. For a first positive contact use the same infimum convention. No endpoint credit at a single internal time is needed.

**Positive smaller-side originals.** A positive advance means contacting a positive mass of $B$ before the contacted vertices' activation, not just an increase in the aggregate CDF. If there is a first such advance with infimum $T$, then it is after $A$ growth has become possible, since all initially contacted $A$ originals were inactive before then. The late-advance comparison of PR #7, equation (5), gives $J-J_f\le-u(T)[h-v(T)(u(T)+v(T))]\le-.19u(T)$: here $y(T)\ge.49$ and $v(T)\le.078$. Thus $u(T)<6s$. This forces $x>3a/4$ and on the optimal path $y v=xu$, so $v(T)\le u(T)$. Every subsequently advanced endpoint was in those last $v(T)$ ranks. Delaying the offending contacts to activation loses at most $6s$ of contact reward; it preserves the ordinary core and cannot hasten death of a root original. Call the resulting root reward $J'$. If no advance occurs the same estimate applies with zero cost. In particular $\sup(C_B-y)_+\le6s$ for the original order.

Compare $J'$ with a full $A$ root having the same feasible $B$ contacts and all $A$ contacts at zero. Its own original reward dominates that of the partial root: meeting a new $A$ contact too early cannot kill an old $A$ original on an inactive endpoint, and any active positive-mass set of live root originals is impossible in the active clique. Up to the first $B$ contact, its additional original reward includes the missing degree $a-d_A\ge\rho$ throughout the initial $B$ growth while $A$ is untouched. If $r$ is the $B$ radius at the first positive $B$ contact after the repair, we obtain
$$
 H_A+\rho\min(r,.47)^2/2\le J_f-J'\le7s,\qquad H_A=\int(a-C_A)(-dL).
$$
This implies $r<.47$ and $r^2\le14s/\rho$. In the original order the first $B$ contact occurs no later, so own original credits on all ordinary internal events are at most $r^2/2$. Integration by parts for the $B$ contact events and $H_A\ge0$ give
$$
 \int(y-C_B)_+(-dL)\le s+r^2/2+6s h\le 15s/\rho.
$$
Initial or terminal atoms are counted in contact rewards against continuous $L$. The star order on a marked gap uses its original reference clock.

**Empty star.** If the first $A$ contact occurs beyond $.47$, the late-branch full-$B$ comparison of PR #7, equation (6), gains at least $\int_0^{.47} y(.49-y)\,dy>.01$, apart from the comparator-height difference $|F'|$. This rules out the late branch at the stated tolerance. At an early first $A$ contact of radius $r\le.47$, the initial $B$ contacts are all among the first $r$ ranks. Their gain over at-activation insertion is at most $ar^2/2$, whereas all $A$ contacts wait and lose at least $a^2r$. If there is a subsequent first $B$ advance, the upper additionally subtracts $u(T)[L(r)-v(T)(u(T)+v(T))]$, a nonnegative quantity by the strict numerical margin in PR #7. These direct event bounds are comparisons with the fast schedule and do not charge a root-original reward. Hence $r\le s/(a^2-a(.47)/2)<13s$. With this stronger $r$, the last bracket is at least $.19$, and as above $v(T)\le u(T)<6s$. Before the switch the positive CDF surplus is at most $r$, and after the switch at most $6s$, including its bursts. Consequently $\sup(C_B-y)_+\le20s$. The empty star has no ordinary-event original reward, whence
$$
 H_A+\int(y-C_B)_+(-dL)\le s+20s h\le6s .
$$

In either case monotonicity gives $H_A\ge(a-C_A)(h-L)\ge(a-C_A)aw$ at a cut with $y\ge w$. For the other CDF direction, a lag $k=y-C_B>0$ forces lag at least $k/2$ on earlier ranks in $[y-k/2,y-k/4]$. There $v'\ge k/4$ and $u'\ge(3/4)v'$ along the ideal path. Indeed before $A$ starts use $a/b>3/4$, in the initial $A$ plateau use $a/4>b-y_0$, and on the tails use $u'/v'=y'/x'\ge1$. Thus the lag integral is at least $3k^3/128$. The preceding bounds imply (1) with the displayed margins. This lemma concerns a star preserving an exactly optimal ordinary core. Quantifying the passage from a defective ordered core to such a star is a separate step.
