# Second-order rigidity on the fast side

All masses here are fractions of the **whole** vertex set. Cross-pair counts use unordered units. A complete biclique with smaller side of mass $x$ and larger side of mass $b=1-x$ has optimized normalized lifetime $F(x)$. In a neighborhood of $a=\alpha_*$ we have $x<b$; the initial pooled growth block is on the larger (fast) side and reaches at least radius $3b/4$. Write $\kappa=-F''(a)>0$. The restricted formula proves analyticity near $a$ and strict negativity of the second derivative. [Biclique optimum, §§4–6](../BIPARTITE_OPTIMUM.md)

## Fast columns with full biclique support

Let $Y$ have mass $e_f<3b/4$ on the fast side. All losses of cross-pair density from one are in columns $Y$. Write $d(y)=\int_A(1-W(v,y))\,dv$ and $D=\int_Y d(y)\,dy$. The prefix has no internal edges. For this paragraph assume $W>0$ almost everywhere across the biclique, so its indicator support really is the complete biclique. Let $V_W$ denote the supremal asymptotic designated-original score for this graphon. Then
$$
 \frac{D^2}{2}\ \le\ F(x)-V_W\ \le\
 \frac{D^2}{2}+\frac12\int_0^{e_f} r^2 d^\downarrow(r)\,dr
 \ \le\ \frac{D^2}{2}+\frac{D e_f^2}{6}.                         \tag{1}
$$
Here $d^\downarrow$ is the decreasing rearrangement. For $D=0$ the statement includes the complete biclique. The constant $1/6$ in the last error estimate improves the bound from simply multiplying all missing originals by the length of the early block.

For the lower bound on loss use the support purification inequality $V_W\le V_{1_{W>0}}-(\int(1_{W>0}-W))^2/8$ with ordered-pair integral $2D$. For the upper bound on loss, fill all missing cross pairs first. The pre-internal score is $(xb-D)^2/2+(xb-D)D=(xb)^2/2-D^2/2$. Replay an optimal complete-biclique path, putting $Y$ first in larger-side growth and ordering it by decreasing missing degree. During this block there is no smaller-side event. At larger-side growth radius $s$, missing originals with still inactive endpoint mass $\int_s^{e_f}d^\downarrow(r)\,dr$ would have earned the full-biclique credit on slots $s\,ds$. After the block none remain at inactive fast endpoints. Integrate, exchange the order of integration and obtain (1). Ordering tied degrees on an atomless extension or approximating them by finite degree bins gives the same bound. The last inequality follows by integrating $(r^2-s^2)(d^\downarrow(r)-d^\downarrow(s))\le0$ over the square. Rounded blow-ups and graphon sampling of the prescribed crosses realize these schedules. **This construction and the upper bound on loss apply unchanged even if some crosses have density zero.** The support argument for the opposite inequality needs actual full support. Under condition (3) below the middle upper bound on loss is an **equality** for the unrestricted envelope of every full-support fast-column graphon; see (4a). [Support purification](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md) · [Earlier fast-column family](../asymptotic-rigidity/COUNTEREXAMPLES.md)

## Tangent directions and the quadratic form

Let $e$ be the total mass replaced or added in whole-graph units. Suppose the retained $(1-e)$ core has smaller-side proportion $a+u e+o(e)$, and the fraction of exceptional mass assigned to the smaller side tends to $\omega$. The completed smaller-side proportion satisfies $x=a+(u+\omega-a)e+o(e)$. Suppose all omissions have full support as in (1), their fast columns have mass $e_f\le e$, and $D/e\to\delta$. Taylor expansion and (1) give the exact coefficient
$$
 B_*-V_W=\tfrac12\big[\kappa(u+\omega-a)^2+\delta^2\big]e^2+o(e^2). \tag{2}
$$
For full clones $D=0$ the exact value for every $e$ is $F(x)$. In particular, at a fixed optimal core, assigning the fraction $a$ of the clone mass to the smaller side is a genuine zero-curvature direction, with equality at every $e$ if this fraction is exact. For a unit core and added masses $s,t$ on its smaller and larger sides, normalize by $(1+s+t)^4$. The Hessian of the normalized loss at $(0,0)$ is $\kappa vv^\top$ with $v=(1-a,-a)$, since the completed proportion is $(a+s)/(1+s+t)$. If the unnormalized score is desired, it is exactly $(1+s+t)^4F((a+s)/(1+s+t))$; the common volume factor contributes its own linear and quadratic terms.

For fixed fractions $p_i$ of exceptional mass and limiting mean column deficits $d_i$ on fast groups, $\delta=\sum_i p_i d_i$. Thus the squared term includes every cross term between the mean deficits. The coefficient vanishes exactly when the completed split is stationary to first order and $D=o(e)$. For example omissions of positive density only between two exceptional populations on opposite sides have $D=O(e^2)$. With $x=a$ their loss under full support is $O(e^4)$ by (1) and is at least $D^2/2$. There cannot be a strictly positive quadratic loss in exceptional mass alone for all perturbations. Formulas (1)–(2) require a consistent bipartition of the whole prefix. In a general triangle-free extension two roots sharing a positive mass of original core neighbors cannot have an original edge between them: integrate the triangle indicator over the common neighborhood. Disjoint original neighborhoods permit additional edges among exceptional types, subject to the remaining triangle constraints. Such edges can have mass of order $e^2$ and are outside (2); agreement of single-root tangents does not determine their contribution. The [general second-order envelope](SECOND_ORDER_ENVELOPE.md) also records possible changes in the optimizing order at this scale.

## Binary one-rectangle deletion, exact completion-first optimum

Set $A=X\sqcup C$, $B=U\sqcup Y$, $|X|=c$, $|Y|=e$, $|A|=x$, $|B|=b>x$. Delete exactly $X\times Y$ from the complete original cross; $D=ce$. Let $V_{\rm fill}$ allow every internal chronology **after all holes are filled**. If
$$
  e<3b/4,\qquad e^3/6\le(3b/4-e)\,3(b^2-x^2)/16,               \tag{3}
$$
then
$$
 V_{\rm fill}=F(x)-\tfrac12(ce)^2-\tfrac16 c e^3.                \tag{4}
$$
This includes every sufficiently small $e$ uniformly in $c$ when $x$ lies in a compact subinterval of $(0,1/2)$. Formula (4) computes a feasible lower construction for the unrestricted suffix even when (1)'s support argument is unavailable.

*Proof.* For internal edge masses $i,j$ use radii $s=\sqrt{2i}$, $r=\sqrt{2j}$ on $A,B$. The respective active masses (nonisolated vertices) are at least $s,r$. In a filled cross, a surviving original has both ends inactive. At fixed active masses $s',r'$ the most such originals is
$$
 (x-s')(b-r')-(c-s')_+(e-r')_+ .
$$
Indeed the inactive missing rectangle is minimized by activating $X,Y$ vertices first. This expression is nonincreasing in each active mass (the surviving set decreases under these nested activations), so $s',r'$ can be replaced by $s,r$. Nested cliques growing with $X,Y$ first attain the bound at every internal cut. Thus optimization reduces to monotone paths of these two radii, with full reward $(x-s)(b-r)$ and missing reward $(c-s)_+(e-r)_+$ on measures $s\,ds+r\,dr$. This also follows from the finite edge-capacity bound and its uniform continuum limit.

Let $s_0$ be the total $A$ radius inserted strictly before the $B$ radius first reaches $e$ (choosing either convention at a horizontal segment at $e$ only weakens the estimates when the convention is used consistently). The lost missing credits during $B$-steps up to $e$ are at least $(c-s_0)e^3/6$, since $\int_0^e(e-r)r\,dr=e^3/6$. All other missing credits are nonnegative.

There is also full-biclique regret from mixing the early increments. In the pairwise integral over radial increments $(s,r)$ the path receives $s(x-s)$ when the $A$ increment goes first, or $r(b-r)$ when $B$ goes first. To see this, split the full reward integral into its $s\,ds$ and $r\,dr$ terms and integrate the remaining opposite radius as the mass of later increments. Iron each priority $v(m-v)$ by replacing its first $3m/4$ radii by their average $3m^2/16$. The cumulative integrals can only increase: the average on $[0,z]$ is $mz/2-z^2/3$, maximal at $3m/4$. The weight of later opposite increments is nonincreasing, giving the ironed upper bound by integration by parts. Merging the two ironed lists in decreasing order without interrupting either initial plateau attains the integral of their pointwise maximum, since each end of a plateau has the same cumulative integral as before. In particular an actual path's full regret is at least its inversion loss relative to these ironed priorities.

For every one of the $s_0$ early $A$ increments and every $B$ increment in $[e,3b/4]$ the order is inverted by at least $3(b^2-x^2)/16$. Full regret is therefore at least $s_0(3b/4-e)3(b^2-x^2)/16$. Add the missing credits and apply (3) to get loss at least $ce^3/6$ after the fill. The optimal full path with the first $e$ fast radii drawn from $Y$ attains it. The pre-internal loss is exactly $(ce)^2/2$. ∎

**General fast-column formula.** For every measurable $0\le W\le1$ as above (including binary graphons with any pattern of holes), condition (3), with $e=|Y|$, gives
$$
 V_{\rm fill}(W)=F(x)-\frac{D^2}{2}
                    -\frac12\int_0^e r^2d^\downarrow(r)\,dr .       \tag{4a}
$$
If $W>0$ almost everywhere on the cross, the unrestricted $V_W$ **equals** the right-hand side. Thus the cumulative column deficit determines the entire correction, with no information about correlations between the missing rows of different columns needed. At a homogeneous missing degree $c$ the correction beyond the quadratic loss is exactly $ce^3/6$.

For the upper bound in (4a), at any cut take subsets of the internally active vertices of masses precisely $s$ and $r$ on the two sides. These subsets exist on the atomless space since actual active masses are at least those radii. The original weight on the complement rectangle of these subsets upper-bounds the actual surviving score. At a fast-side step with $r<e$, discarding the $s$ active rows lowers the missing degree of each remaining fast column by at most $s$. Discarding $r$ columns then leaves missing weight at least
$$
 \int_r^e (d^\downarrow(v)-s)_+\,dv
 \ \ge\ \int_r^e d^\downarrow(v)\,dv-s(e-r).
$$
Thus the deficiency during these fast steps is at least $\tfrac12\int_0^e r^2d^\downarrow(r)\,dr-s_0e^3/6$. The full regret pays for the second term by (3), exactly as above. The decreasing-degree schedule used for (1) gives the reverse comparison. Finally the fixed-prefix support-completion **identity** permits all positive-density omissions inside the support to be filled first. When the support is the complete biclique its complement consists solely of internal pairs; therefore its optimum is precisely $V_{\rm fill}(W)$. [Exact support-completion identity, Theorem 2](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)

**Early-order stability.** Let $\gamma=(3b/4-e)3(b^2-x^2)/16-e^3/6$. The same calculation yields the pathwise deficit $V_{\rm fill}-V(\pi)\ge\gamma s_0$ for any completion-first chronology. In particular if (3) is strict, every $\eta$-optimal completion-first path accumulates at most $\eta/\gamma$ of smaller-side radius before the larger-side radius reaches $e$. At exact equality $s_0=0$. If the cross is positive almost everywhere, for almost every early radius $r\in(0,e)$ the actual active fast set has precisely mass $r$: a surplus over $r$ would discard a positive integral of $W$ over that surplus times the whole small side and make the survivor bound strict there. Its internal active square is therefore complete up to null sets by capacity equality. Equality in the rearrangement bound also forces this active set to contain the largest missing degrees, up to ties: exchanging equal-mass subsets in the reverse degree order would strictly increase its removed deficit. The early fast cliques of every optimal completion-first representation are consequently nested in decreasing deficit order. The fixed-support identity supplies at least one such optimal representation for the unrestricted full-support envelope.

## Which binary chronologies can improve on (4)?

There is an exact accounting identity for arbitrary suffix orders, even ones interleaving fill events and internal edges. We state the finite identity to avoid any implicit continuity assumption about first witnesses. Write $h$ for the original edge count, $m=|X||Y|$, and let $\pi$ be a suffix. Let $\pi^+$ move all the $m$ fills to the beginning and retain the relative internal order. At every internal event $j$, compare the two states *after that same internal edge*. Let $G_j$ be the number of originals alive in $\pi$ but dead in $\pi^+$. At each fill event $f$ let $T_f$ be the number of live originals after that event in $\pi$. Then for designated-original lifetime,
$$
 Q_H(\pi)-Q_H(\pi^+)=\sum_{j\ {\rm internal}}G_j-
                              \sum_{f\ {\rm fill}}(h-T_f).        \tag{5}
$$
Both orders have identical prefix reward. All $m$ fill events in $\pi^+$ earn $h$. At each paired internal cut the filled graph contains the old graph; every surviving original there survives in the old order. This proves (5). Equivalently, compared with the score of the *complete original* on that internal order, subtract $m(m+1)/2$, subtract the missing crosses whose two ends are still inactive at each internal event, and then add the right-hand side of (5).

The positive summands in (5) are narrowly localized. At a cut call a vertex internally inactive if it has zero degree in its own side. An exposed $v\in U$ has positive internal degree but no internal neighbor in $U$; an exposed $w\in C$ has positive internal degree but no internal neighbor in $C$. Every saved original belongs to one of
$$
 (X_{\rm inactive}\times U_{\rm exposed})\quad\text{or}\quad
 (C_{\rm exposed}\times Y_{\rm inactive}).                        \tag{6}
$$
An original between $C$ and $U$ has both endpoints adjacent to every opposite vertex in the original graph. Any incident internal edge therefore kills it even in $\pi$. For $xv\in X\times U$ an internal edge at $x$ is always a witness via $v$; an internal edge at $v$ to another $U$ is always a witness via $x$. The remaining possibility is exactly the first set in (6). Within this set the edge is saved precisely if **every** internal neighbor of $v$ lacks a present contact to $x$ at this cut. Exchanging the roles gives the second set and the corresponding test with $C,Y$. These tests account for every possible common neighbor in a bipartition. The [finite checker](verify_second_order.py) verifies (5) transition by transition and tests (6) against explicit common-neighbor intersections on all 8,480 states of three small rectangles. [Replay](verify_second_order.log)

Consequently every order in which the integrated count from (6) is at most the fill penalty in (5) is dominated by completion first. In particular this holds if the two saved sets are empty at every internal cut. A sufficient activation condition is that whenever a vertex of $U$ has an internal neighbor in $Y$ it already has one in $U$, and whenever a vertex of $C$ has an internal neighbor in $X$ it already has one in $C$. The actual saved sets can also be empty because enough fills have already occurred. The class of orders with $G_j=0$ includes all completion-first orders as well as safe delayed fills; its optimum is exactly (4) under (3). An unrestricted improvement over (4) requires the *actual* saved credits to exceed the fill penalty. The condition is necessary; comparison with the optimum over internal paths can demand more. Exact counterexamples away from the optimal split already show why treating all binary holes as a full-support graphon would fail. For binary fast columns of fixed positive missing degree near the optimal split, (4) gives the sharp completion-first quadratic loss; establishing this loss for arbitrarily interleaved suffixes remains open. [Binary obstructions](../asymptotic-rigidity/COUNTEREXAMPLES.md)
