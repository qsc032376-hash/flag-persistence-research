# Attaching isolated vertices and roots of vanishing degree

## An exact finite comparison over an arbitrary core

**PROVED — ANALYTICAL, FINITE.** Let $C$ be any triangle-free designated prefix on $m$ vertices with $h$ originals, and let $I_k$ consist of $k\ge1$ vertices without any original incidences. Suffixes are unrestricted. In the unnormalized finite credit convention there exists an optimal order for $C\sqcup I_k$ in which all pairs within $I_k$ are inserted immediately after the original prefix and every group of $k$ contacts with the same core vertex is inserted consecutively.

More precisely, choose a complete core order $\pi$ starting with all originals, a permutation of the $m$ core vertices, and an interleaving of the resulting single star with the core suffix. Let $L_i$ be the set of live original edges after the first $i$ core insertions in the core-only order; let $U_j$ be the first $j$ vertices in the star permutation. At a post-event state $(i,j)$ put
$$
                     l(i,j)=|L_i\setminus E(C[U_j])|.
$$
Then
$$
 Q^*(C\sqcup I_k)=\binom{k}{2}h+
  \max_{\pi,\,U,\,\mathrm{interleaving}}\left(
        \sum_{\rm core\ events}l(i,j)+
           k\sum_{\rm star\ events}l(i,j)\right).                 \tag{1}
$$
In particular the maximum term, considered as a function of the integer $k$, is the restriction of a convex piecewise linear function. It records the price in core credits when the star advances, even at finite size. For fixed core and vertex orders the remaining maximization is a longest path on the $(i,j)$ grid: incrementing $i$ earns $l(i,j)$ and incrementing $j$ earns $k l(i,j)$, disallowing star steps before the end of the prefix.

**Proof.** An internal exceptional event cannot witness a triangle on a core original; putting all such events just after the prefix earns $h$ on each and is optimal. From any remaining order choose an exceptional vertex whose own $m$ contact events earn at least the mean over all $k$. Delete the other stars. Every previously live core original survives at the retained events, because deletion only removes witnesses. The live graph there is exactly $L_i\setminus E(C[U_j])$: a single additional vertex witnesses a core original precisely when both endpoints have already contacted it. Now repeat the retained contact with each core vertex as a block of $k$ copies. All copies have the same previously contacted core vertices at block boundaries. After the first contact in a block the remaining copies cause no further death, since they repeat exactly the same witness possibilities. Core-event credits have not gone down; the $k$ copies earn at least the old total at star events. Conversely each displayed order is feasible. This proves (1). Complete-core extremality and high original core degrees were not used.

Writing $Q_C(\pi)$ for the projected core score, equation (1) equivalently maximizes
$$
 Q_C(\pi)+k\sum_{\rm star\ events}l(i,j)
             -\sum_{\rm core\ events}|L_i\cap E(C[U_j])|
$$
in addition to the explicit within-isolate term. The witness debit in the last sum is taken once even if every isolate witnesses the same edge. Several independently optimized stars need not be compatible in the presence of exceptional originals; the synchronization theorem uses true isolation. [Finite replay](verify_isolated.py)

## A signed comparison on a defective core with small missing degrees

**PROVED — ANALYTICAL, ASYMPTOTIC.** Normalize the core to mass one and use unordered pair masses. Its designated originals form a subgraph of a biclique with proportions $a\to a_*=\alpha_*$ and $b=1-a$. Write $t\downarrow0$ for exceptional mass in core units, $D_c$ for core hole area, $h=ab$, and $\kappa$ for the maximum original missing degree on either core side, in absolute core units. Assume $\kappa=o(t)$ and $\sup_z d_z\to0$, where $d_z$ is total original degree into the core. Neither an inequality between $d_z$ and $t$ nor one-sided neighborhoods are required. Any triangle-free pattern of exceptional originals, including arbitrary internal exceptional edges, is allowed. Then in whole-graph units
$$
 q(H)\le F\!\left(\frac{a}{1+t}\right)
                   -\frac{a_*^2}{2}t^2+o(t^2).                    \tag{2}
$$
The remainder is uniform along sequences satisfying these hypotheses. It is a sign at the scale of the squared exceptional mass, also for $d_z\ll t$, $d_z\asymp t$, or $t\ll d_z\to0$. It does not bound the remainder relative to an arbitrarily smaller true edit. Indeed low-degree vertices themselves require order-$t$ edits when the core is near the optimal split.

Here are the signed accounting and both stopping-time estimates. Write $x,y$ for the square-root radii of inserted internal core mass, $ds=x\,dx+y\,dy$, $u=a-x$, $v=b-y$, $L=uv$. The actual nonisolated masses internally are $X=x+g_A,Y=y+g_B$ and
$$
 S=uv-(u-g_A)(v-g_B)\ge (v g_A+u g_B)/2.
$$
At a core internal event, define $E$ as the product of the two actually inactive masses less the mass of credited originals with both endpoints inactive. Thus both original core holes and triangles through exceptional witnesses can contribute to $E$. A missing or lost original is counted once, irrespective of the number of witnesses. Let $I$ denote the ironed priority inversion cost and $P$ the two nonnegative pooling interruption costs from [PR #8](../second-order-rigidity/CORE_ORDER_STABILITY.md). Put $R=I+P+\int(S+E)ds$.

An internally active vertex incident with a live original has internal degree at most $\kappa$, since all its internal neighbors were missing at the opposite endpoint. Its own live degree is at most $\kappa$, by choosing an internal neighbor. In the continuum this last assertion holds almost everywhere: integrate the common-witness constraint over internally present neighbors, then divide by the positive internal degree. Write $w$ for the internally active mass of degree at most $\kappa$ on side $A$. Internal pair capacity gives $x^2\le(X-w)^2+2\kappa w$ by counting pairs outside and incident with that set. Thus $w\le g_A+\sqrt{2\kappa w}\le g_A+w/2+\kappa$. The exchange on $B$ gives the same bound. Consequently all live originals with an active endpoint have mass at most $2\kappa(g_A+g_B)+4\kappa^2$. Prefix plus all core-cross fills earn at most $h^2/2-D_c^2/2$ in the core-core coefficient $P_0$: the original mass is $h-D_c$ and each fill earns at most that much. Integrating over internal events and applying the unweighted square-support estimate of PR #8 gives
$$
 P_0\le F(a)-D_c^2/2-R+C\kappa\sqrt R+C\kappa^2.                \tag{3}
$$
Indeed that support estimate uses only internal capacity and order inversions to bound $\int(g_A^2+g_B^2)ds\le C( I+\int S ds)\le CR$. Constants are uniform in a compact neighborhood of $a_*$. In particular the reoptimization uses the same inversion cost already contained in $R$; (3) does not charge it independently a second time.

For a typical distinguished root write $C_A(s),C_B(s)$ for cumulative present contacts in core coordinates, with right limits after a burst, and $m=a-C_A$. At its contact events core credits are at most $L+O(\kappa)$ by the active-endpoint estimate above. Within the original prefix the simpler upper $h$ suffices. Its own originals earn at most $d_zD_c$ on core fill events and nothing on core-original events after sorting core originals first. Use the baseline contact functional $J_f(Y_{\rm path})$ from PR #8, equation (5) there, where $Y_{\rm path}(x)$ records the $B$ radius at an $A$ increment. To bound $J$ it is enough to select an offending root if the proposed average bound fails.

Along a potential violation of (2), first $P_0\to B_*$ by bounded coefficients; (3) implies $R\to0$. The radius paths converge uniformly to the optimizer and each selected root with $J_z\ge J_f(Y_{\rm path})+o(1)$ converges along subsequences to an empty root on that maximizing face. More precisely, for a possible positive excess take $J_z>J_f+\epsilon\sqrt R+C_0\kappa$; its lower limit is $4B_*$. The distinguished-root compactness of [PR #8](../second-order-rigidity/CORE_CHRONOLOGY_STABILITY.md) works unchanged: the vanishing core holes and original root degree disappear in sampled prefix patterns, while death tags retain every surviving triangle constraint. The internal core birth mass still gives its continuous projected clock. On the maximizing face the empty root fills $A$ by coordinate zero and contacts $B$ exactly at activation. We deduce $\sup_s|C_B(s)-y(s)|\to0$, and $C_A(s)\to a_*$ for every fixed positive interior $s$. This qualitative convergence is sufficient; it is applied only to a positive violating excess.

Let $s_A,s_B$ be the infima of projected coordinates where $C_A,C_B$ respectively exceed $\kappa$. Both tend to zero. A root original to $B$ can earn on at most $s_A$ units of internal core time, since any greater-than-$\kappa$ mass of present $A$ contacts cannot all be missing at its opposite $B$ endpoint. The bound for an original to $A$ is $s_B$. Thus own credits at these core events are at most $d_Bs_A+d_As_B$, where $d_A+d_B=d_z$. The contact-event surplus against the fast baseline, up to $O(\kappa)$, is
$$
                  \int(C_B-y-m)(-dL),\qquad -dL=v\,dx+u\,dy.       \tag{4}
$$
This is integration by parts with continuous $L$, including all core-coordinate-zero original and fill contacts. The strict mass thresholds cause no ambiguity: before a first exceedance the relevant mass is at most $\kappa$, and at later coordinates it exceeds $\kappa$. An atom at the exceedance is a single coordinate for the atomless internal clock; reference order fixes actual post-event credit at bursts. These are upper bounds also if a conservative tag dies earlier.

If $s_B\le s_A$, until $s_A$ we have $m\ge a-\kappa$ and $\sup(C_B-y)_+=o(1)$, so the signed contact term is at most $-(a/2)[h-L(s_A)]$. This pays $d_zs_A$ for small $d_z$, since $h-L(s)\ge\min(a/b,b/a)s$. If $s_A<s_B$, use the $-m$ term until $s_A$ in precisely this way to pay $d_Bs_A$. Use $C_B-y\le\kappa-y$ through $s_B$ to pay for $d_As_B$, up to $O(\kappa+R^2)$. Indeed
$$
 d_As_B-\int_0^{s_B} y(-dL)
   =\int_0^{s_B}(d_A x-yv)dx+(d_A-u)y\,dy
   \le d_A x(s_B)^2/2 .
$$
Here $u>d_A$ for large indices since $s_B\to0$. And $x(s_B)=O(I)=O(R)$ by the fixed early priority gap before $y=.49$. The $\kappa$ term integrates to at most $h\kappa$. No original contribution is charged past $\max(s_A,s_B)$.

After both thresholds, put $W=(C_B-y-m)_+$. The paid core-witness bound needed in PR #8 is valid even with missing core crosses:
$$
 E\ge p\,(u-m-g_A)_+,\qquad W\le p+g_B,
$$
where $p$ is the mass of present contacts in the internally inactive $B$ vertices. Indeed each pair in the inactive contact rectangle is either missing as an original or killed by this root. Its mass is part of $E$ in either case. This bound holds individually for almost every root by Fubini on the two core endpoints; we are bounding a mean over roots, not summing one full core budget for each root. The post-threshold estimate in [PR #8, §3](../second-order-rigidity/CORE_CHRONOLOGY_STABILITY.md) now applies with $R$ as budget. On the nonterminal and favorable terminal regions $uW\le C(S+E)$ and $v/u$ is bounded, while $\sup W=o(1)$. The square-root radial estimate therefore gives $o(\sqrt R)$. On the unfavorable terminal region $u<cv$ for a fixed $1<c<b/a$, its total $v^2(dx+dy)$ is $O(I)$, so the charge there is $O(R)$. Consequently
$$
 J\le J_f(Y_{\rm path})+o(\sqrt R)+O(\kappa)
 \le 4F(a)-aF'(a)+\sqrt{2I_f(a)R}+o(\sqrt R)+O(\kappa).           \tag{5}
$$
The constant $I_f$ and the second inequality come from the sharp positive inversion estimate in PR #8. The same proof covers $R=0$ by setting its charged terms to zero.

Finally work with the polynomial $P_0+tJ+t^2P_2+O(t^3)$ in core units. Along the violating sequence (3), (5), and $\kappa=o(t)$ force $R=O(t^2)$ by completing the square (otherwise $-R$ dominates $O(t\sqrt R+t^2)$). The core's imperfect-support errors $\kappa\sqrt R+\kappa^2$ and the rooted error $t\kappa$ are now $o(t^2)$. Every limiting law is on the joint empty-root maximizing face. Its direct coefficient satisfies $P_2\le h_*/2$, $h_*=a_*(1-a_*)$: core originals on exceptional-to-exceptional slots earn at most $h_*/2$, while no limiting exceptional-to-core original exists. A limiting exceptional-to-exceptional original earns nothing on core events, because it was sorted after core originals and at positive internal coordinates both endpoints already contact almost all of $A$. Thus no unconditional allowance of order $I_E$ is required for internal exceptional originals. Continuity of the marked direct coefficients gives the same limsup for the varying laws. The reoptimization term is at most $t^2 I_f(a)/2+o(t^2)$. PR #8 identifies $a/2+I_f(a)/2$ with the quadratic coefficient of $(1+t)^4F(a/(1+t))$, whose linear coefficient is $4F(a)-aF'(a)$. Using $a_*/2-h_*/2=a_*^2/2$ and restoring whole-graph units proves (2).

For the explicit two-class test the ordinary band has $\kappa=O_L(r^2)$ on both sides, while $t=r/(1-r)$, and every exceptional core degree is $\sqrt r/(1-r)\to0$. The whole smaller comparator proportion is precisely the planted $a_*$; (2) gives $q(H)\le B_*-a_*^2r^2/2+o_L(r^2)$ despite $I_E=r^2/4$. This holds with any admissible original pattern inside the two exceptional classes. Core missing degrees can exceed $t$ even when their total area is $O(t^2)$. The trimmed-clock receipt below handles such concentration, and the [unrestricted local theorem](UNRESTRICTED_LOCAL_RIGIDITY.md) applies it after removing and reassigning vertices at the minimizing cut.

The [trimmed-clock theorem](UNIFORM_TRIMMED_CLOCK.md) removes the $\kappa=o(t)$ hypothesis under the fixed ordinary degree caps and retains the signed square $-(D_c+at)^2/2$; it treats both contact directions. To replay the independent finite comparison, run `python3 -B -S workstreams/junqi/low-degree-attachment-rigidity/verify_isolated.py` from the repository root. It checks ordinary subset DP against (1) in 102 cases, covering every labeled triangle-free core on one through four vertices with one or two isolates. [Replay log](isolated_replay.log)
