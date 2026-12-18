# Low-degree roots on a core with concentrated omissions

**PROVED — ANALYTICAL, RESTRICTED CLASS.** Normalize the ordinary core to mass one, with side masses $a\to\alpha_*$ and $b=1-a$. Its designated graph is bipartite, its missing cross area is $D\to0$, its maximum row missing degree is $\epsilon=10^{-52}$ or less, and its maximum column missing degree is $s_0=1/8$ or less. Let $t\to0$ be the exceptional mass in core units. Assume the maximum original core degree of its roots tends to zero. Internal exceptional originals can have any admissible pattern, and roots may have original neighbors on both sides. In whole-graph units,
$$
 q(H)\le F\!\left(\frac{a}{1+t}\right)
             -\frac12(D+at)^2+o\!\left((D+t)^2\right).       \tag{1}
$$
In particular $D/t$ may have any limit, and no maximum missing degree is required to tend to zero. The signed cross term records a lost ordinary original at an early exceptional contact, even when the holes have small endpoint support. The proof also gives the partial-root estimate (8) below.

## 1. Core receipts and a root's witness rectangle

Use the notation of the [maximum missing degree theorem](../second-order-rigidity/MAXIMUM_MISSING_DEGREE.md). The ordinary internal clock is $d\sigma=x\,dx+y\,dy$, $u=a-x$, $v=b-y$, $L=uv$, $h=ab$. Let $M$ denote the *currently unfilled* ordinary cross area. Sort ordinary originals first, then other originals. Write $P_0$ for the ordinary-original/ordinary-event coefficient, $I_+,I_-$ for the positive and negative row parts of the [smoothed inversion integral](../second-order-rigidity/CORE_ORDER_STABILITY.md). Thus $I_+$ is restricted to $Y(x)>Y_*(x)$, and $I=I_++I_-$. For each missing ordinary pair $f$, let $x_f,y_f$ be its internal radii when filled. Set
$$
 X_D=\int (x_f+y_f)\,df,\qquad R=F(a)-D^2/2-P_0 .
$$
On a possible competing sequence $P_0\to B_*$ by boundedness of the remaining coefficients, the lower comparison and $F(a)\to B_*$. The unconditional estimate $\ell\le L+3\sqrt D$ for ordinary live mass at internal events and the nonnegative fill debits imply $I\to0$. Thus the internal path converges uniformly to the optimal one, and is eventually within the corridor $x\le .005$ when $y\le .49$, $x\ge .31$ when $y\ge .52$. The same conclusion follows from the explicit excursions excluded in the maximum missing degree proof. [Unconditional estimate](../second-order-rigidity/POSITIVE_COLUMN_DEGREE.md) · [Path convergence](../second-order-rigidity/CORE_ORDER_STABILITY.md)

Here are a strengthened receipt and its pointwise companion. There is a nonnegative charge $Z_z(\sigma)$ for each typical rooted star, such that
$$
 R\ \ge\ I_++\tfrac12 I_-+.004X_D+\int Z_z\,d\sigma ,              \tag{2}
$$
and at all contacts of that star its ordinary-original credit is at most
$$
 L+\lambda M+\epsilon x\,\mathbf1_{y\le.49},                       \tag{3}
$$
where $\lambda=3.3\mathbf1_{y<6\epsilon}$ on $y\le.49$, $\lambda=1.18$ on $.49<y<.52$, and $\lambda=1.44$ thereafter. Before ordinary suffix events the bound $h-D$ also applies. The choices at $.49,.52$ can use the bounds of the phase assigned to horizontal motion there. Use early at $.49$, late at $.52$ throughout.

We give the modifications of the published degree-sum proof needed for (2). At a core event put $g_A,g_B$ for the actual excess active masses above $x,y$. Write $A_0,B_0$ for the two internally inactive sets, $A',B'$ for the simultaneous low-degree trims of sizes $u,v$: add the lowest-degree $g_A,g_B$ mass of active vertices to the respective inactive sets. Ties can be refined measurably with an auxiliary uniform coordinate. In any indicated rectangle $U\times V$, write $E_z(U,V)$ for the product of the two present rooted-contact masses therein. None of these cross pairs can earn. They are either missing originals, already witnessed by $z$, or otherwise uncredited. The rectangles use the actual contact history in reference time. Conditional unary lifting and the triangle constraint give the assertion at almost every event for every typical root. Define $Z_z$ casewise as follows.

* For $y\le.49$ and $y\ge6\epsilon$, an active row has live degree $\le\epsilon$. An active column with a live edge has internal degree $\le\epsilon$ and live degree $\le s_0$. The total mass of such columns is at most $1.5g_B$ by the low-degree capacity estimate in the maximum missing degree theorem. The inactive rectangle has size $L-S$ where $S\ge .02v g_A+.98u g_B$. Since $v\ge.077,u\ge.427$, the extra active credits $\epsilon(x+g_A)+1.5s_0g_B$ leave at least $.01v g_A+.1u g_B$ of this slack after charging $\epsilon x$. Set $Z_z=E_z(A_0,B_0)+.01v g_A+.1u g_B$.
* For $y<6\epsilon$ the same charge works if $s_0(y+g_B)\le .8u g_B$, using the trivial active-column bound on the left. Otherwise $(y+g_B)/y<1+s_0/(.8u-s_0)<1.58$, for $y>0$. In each row of current missing degree $m$, the degree-capacity estimate outside $B'$ is at most $2(y+g_B)m/y$. Thus outside $B'$ all live mass is at most $3.3M$. Inside $B'$ the inactive rows have capacity $(u-g_A)v-E_z(A_0,B')$, and all active rows earn at most $\epsilon(x+g_A)$. Set $Z_z=E_z(A_0,B')+(v-\epsilon)g_A$. At $y=0$ there is no $B$ activity and this latter bound needs no $M$.
* In the middle interval, outside $B'$ there are at most $.161M$ live originals by the common degree-sum trim. If $g_A\ge 2\epsilon x/(v-\epsilon)$, bound inside $B'$ by the same inactive-row expression plus $\epsilon(x+g_A)$; the entire active-row cost is covered leaving $Z_z=E_z(A_0,B')+(v-\epsilon)g_A/2$. Otherwise $x+g_A\le1.001x$ and the common $A'$ estimate of the maximum missing degree theorem costs $1.01M$, with no change to its proof (it needs just this last ratio). Bound inside $A'\times B'$ by $L-Z_z$ where $Z_z=E_z(A',B')$. The total fee is at most $1.18M$.
* In the late interval the estimates outside $A',B'$ total at most $1.44M$, by the same two degree-sum trims at $x\ge.31,y\ge.52$. Again $Z_z=E_z(A',B')$.

Together these give the internal reward bound (3) less $Z_z$. Dropping the charge yields (3) at arbitrary reference cuts, including contact events. These estimates also hold with conservative live tags, as every credited original still satisfies all the cited constraints. The early radius $x_0$ reached while $y\le.49$ satisfies $I_-\ge2\cdot10^{-6}x_0$: every such increment makes a negative row inversion with $y\in[.49,.491]$. Consequently $\epsilon\int_{y\le.49}x\,d\sigma\le I_-/2$, leaving all of $I_+$.

For each outstanding $f$, its share of $\int\lambda M\,d\sigma$ is its cumulative $\lambda\,d\sigma$ before that fill. At an early fill this is at most $1.65(.005+6\epsilon)\max(x_f,y_f)$, whereas its debit is at least $\max((a-2s_0)y_f,(b-2\epsilon)x_f)$. At a later fill its debit exceeds $.20$: columns of internal degree above the row cap $\epsilon$ have mass at least $\sqrt{y_f^2-2b\epsilon}$ by pair capacity. Every original at such a column is dead. Those columns together originally miss at most $D$, so their debit is at least $a\sqrt{.49^2-2b\epsilon}-D>.20$ eventually. The middle accumulated bill is at most $1.65(.005^2+(6\epsilon)^2)+1.18(.433^2+.52^2-.49^2)/2<.14$. For a late fill the total is at most
$$
 1.65(.005^2+(6\epsilon)^2)+1.18(x_2^2+.52^2-.49^2)/2
                  +1.44(a^2-x_2^2+b^2-.52^2)/2<.19
$$
with $x_2\ge.31$ at the start of the late interval (use $a\le.433$, $b\le.568$). The debit bounds follow from the same original column and row estimates, or comparison after ignoring columns missing more than $\sqrt D$, as in the cited theorem. Thus at *every* fill at least $.004(x_f+y_f)$ remains. Adding prefix, fills and internal events proves (2). The $Z_z$ term bounds a single typical root uniformly; it is never summed over stars using unnormalized multiplicity.

## 2. Two-sided root rewards

Suppose the original degrees of a rooted star into $A,B$ are $d_A,d_B$, with $d_A\le a-\rho$ for fixed $\rho>0$ and $d_B\to0$. In (1) both tend to zero, but the one-root estimate is stronger. In searching for a violating root, it suffices to take one with $J_z\ge J_f(Y)+o(1)$: all correction terms below vanish as $D,I,R\to0$. Here $J_f$ is the canonical fast-contact reward of PR #8. Marked core/star compactness gives the partial-root equality conditions in the limit: the $A$ contacts are all at projected internal time zero, and the $B$-contact CDF is the continuous radial function $y_*$. Consequently for cumulative contacts $C_A,C_B$ in the projected clock,
$$
 \sup |C_B-y|=o(1),\qquad C_A(\sigma)\longrightarrow \alpha_*
              \quad(\sigma>0\text{ fixed and interior}).              \tag{4}
$$
Indeed $D,d_B\to0$ removes all such defects in the finite rooted samples and preserves the limiting score inequalities; the rooted sampling, rank projection and atom argument are given in [PR #8, §1](../second-order-rigidity/CORE_CHRONOLOGY_STABILITY.md). In particular the lower score bound forces an *equality* limit at the exact complete-core face. This applies also if selecting a different root on every input. Core originals precede all other originals; reference order inside a projected atom fixes every finite credit. The radial comparison uses continuous $L$ and $d\sigma$ has no atoms.

There are two sources of positive error in an upper using $\int L\,d(C_A+C_B)$. By (3) the $\epsilon x$ term is $O(I_-)$ for each star. The fee on the $B$ events is at most $3.3\int M\,dC_B\le3.3X_D+o(D)$: charge to each fill the $B$-contact mass earlier than its actual birth, which is at most $y_f+o(1)$ uniformly, also inside projected ties. The $A$-contact burst at zero must instead retain the fact that only $h-D$ ordinary originals exist.

Fix $0<p<1$, and call $A$ contacts at $y\le .48$ early. This includes original contacts at coordinate zero. All but $o(1)$ of the $A$ contacts are early by (4). Use the constant upper $h-D$ on fraction $1-p$ of this early measure, and (3) on the remaining fraction; this is just a convex upper, requiring no modification of the order. The nonnegative $M$ fee on the retained early part is at most $3.3paD$; the late $A$ fee is $o(D)$. Compared with the canonical $A$ term $ah$, replacing $L$ by $h$ discards a fraction of the contact-delay cost only *before* the early cutoff. In detail the cost discarded is
$$
 (1-p)\int_{\rm early}(h-L)\,dC_A
 \le (1-p)\int_{y\le .48}(a-C_A)(-dL).
$$
This is Tonelli, since the mass of early future contacts is bounded by all future contacts. Thus set $m=a-C_A$, $k=p$ in the early range and $k=1$ thereafter. Up to $O(I_-+X_D)+o(D)$ the contact surplus above $J_f(Y)$ is at most
$$
 -[1-4.3p]aD + \int(C_B-y-km)(-dL),\qquad -dL=v\,dx+u\,dy.       \tag{5}
$$

Root originals earn nothing on the ordinary original prefix, and earn at most $(d_A+d_B)D$ on ordinary fill events. At an internal event write $l_A,l_B$ for their live original masses on the two sides. The exact rectangle constraints give
$$
               l_A C_B\le M,\qquad l_B C_A\le M.                    \tag{6}
$$
Indeed any present opposite contact and live original endpoint have an unfilled ordinary pair between them. For $C_A\ge a/2$ the second fee integrates to $O(X_D)$, since $\int M\,d\sigma\le X_D$ by Tonelli. The remaining cuts $C_A<a/2$ lie in an initial clock interval shrinking to zero by (4). On them $k m/2\ge pa/4$, and half of the $-km$ term of (5) pays $d_B d\sigma$ for large indices because $u,v$ are then bounded below and $d_B\to0$. This payment only changes the effective coefficient of $m$ to $k'=p/2$ on those initial cuts and to $k'=k$ everywhere else. In particular $k'=1$ beyond $y=.48$.

Choose fixed $\eta>0$ sufficiently small that $(1-\eta)a>d_A+\rho/2$ eventually. Where $C_B<\eta y$, (4) gives $y=o(1)$, hence $x=o(1)$ also. The negative term $C_B-y\le-(1-\eta)y$ pays $d_Ay\,dy$ since $(1-\eta)u>d_A$. Its own $A$-increment cost is at most $d_Ax_0^2/2=O(I_-^2)$. Where $C_B\ge\eta y$ and $y>0$, (6) bounds $l_A\,y\,dy\le M\,dy/\eta$, integrating to $O_\rho(X_D)$. For $x\,dx$ at $y\ge.49$ use $l_A\le M/(.49\eta)$ and $\int M\,d\sigma\le X_D$; at $y<.49$ use $d_Ax_0^2/2$ again. This includes the possible initial $y=0$ interval where $dy$ has zero mass.

It remains to pay $W=(C_B-y-k'm)_+$ after the signed payments. Its supremum is $o(1)$ by (4). Choose a fixed $1<c<b/a$ near the limiting split; consider the region $u\ge u_0$ or $u\ge cv$, with $u_0>0$ sufficiently small. On $W>0$ there we have $u-m\ge\gamma u$ for fixed $\gamma>0$: for $u\ge u_0$ use $k'\ge p/2$ and (4), and in the favorable terminal range $k'=1$ and $m<v$. We claim
$$
                              uW\le C_{p,c}Z_z .                      \tag{7}
$$
For a trimmed rectangle $A'\times B'$ its two contact masses are at least $(u-m)_+$ and $(C_B-y)_+$, respectively. For $A_0\times B'$ replace the first lower bound by $(u-m-g_A)_+$ and use the retained multiple of $v g_A$ if $g_A>\gamma u/2$ ($W\le v$). In $A_0\times B_0$ one has in addition $W\le |B_0\cap N_{\rm present}(z)|+g_B$; the charge retains a multiple of $u g_B$ as well. These are all branches in (2). The radial inequalities $\int g\,dx\le2\sqrt{\|g\|_\infty\int xg\,dx}$ and its $y$ counterpart applied to $g=uW$ on this region give $o(\sqrt R)$ for its contribution to $\int W(-dL)$, since $v/u$ is bounded there. On the complementary terminal region $u<u_0$, $u<cv$, use $W\le v$ and $\int v^2(dx+dy)\le C I$ from the two wrong-priority rectangles of [PR #8, §3](../second-order-rigidity/CORE_CHRONOLOGY_STABILITY.md). This costs $O(I)$.

Combining (5)–(7), for every fixed $p,\rho$ on competitive sequences one obtains, as a uniform upper over roots with $d_A\le a-\rho$ and $d_B=o(1)$,
$$
 J_z\le J_f(Y) -[a-d_A-4.3pa]D
          +o(D)+o(\sqrt R)+O_{p,\rho}(X_D+I).                       \tag{8}
$$
The $d_BD$ term is $o(D)$. Uniform upper means absence of an offending sequence after enlarging the displayed fixed constants and the two little-oh moduli. If $R=0$, the radial and inversion costs vanish identically. The qualification to near-equality roots used to derive (4) is justified by selection: an offender has $J_z\ge J_f(Y)+o(1)$ because the displayed correction terms tend to zero, so that (4) necessarily applies. Low-degree roots satisfy the same estimate with $d_A=o(1)$.

## 3. Completing the signed upper for vanishing original degrees

In core units use the exact four-endpoint expansion $P_0+tJ+t^2P_2+O(t^3)$, with bounded coefficients. By (2) the terms $tO_{p,\rho}(I+X_D)$ can be absorbed into an $o(1)$ fraction of $R$. The full $I_+$ is available in (2), while $J_f(Y)-[4F(a)-aF'(a)]\le\sqrt{2I_f(a) I_+}$ by the positive-row bound. At any order competing with the right-hand side of (1) to order $(D+t)^2$, the coarse square in $-R+tO(\sqrt R+D)+O(t^2+D^2)$ gives $R=O((t+D)^2)$. Now $t o(\sqrt R)=o((D+t)^2)$, and completing the sharp square in $I_+$ gives core reoptimization at most $t^2 I_f(a)/2+o((D+t)^2)$.

If $D/t$ is bounded, a competing order has $J\to4B_*$ by its first-order score lower bound, (8) and $R\ge0$. Every joint limit then has $P_2\le\alpha_*(1-\alpha_*)/2$: ordinary originals on exceptional–exceptional slots earn at most this quantity, exceptional-to-core originals vanish in the limit, and exceptional–exceptional originals earn nothing on ordinary events after their two ends have almost all smaller-side contacts. See the marked-face and tie justification in the [isolated comparison](ISOLATED_VERTEX_COMPARISON.md). If $D/t\to\infty$, boundedness of $P_2$ suffices since $t^2=o((D+t)^2)$. Pass to a subsequence for this dichotomy.

Finally the biclique Taylor identity has direct quadratic coefficient $a/2$ and reoptimization coefficient $I_f(a)/2$ in $(1+t)^4F(a/(1+t))$. Their subtraction leaves $-a^2t^2/2$ up to $o((D+t)^2)$. The fill term gives $-D^2/2$, and the one-root term of (8) gives at most $-(1-4.3p)atD+o((D+t)^2)$. After dividing by $(1+t)^4$, take the upper limit of the discrepancy divided by $(D+t)^2$ at each fixed $p$, then send $p\downarrow0$. No joint quantitative convergence in $p,t,D$ is used. This proves (1).

A whole-graph comparison cut has smaller side of mass $a/(1+t)$ if all exceptional vertices are assigned to the larger side. Its unordered edit is $O(D+t)$ including internal exceptional originals. Relocating the cut to the prescribed proportion costs at most $|a/(1+t)-\alpha_*|$ in the limit, and the local curvature of $F$ pays the square of this shift. Consequently (1) gives a strictly positive quadratic loss in actual edit on this entire class. In the [unrestricted local theorem](UNRESTRICTED_LOCAL_RIGIDITY.md), a fixed deficiency on the larger side allows its strictly lossy roots to be included in the uniform upper by compactness, while vertices nearly complete to that side can first be assigned to the core.

Run `python3 -B -S workstreams/junqi/low-degree-attachment-rigidity/verify_trimmed_clock.py` from the repository root to check the numerical inequalities newly used in (2) with exact rational arithmetic. [Verifier](verify_trimmed_clock.py) · [Replay log](trimmed_clock_replay.log)
