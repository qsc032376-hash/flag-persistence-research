# Quantitative projection of a distinguished root onto an optimal ordinary core

**PROVED — ANALYTICAL.** Use ordinary units, $.432\le a\le.433$, $b=1-a$, and a bipartite ordinary core of missing cross mass $D$. Other vertices and triangle witnesses are allowed in the source. Fix one typical root with cumulative contact masses $C_A,C_B$, one-root coefficient $J$, and root degrees $d_A,d_B$. The ordinary coefficient with its actual credit tags is $P_0$. Sort ordinary originals first. Write $x,y$ for ordinary internal radii, and use the increasing sum $w=x+y\in[0,1]$ as the projected path coordinate. A cut inside a burst includes only contacts already made in the actual reference order. Define
$$
 R_+=\max(0,F(a)-D^2/2-P_0),\quad e=R_++30\sqrt D,\quad
                     \epsilon=1000 e^{1/24}.
$$
If $0<\epsilon<1/10$, one can put a single root on the **exact complete ordinary core and its exact maximizing nested-clique path at the same split** with all of the following properties.

* The ideal star preserves every ordinary credit of the maximizing path and has score $J^*\ge J-\epsilon$. It has originals on at most one side, and $|d_S^*-d_S|\le\epsilon$ for $S=A,B$.
* At any source cut of coordinate $w$ and either $S$, its clocks satisfy
$$
 C_S^*((w-\epsilon)^-)-\epsilon\;\le C_S\le\;
                    C_S^*(w+\epsilon)+\epsilon .                    \tag{B}
$$
Use zero to the left of zero and the total side mass to the right of one. The upper CDF includes the full projected burst; the lower CDF uses its left limit. No bound on the size of an arbitrary $A$ burst is needed.
* The actual path coordinates $x,y$ at that cut differ from the maximizing coordinates $x_*(w),y_*(w)$ by at most $\epsilon$.

In particular any required fixed projection tolerance $0<z<1/10$ follows from $R_++30\sqrt D\le(z/1000)^{24}$, using an arbitrarily small external slack at equality. The bound is uniform over the root and over all other exceptional witnesses. Each projected star may use a different vertex ranking. No simultaneous repair of a population of stars is claimed. The zero-deficit case can use arbitrarily small external $e>0$ in every bound below, or the exact-face classification. The result supplies a numerical input to the [ideal-star modulus](IDEAL_ROOT_MODULUS.md); it does not alone fix a radius for the complete unrestricted theorem.

## 1. Remove heavy missing neighborhoods at a quantified cost

For $D>0$ remove every ordinary vertex with missing ordinary degree greater than $k=\sqrt D$. The removed mass $s$ is at most $2k$. Reweight each surviving ordinary class separately and uniformly to its original mass $a$ or $b$. Each multiplier is at most two under the smallness hypothesis. Original marks, birth clocks, and credited death tags are kept on surviving samples. Old witnesses may be discarded, so the old conservative credit tests remain admissible. The new ordinary missing area is at most $4D$, and each missing degree is at most $2k$. For $D=0$ take $s=k=0$.

Couple an original ordinary draw to a reweighted draw identically unless the first lies in the removed population, resampling then within its original class. The mismatch probability is $s$. For the four-ordinary coefficient the change of the disjoint credit integral is at most $4s$ by the union bound, since its integrand is between zero and one. For the one-root coefficient it is at most $3s$: there are four choices of distinguished endpoint before division by four for the two unordered pairs, and each choice uses three ordinary draws. Each cumulative unary mass and each degree changes by at most $s$ at every reference cut. The squared radius on either side is an ordered pair area and changes by at most $2s$. Hence each radius changes by at most $\sqrt{2s}$ and their sum by at most $2\sqrt{2s}$. In this section and the next two, evaluate the reweighted history on its own sum coordinate, still denoted $w$.

Let $g_A,g_B$ be the positive-internal-degree support masses in excess of $x,y$, let $u=a-x,v=b-y,L=uv$, and let $S=L-(u-g_A)(v-g_B)$. Write $E_0$ for the uncredited mass in the rectangle between the actual inactive sets, counting ordinary omissions too. At each cut the ordinary live mass on active vertices is at most $2k$: every typical internally active vertex has live opposite degree at most $2k$ by choosing an internal neighbor and applying the triangle rule and its missing-degree cap. Thus the total ordinary live mass is at most $L-S-E_0+2k$, including at root events. The prefix and ordinary cross fills together earn at most $(ab)^2/2$. Integrating, including the nonnegative smoothed inversions $I$ and pooling terms in the radial path regret, gives
$$
        I+\int(S+E_0)\,d\sigma\le e,\qquad
                    d\sigma=x\,dx+y\,dy.                             \tag{2}
$$
Indeed $F(a)-P_0\le R_++D^2/2$, the reweighted $P_0$ decreased by at most $8k$, and the entire internal clock has length below $.26$. In a pair-random law, choosing an internal neighbor is justified by Fubini on the positive conditional degree set; the missing-degree bound uses conditional probabilities. [Core deficit and capacity proofs](../second-order-rigidity/CORE_ORDER_STABILITY.md)

The unweighted support estimate (4) in the cited proof uses only the radial oppositely ordered priority rectangles and $S\ge(vg_A+ug_B)/2$, so applies to (2). Substitution gives
$$
     \int(g_A^2+g_B^2)\,d\sigma\le1000e,\qquad
     \int(g_A+g_B)\,d\sigma\le24\sqrt e .                            \tag{3}
$$
For instance in either orientation, with side masses $m,n$, the cited $\beta=3n/16>.08$ and $\eta=\min(m/(2n),\beta/(4m))>.035$, $m,n\le.568$. Each side's coefficient of $\int S$ is at most $2/.035$, and its coefficient of $I$ is below $8(.568)/.08+2(.568)/(.035\cdot.08)<463$. Cauchy–Schwarz gives the second assertion.

At a fixed sum coordinate $w$, let the actual $A$ radius differ from $x_*(w)$ by $j\ge0$ in absolute value. Then the $B$ radii differ by the same $j$ in the opposite direction. On the interval of $A$ ranks *between* those radii, monotonicity of both paths forces their two row heights $Y,Y_*$ to differ by at least $j$. This includes cuts on vertical segments, as choices at the endpoint ranks are null. Therefore $j^3\le\int|Y-Y_*|^2dx\le2I/c_b$. In the stated aspect interval $c_b=(3b^2/16-3a^2/16)/y_0>.04$. Consequently
$$
    |x-x_*(w)|=|y-y_*(w)|\le H=(50e)^{1/3}\le4e^{1/3}.             \tag{4}
$$
The ideal sum-clock radii are each 1-Lipschitz.

## 2. Restore exact compatibility along the whole ideal path

On each class rank the vertices by first positive internal activation, splitting ties on an atomless extension. At almost every internal cut the first $x+g_A$ ranks are the actual active rows, and similarly on the other side. The exceptional cut coordinates of jumps in support can be omitted in the integrated estimates. Condition on the distinguished root and refine its unary marks; write $U_A,U_B$ for the actual masses of its present contacts of ranks greater than $x_*(w),y_*(w)$ respectively. Their counterparts in the *truly inactive* sets have product at most $E_0$, since every contact pair there is missing as an original or has already lost its credit at the root witness. The two ideal-inactive masses exceed their respective truly-inactive masses by at most $g_A+H,g_B+H$. Since masses are at most one, (2)–(4) give
$$
                 \int U_AU_B\,d\sigma\le50e^{1/3}.                  \tag{5}
$$
The possible dependence of the actual pair tags on the endpoints does not alter this rectangle bound; any pair credited as an original must satisfy its triple constraint.

This integrated estimate controls *every reference cut*. If both masses at such a cut exceed $j>0$, both remain at least $j/2$ until the sum coordinate increases by $j/2$, because contacts persist and each ideal radius grows by at most the coordinate increment. There is room for the whole increment since each side still has at least $j$ outside its ideal active set. The actual internal time of this interval is at least $j^2/16$, by $((\Delta x)^2+(\Delta y)^2)/2\ge(\Delta w)^2/4$. Thus $j^4/64\le50e^{1/3}$. In particular
$$
                       \min(U_A,U_B)\le q=10e^{1/12}                 \tag{6}
$$
at every cut, including the right limit of projected contact bursts.

Take a regular sum-clock grid with $N=\lceil q^{-1/2}\rceil$ intervals and mesh $l=1/N\le\sqrt q$. At every gridpoint use the cut *after* its projected burst. Choose one side whose $U$ is at most $q$ and mark all these ideal-inactive contacts for postponement. The union of marked vertices has mass at most $(N+1)q\le3\sqrt q$. Also mark the first $2k$ contact mass in each side, refining ties on an atomless space, and all originals on the side with fewer originals. The latter mass is at most $2k$ since the rectangle between the two original neighborhoods is missing and has product area at most $4D$. Marked originals are demoted. The total postponed mass is at most
$$
                       B_0=3\sqrt q+6k .                             \tag{7}
$$
All such contacts are placed at the terminal coordinate. All remaining originals stay original. Round each unmarked contact forward to the next gridpoint, retaining the unmarked originals at zero. At each gridpoint one of the *accumulated* ideal-inactive contact sets is empty up to null sets by the marking rule. In any intervening open interval no contacts are inserted and both ideal active sets increase. The same compatibility holds during a grid burst by inclusion in its final sets, and at the terminal cut by empty inactive sets. Therefore the exact ideal clique path with this star attains the full ordinary lifetime. Cumulative unmarked contacts only move later, by at most $l$. In particular the ideal and reweighted star contact measures differ by at most mass $B_0$ plus a forward displacement of $l$ in the clock comparison (B), with left and right burst conventions. This construction preserves the remaining original neighbors as a subset of a *single side*.

## 3. Preserve the one-root value

Every repaired contact can earn the entire ideal inactive cross mass $L_*$, since its entire insertion history preserves the ideal core and the core originals were sorted first. In the reweighted source the ordinary credit on a contact is bounded by $L+2k$. The target product is 1-Lipschitz in sum coordinate and $|L-L_*|\le2H$. Thus this direction of the one-root comparison costs at most $2k+2H+l+B_0$. The reverse direction on the at most $4D$ ordinary fill mass costs at most $4D$. Core original events precede all distinguished root originals.

At almost every other ordinary internal event consider a truly credited original of the distinguished root which is retained and whose ordinary endpoint is outside the ideal active ranks on its side. If a positive mass of opposite contacts were already present in the repaired schedule at this event, the actual opposite contact mass in the reweighted schedule would be greater than $2k$, since its first $2k$ were marked and any unmarked contact only moves later. No root original could in fact still survive against more than $2k$ opposite contacts, by its core endpoint's missing-degree cap. An endpoint outside the ideal active ranks has no ordinary internal neighbor there. These two observations ensure all such retained truly credited originals can still be credited in the repaired schedule. Zero-mass instantaneous incidences are irrelevant for the continuum credit test. Endpoint-grid times have zero internal event mass; terminal postponements do not affect this comparison.

On either side let $r_S$ be the mass of truly credited root originals *inside* the ideal active ranks at the event. Their square has no actual present internal edge up to null sets: an internal edge between two such endpoints would have already witnessed the deaths of their corresponding root originals. In the side of mass $m$, write $z,g,z_*$ for its radius, excess support and ideal radius. Actual internal ordered area is $z^2$ inside the first $(z+g)$-rank square. The absent area in the first $z_*$-rank square is therefore at most $(z+g)^2-z^2+|z_*^2-z^2|\le 2m(g+H)$. This follows by first bounding absent area on the first $z$ ranks by the entire shortfall on the active square. Hence by (3), (4), and Cauchy–Schwarz,
$$
       \int(r_A+r_B)\,d\sigma\le 12e^{1/6}.
$$
For example $(r_A+r_B)^2\le4(g_A+g_B+2H)$ and the clock length is below $.26$. Thus the ideal star's own live mass at actual clock events loses at most the last integral plus $B_0$. Finally the ideal and actual primitives $\sigma=(x^2+y^2)/2$ differ by at most $H$ under the same sum clock. The ideal live-root-original mass is nonincreasing in the suffix, with total variation at most one. Integration by parts changes its integral by at most $H$ on replacing actual by ideal ordinary time. We have proved
$$
                J^*\ge J-3s-2k-3H-l-2B_0-4D-12e^{1/6}.              \tag{8}
$$
Here $3s$ restores the input star's score. Its original degrees change by at most $s+B_0$ each. Restoring its original reference coordinate costs at most $2\sqrt{2s}$ in sum clock and $s$ in unary contact masses. The original radii themselves cost at most $\sqrt{2s}$ per side; use the 1-Lipschitz ideal radii for the former clock displacement. Since $k\le e/30$, $s\le2k$, $H\le4e^{1/3}$, $B_0\le3\sqrt{10}\,e^{1/24}+6k$ and $l\le\sqrt{10}\,e^{1/24}$, all score, degree, and clock errors asserted above are less than $1000e^{1/24}$. This completes the proof.

For an independent direct consequence of the original trimmed receipt, before trimming or passing to ranks write $H_c=(C_A-x)_+(C_B-y)_+$. Then $H_c\le100Z_z$ at each internal event in that receipt: on true inactive sides recover the two advance masses up to the charged support excesses $g_A,g_B$, and on a trimmed side the enlarged inactive set already recovers its entire advance. The missing product costs at most $v g_A+u g_B$ on the untrimmed sides, each with multiplier at least $.01$. Hence $\int H_c\,d\sigma\le100R_+$. If both aggregate excesses exceed $j$, they remain above $j/2$ through the next $j^2/8$ internal time by the square-root radius modulus. The residual masses leave enough time for this interval. Thus their minimum is at most $(3200R_+)^{1/4}$ even inside contact bursts. The projection theorem uses the stronger rank-sensitive test (6), which controls identities of the contacts as well as their numbers. [Underlying trimmed receipt](../low-degree-attachment-rigidity/UNIFORM_TRIMMED_CLOCK.md)

From repository root run `python3 -B -S workstreams/junqi/effective-local-radius/verify_bridge.py` to check rational constant envelopes and the exact postponement rule on 30,000 small rank grids. The finite replay checks the construction; proof of its general validity is in §§2–3. [Verifier](verify_bridge.py) · [Replay log](bridge_replay.log)
