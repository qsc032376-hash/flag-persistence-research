# Projecting one marked star to an exactly optimal core

**PROVED — ANALYTICAL.** This is a quantitative replacement for the distinguished-root compactness step. It applies to one actual chronology with a bipartite ordinary core, allowing arbitrary correlations with all exceptional vertices. No rates of graphon compactness enter the construction.

Use core mass one, $.432\le a\le.433$, $b=1-a$, $D$ the missing ordinary cross mass, $s=(x^2+y^2)/2$ the internal clock, and $R=F(a)-D^2/2-P_0$. Here $P_0$ counts actual four-core credits, with all ordinary originals sorted first. Under the caps of the [trimmed-clock theorem](../low-degree-attachment-rigidity/UNIFORM_TRIMMED_CLOCK.md), assume its corridor holds so $R\ge I_++I_-/2$. For this statement it suffices to assume $I\le 2R$, where $I$ is the ironed inversion integral. Let $H$ satisfy $R+D\le H\le1$, $H>0$, and put $e=H^{1/24}$. For **every typical distinguished root** there is a one-sided star on the optimal nested-clique path of the same aspect, retaining all ordinary-original credits of that ideal core, with
$$
 J_{\rm ideal}\ge J_{\rm actual}-200e,\qquad
 \sup_s|C_{S,\rm ideal}(s)-C_{S,\rm actual}(s)|\le20e
 \quad(S=A,B).                                                     \tag{1}
$$
Each of its original degrees differs from the corresponding actual degree by at most $20e$. Its original side can be chosen to be that with the larger actual original degree (ties arbitrary). The same $s$ parametrizes the two paths. The actual and ideal radii differ by at most $4H^{1/6}$ uniformly. Construction (1) concerns each star separately; different stars need not use mutually compatible ideal orders.

## 1. Approximate common activation ranks

Let $Y,Y_*$ be the actual and optimal row boundaries of the two monotone radius paths at aspect $a$. The published row estimate gives $\int(Y-Y_*)^2\,dx\le 2I/c_b$, $c_b=3(b^2-a^2)/(16y_0)>.04$ on the stated interval ($y_0$ is the first optimal $A$-growth height, less than $b$). Thus the disagreeing area $T=\int |Y-Y_*|\,dx\le7\sqrt{H}$. At the same internal clock, if $|x-x_*|=z$, the two points are oppositely ordered in the coordinates since $x^2+y^2=x_*^2+y_*^2$. The rectangle between them lies entirely in the disagreeing area, and $|y-y_*|\ge z^2/(2b)$. Exchange the coordinates for the other direction. Hence
$$
       K=\max(\|x-x_*\|_\infty,\|y-y_*\|_\infty)\le4H^{1/6}.        \tag{2}
$$
The ideal residual masses $u_*=a-x_*,v_*=b-y_*$ satisfy $u_*\le 10v_*$ and $v_*\le 2u_*$ throughout. Before the end of the initial $A$ plateau use $b-y_0=3a^2/(16y_0)>.06$ for the first inequality. For the second, while $x_*=0$ it follows from $b/a<2$; on the $A$ plateau $u_*\ge a/4$, $v_*=b-y_0<.08$. Thereafter $x_*u_*=y_*v_*$, $x_*\ge3a/4$ and $y_*\ge y_0>.49$. [Exact path and row inequality](../second-order-rigidity/CORE_ORDER_STABILITY.md)

Set $\eta=H^{2/3}$. At an ordinary internal cut call a side vertex heavy if its current internal degree is $>\eta$ (in core units). Use the nested heavy sets to rank each side in order of entry, breaking ties on an atomless extension. These sets are initial intervals at almost every $s$: construct the rank using entry through rational cuts, then use monotonicity outside the countably many jumps in their sizes. Include never-heavy vertices with entry time $+\infty$. For entry time $r$ take the mass of strictly earlier entries plus an independent uniform coordinate times the mass entering at $r$. This uniform rank on each side is measurable jointly with the underlying vertex type. The state of an internal kernel at two reference cuts with the same internal mass agrees almost everywhere by monotonicity. These ranks are **common to every root** of the given chronology, although the projected contact orders need not be jointly realizable.

Write $X_A,X_B$ for the heavy masses and $g_A=(X_A-x)_+$, $g_B=(X_B-y)_+$. Internal mass capacities give $x^2\le X_A^2+2a\eta$, and analogously on $B$, since every ordered pair with at least one light endpoint is covered by the sum of its two light-degree bounds. In particular $X_A\ge x-\sqrt{2\eta}$. A currently live ordinary original with a heavy endpoint has its opposite endpoint missing more than $\eta$ current ordinary mass, by the witness triangle constraint; such exceptional rows or columns have total mass at most $D/\eta$ on each side. For a typical root let $E_z$ be the product of its two contact masses outside the respective heavy sets, at the cut. All pairs in that rectangle are already uncredited. Thus the live ordinary mass is bounded above by
$$
 L-(vg_A+ug_B)/2-E_z+4\sqrt\eta+2D/\eta,\qquad L=(a-x)(b-y),\quad u=a-x,\ v=b-y.     \tag{3}
$$
Indeed the product of the two light-set masses is at most $(u-g_A)(v-g_B)+4\sqrt\eta$ by the separate lower bounds on $X_A,X_B$. Dropping the two negative terms gives $\ell\le L+4\sqrt\eta+2D/\eta$ at every ordinary or star cut by degree capacity, using the state there. Integrate (3) against the internal clock of length $(a^2+b^2)/2<1$. Ordinary prefix plus ordinary fill credits are at most $(ab)^2/2-D^2/2$, and the canonical reward along the actual path is at most $F(a)$. This proves
$$
 \int [E_z+(vg_A+ug_B)/2]ds\le7H^{1/3}.                            \tag{4}
$$

On the canonical path at the same $s$ use the first $x_*(s),y_*(s)$ of the fixed heavy ranks for its cliques. For each side let $U_S(s)$ be the mass of the actual star's present contacts **ahead** of these ideal activation ranks. Take the CDF after all contacts at that projected coordinate. This is legitimate under the integral, since star-coordinate bursts occur at countably many cuts and the internal clock is atomless. If $P_A,P_B$ denote the actually contacted masses outside the heavy sets, $U_A\le P_A+g_A+K$, $U_B\le P_B+g_B+K$ almost everywhere. For the comparison one can replace each $P_S$ by $\min(P_S,U_S)$, which preserves the two upper bounds and decreases the subtracted product. As $U_A\le u_*,U_B\le v_*$, subtracting $P_AP_B$ from $U_AU_B$ gives an upper bound $v_*(g_A+K)+u_*(g_B+K)$. Use (2) and (4) and all mass bounds by one, obtaining
$$
                         \int U_AU_B\,ds\le 40H^{1/6}.
$$
If both advance masses after any cut are at least $w>0$, they remain at least $w/2$ for the next $w^2/8$ clock units: ideal ranks move by at most $\sqrt{2\Delta s}$, and contacts persist. This much clock remains because both residual widths are at least $w$. It follows that
$$
                    \min(U_A(s),U_B(s))\le 7e\quad\hbox{at every cut}.        \tag{5}
$$
This argument also controls a burst at a single projected coordinate without asserting continuity of the root's contacts.

## 2. Repair of all switches

Put $\xi=7e$ and partition the internal clock by a finite grid with mesh at most $\xi^2/2$. On each half-open grid interval select a side whose $U_S$ at its *right* endpoint is at most $\xi$. By persistence of contacts its advance mass at every earlier cut of that interval is at most $2\xi$. Forbid advances of this side throughout the interval. If the clock is viewed in reference time, project all root births at one coordinate together; the repaired order constructed below never needs an internal duration at such a burst.

For an actual contact born at $b_0$ before its ideal vertex activation $v_0$, postpone it to the supremum of $\{b_0\}$ and the times in $[b_0,v_0)$ forbidden for this side. A contact originally at or past $v_0$ stays at $b_0$. This measurable rule delays no contact beyond its activation unless it was already later. Inside a forbidden half-open interval an unactivated contact cannot be present after the repair: the interval extends strictly to the right of each of its included coordinates. A contact at the last endpoint is automatically activated. Thus the two sides never simultaneously contact any positive mass of ideal inactive vertices. The ideal core earns its full optimum in the presence of this star.

At every $s$ the total contact mass delayed across $s$ on each side is at most $2\xi$. If $s$ is in an interval forbidden on this side, each delayed vertex is ahead at $s$. Otherwise let $s'$ be the first later start of a forbidden interval on that side. Any contact delayed across $s$ was originally present by $s$ and activates strictly after $s'$, hence belongs to the original advance set at $s'$. If no such interval exists there is no such delay. This proves the uniform bound even for repeated switches and for endpoint atoms. It also proves that at most $2\xi$ of the original contacts on either side acquired positive birth coordinates.

Keep originals on the side of greater original degree, demoting all opposite originals to ordinary root-contact slots at their repaired coordinates. The demoted side had original mass at most $\sqrt D$, since the product of the two original degrees is at most $D$. Among the chosen originals also demote any with strictly positive repaired coordinate. Place the retained originals in the designated prefix after all ordinary originals. Put the remaining zero-coordinate births immediately after this prefix; they have the usual ordinary-original reward $ab$. The preceding no-simultaneous-advance property holds after all zero-coordinate contacts and therefore also throughout that burst.

Finally postpone all opposite-side contacts until their *actual* cumulative opposite contact mass reaches $\zeta=\sqrt H$, if they would otherwise occur sooner. Use the infimum of the coordinates reaching this mass, with right limits; if it is never reached, postpone the entire opposite star to the terminal clock. This only delays contacts and changes the opposite contact CDF by at most $\zeta$ beyond the preceding repair. If a repaired opposite contact is present at an interior coordinate then the actual opposite mass is at least $\zeta$ there. The adjustment never postpones a retained designated original. Both claimed degree and CDF differences in (1) follow.

## 3. Lower comparison for the actual star reward

The ideal star earns $L_*=u_*v_*$ on every contact. Indeed no originally live core pair can be witnessed while both its endpoints are still outside the ideal cliques. With continuous $L_*$ the area lost to the contact postponements is at most $(4\xi+\zeta)ab$ by Stieltjes integration by parts. At each actual contact the ordinary reward is at most $L_*+2K+4\sqrt\eta+2D/\eta$ by (3), also before the first internal event. Thus the discrepancy in the contact component is less than $43e$. Original star edges at ordinary fill slots contribute at most $D$ and none at ordinary original slots.

For internal-core slots, ignore the demoted originals at cost at most $2\xi+\sqrt D$ in reward. At the cuts where any opposite contact is present in the repaired schedule, the actual live chosen-side original mass is at most $D/\zeta$: its rectangle with all present actual opposite contacts must still be unfilled in the ordinary core. This remains an upper after averaging reference ties, which are null for $ds$. At all other cuts every retained original *outside* its ideal active clique is live in the ideal order: it has no same-side internal neighbor, and the root has no opposite contact. It remains to bound actual live originals inside that ideal clique.

For the chosen side $A$ write $r(s)$ for the mass of actually live originals among its heavy vertices. The pairs between these live contacts must be wholly missing internally by a triangle through the root. Thus
$$
 r(s)^2\le X_A^2-x^2+2a\eta\le 2g_A+2\eta .
$$
The part of the ideal clique outside the heavy set has size at most $K+\sqrt{2\eta}$ for almost every cut. On the other hand $g_A\le u\le 10v+11K$ by (2) and the ideal residual comparison. Hence $\int g_A^2 ds\le140H^{1/3}+11K\le184H^{1/6}$ by (4). The identical upper constant works on side $B$ using $v_*\le2u_*$. Hölder's inequality on the clock of length at most one yields
$$
          \int r\,ds\le\sqrt2(184H^{1/6})^{1/4}+\sqrt{2\eta}<7e .
$$
Together with the preceding activation-set discrepancy this is less than $13e$. The total loss is bounded by $43e+D+2\xi+\sqrt D+D/\zeta+13e<200e$, as asserted. A star-specific unary lift of the contact and credited-death marks makes the sets in all these calculations deterministic conditional on the chosen root; the triangle constraints hold by Fubini for almost every such root. The ideal order consists of deterministic nested clique growth and the repaired unary contact ranks on such an atomless lift. It can equivalently be sampled in finite blocks with vanishing mesh, resolving an activation by inserting its corresponding root contact immediately after clique growth. This produces the same continuum rewards, since $L_*$ and the internal clock are continuous. The ideal cumulative contact laws may have atoms. CDFs in (1) are taken just after the projected coordinate. A bound on their distance to a continuous radial CDF holds also for the left limits and therefore at every intermediate reference cut. An upper bound on missing $A$ mass at every positive radius can likewise be used with the left limit, or with an arbitrarily smaller radius.

For $D=R=0$ take arbitrarily small $H>0$ in the comparison; the exact optimal-core root classification is also directly applicable. [Ideal single-root bounds and equality](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

The numerical inequalities and the single-side forbidden-interval repair can be replayed with `python3 -B -S workstreams/junqi/effective-local-radius/verify_root_projection.py` from the repository root. The independent finite test covers 32,768 labeled arrangements, including coincident integer arrivals and activations. [Replay](root_projection_replay.log)
