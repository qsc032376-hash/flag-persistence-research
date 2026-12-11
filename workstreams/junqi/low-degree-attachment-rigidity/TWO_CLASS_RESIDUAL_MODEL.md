# Exact second-order loss for the two-class band

**PROVED — ANALYTICAL, restricted class.** In whole-graph units let $a=\alpha_*$ and $b=1-a$. The exceptional classes have masses $r/2,r/2$ on the larger side. Their respective sets of original neighbors in $A$ are disjoint, have mass $\sqrt r$, and every pair between the two exceptional classes is original. There are no originals from them to the ordinary larger side $B_0$. In $A\times B_0$ omit the cyclic band $0\le (u-v)\bmod 1<\beta$, in normalized coordinates $u,v\in[0,1]$, where $\beta=Lr^2/[a(b-r)]$. This describes the asymptotic designated-prefix objective; all suffix orders are allowed. For **every fixed** $L>0$,
$$
 q(H_r)=B_*-\left(\frac{a^2}{2}+L K\right)r^2+o(r^2),           \tag{C1}
$$
where
$$
 y_0=\frac{b+\sqrt{b^2-3a^2/4}}2,\qquad
 K=\frac{y_0^2}{2}-\frac{y_0^3}{3b}
                 +\frac{a^2}6(1-y_0/b)^3 .
$$
In particular $.05143316925710<K<.05143316925711$ and $a^2/2>.09356$. The true prescribed-size edit is $D_*=ar+o(r)$, so the gap divided by $D_*^2$ converges to $1/2+L K/a^2$. Neither the $r^{3/2}$ original attachment mass nor the $r^2/4$ internal original mass was deleted at a per-edge cost in the upper bound.

## 1. Ordinary-core deficit that can be retained

Use units in which the ordinary core has mass one. Write $U=1-r$, $t=r/U$, $a_c=a/U$, $b_c=(b-r)/U$, $D=Lr^2/U^2$. Each core row has missing mass $D/a_c$ and each column has missing mass $D/b_c$. Let $\kappa$ be the larger of these two numbers. At ordinary internal edge masses $i,j$, use radii $x=\sqrt{2i}$, $y=\sqrt{2j}$, inactive capacity $P=(a_c-x)(b_c-y)$, and clock $ds=x\,dx+y\,dy$. Write $g_A,g_B$ for the masses actually internally active beyond $x,y$. Then the inactive-product slack is
$$
 S=P-(a_c-x-g_A)(b_c-y-g_B)\ge0.
$$
Let $I$ be the complete-biclique regret of the scalar path, and $P_0$ the actual four-core contribution in core units. Each exceptional root has a contact process. Put $E_z(s)$ equal to the product of its contact masses in the *internally inactive* portions of the two sides, at that event, using a unary lifting for a conditionally random contact law. Every pair in that rectangle fails to earn a core-original credit. Throughout the note one first sorts ordinary originals before exceptional originals, which preserves the triangle-free prefix area and all suffix states.

For clarity, the static reserve below can be used simultaneously with the root comparison, including when every structural hole lies in a root-witness rectangle. Among the currently inactive pairs let $H_I(s)$ be the mass of ordinary holes. Their union with each root-witness rectangle has mass at least $\gamma H_I+(1-\gamma)E_z$ for any **fixed** $0<\gamma<1$. The reserve counts a union and does not require disjoint witnesses.

A vertex capable of supporting an original core credit at positive internal degree has internal degree at most $\kappa$ and live degree at most $\kappa$. The first bound uses its live opposite endpoint's original omissions and the second uses any one of its internal neighbors. In a side of radius $x$ and active mass $x+g$, let $w$ denote the mass of vertices of positive degree at most $\kappa$. Pair capacity gives $x^2\le(x+g-w)^2+2\kappa w$. Thus $w\le g+\sqrt{2\kappa w}\le g+w/2+\kappa$, and $w\le2g+2\kappa$. Counting either active endpoint gives, for the actual live ordinary mass $\ell$,
$$
 \ell\le P-S-\gamma H_I-(1-\gamma)E_z
                        +2\kappa(g_A+g_B)+4\kappa^2.               \tag{C2}
$$
At root events the same argument without the negative terms gives $\ell\le P+O(\kappa)$. On potentially competing sequences $P_0\to B_*$, since noncore credits cost $O(t)$ in either direction and the four-core upper is $F(a_c)+O(\kappa)$. The latter follows by integrating (C2) without negative terms, using the full path upper and the bound $(a_cb_c)^2/2-D^2/2$ for the prefix and fills. This in turn forces $I,\int S\,ds\to0$. The radii converge uniformly in the internal clock to the unique optimal biclique path. It finishes both sides together. On every fixed compact initial clock interval both residual masses are bounded below, so $S\ge[(b_c-y)g_A+(a_c-x)g_B]/2$ controls $\int(g_A+g_B)ds$ there. The omitted clock interval near the terminal point has arbitrarily small length. Therefore $\int(g_A+g_B)ds=o(1)$. The integrated positive error in (C2) is $o(\kappa)$. [Core path convergence](../second-order-rigidity/CORE_ORDER_STABILITY.md)

For uniform marginals, ordinary holes outside the inactive product have mass at most $D[(x+g_A)/a_c+(y+g_B)/b_c]$ by counting the union of their two possible active endpoints. Hence
$$
 \int H_I\,ds\ \ge\ D\big(K+o(1)\big),\qquad
 K=\int[1-x_*(s)/a-y_*(s)/b]_+\,ds.                             \tag{C3}
$$
Here $x_*,y_*$ are the limiting optimal radius paths at the whole-graph limiting aspect. This estimate uses only row and column marginals and is uniform over the support's possible activation orders. Combining (C2)–(C3) with the four-core prefix/fill accounting gives a number $\varepsilon_r=o(r^2)$ such that
$$
 \Delta=F(a_c)-P_0-\gamma D K+\varepsilon_r
            \ \ge\ I+\int S\,ds+(1-\gamma)\int E_z\,ds            \tag{C4}
$$
for every typical root. All errors in reaching (C4) are independent of $z$. The projection of ordinary-cross fill events to the ordinary internal clock causes no loss of their upper bound: each such event earns at most $a_cb_c-D$ ordinary originals. Formula (C4) is also valid with $I+\frac12\int S$ on the right if some slack is spent pointwise.

## 2. Apply the one- and two-root bounds without paying $O(r^{3/2})$

Write the full score in core units as $P_0+tJ+t^2P_2+O(t^3)$ according to the number of exceptional endpoint positions in an ordered pair of disjoint edges. The higher coefficients are bounded by the four-endpoint probability model. In finite graphs overlapping endpoints have only $O(1/n)$ total weight. The set of feasible limiting marked laws includes conservative death tags, and sorted finite samples attain all strictly credited disjoint pairs. [Ordered-law sampling](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)

Let $Y$ denote the scalar internal path. On any competing sequence the imperfect-core root-clock bound, with the reserve (C4), gives
$$
 J\le J_f(Y)+o(\sqrt\Delta)+O(\kappa)+O(\Delta^2),\qquad
 J_f(Y)\le4F(a_c)-a_c F'(a_c)+\sqrt{2I_f(a_c) I}.               \tag{C5}
$$
Only a neighborhood of the jointly maximizing core and root face can violate the proposed upper at order $r^2$: $P_0\le F(a_c)+o(r^2)$, the other coefficients are bounded, and $J\le4B_*+o(1)$ by the rooted compactness comparison. Any such violation forces $J\to4B_*$. On that face the limiting exceptional vertices have empty original core neighborhoods. For a distinguished root whose individual $J_z$ could violate the first inequality, its $B$-contact CDF therefore converges uniformly to $y_*$, and its $A$ contacts concentrate at internal coordinate zero.

Here is how ordinary holes enter (C5). At a root event ordinary live mass is at most $P+O(\kappa)$. Root originals can earn at most their initial degree $d$ per ordinary internal event until the root has more than $\kappa$ contacts on $B_0$. They all die thereafter because every ordinary row misses at most $\kappa$ on $B_0$. Noninternal ordinary fill events contribute at most $dD$. Before this stopping coordinate $C_B\le\kappa$, and including the positive term $C_B$ in the contact integral incurs at most $O(\kappa)$. With $C_B$ replaced by zero there, the signed contribution is at most
$$
 \int(d x-y(b_c-y))\,dx+(d-a_c+x)y\,dy .
$$
The stopping coordinate tends to zero, and the amount of premature $A$ growth there is $O(I)$ by the strictly wrong initial priority ordering. Hence the last display is at most $O(I^2)$. Beyond the stop put $W=[C_B-y-(a_c-C_A)]_+$. The qualitative contact convergence gives $\|W\|_\infty=o(1)$. On the region where $a_c-x$ stays away from zero or $a_c-x\ge c(b_c-y)$, $1<c<b/a$, the elementary witness estimate is
$$
 (a_c-x)W\le C(S+E_z).
$$
It follows from the two truly inactive contact sets and the activity slacks, as for a complete core. Within the complementary terminal region the inverted-priority estimate controls $\int(b_c-y)^2(dx+dy)$ by $C I$. The radial Cauchy–Schwarz estimate against $x\,dx,y\,dy$ now gives $o(\sqrt\Delta)+O(\Delta)$ for the remaining contact surplus; the latter $O(\Delta)$ is itself $o(\sqrt\Delta)$ as $\Delta\to0$. A fixed factor $1-\gamma>0$ in front of $E_z$ changes only constants. This establishes the stated use of the reserve. [Imperfect-core comparison](ROOT_CLOCK_PERTURBATION.md) · [Contact inequality and terminal proof](../second-order-rigidity/CORE_CHRONOLOGY_STABILITY.md)

On the same jointly maximizing limit,
$$
                        \limsup P_2\le ab/2.
$$
Indeed two exception-to-core pairs can contribute only if their designated edge was original; its conditional mass tends to zero. A core original at an exception–exception event contributes at most $ab/2$ in all. Conversely an exception–exception original contributes zero at core internal events in the limit: by every positive internal coordinate its two ends share almost all ordinary $A$ contacts. Core originals precede it in the prefix and ordinary core fill events have limiting mass zero. This covers the entire class $E_1\times E_2$ of originals without dropping those pairs or assuming independent root schedules. The claims for limits use joint sampling of both exceptional vertices, retaining their correlations and contributions before passing to the limiting face. [Two-exception face term](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

Combining (C4)–(C5) and completing the square in $-\Delta+t\sqrt{2I_f(a_c)\Delta}$ gives
$$
 U^{-4}q(H_r)\le F(a_c)+t[4F(a_c)-a_cF'(a_c)]
        +t^2[I_f(a_c)/2+ab/2]-\gamma DK+o(r^2).
$$
To justify the little-oh, first complete a coarse square with a fixed enlarged coefficient along a sequence purporting to violate the desired upper; this forces $\Delta=O(t^2)$. Outside that range the negative term $-\Delta$ dominates. Now use the sharp square bound, and $t\kappa=o(r^2)$. The identity $I_f(a)/2=6B_*+a^2F''(a)/2-a/2$ and Taylor's formula for $(1+t)^4F(a_c/(1+t))$ turn the whole-graph inequality into
$$
 q(H_r)\le B_*-[a^2/2+\gamma LK]r^2+o(r^2).
$$
In this calculation $a_c/(1+t)=a$, so the side proportion is the intended whole-graph optimum. Take a limsup for each fixed $\gamma<1$, then send $\gamma\uparrow1$. This obtains the full coefficient $LK$ without having spent any witness credit twice.

The optimal core first grows $B$ alone up to $y_0$, the larger root of $y(b-y)=3a^2/16$. The initial $A$ plateau then runs at that fixed $y_0$. In (C3) the integrand first vanishes at $x=a(1-y_0/b)$, inside that plateau, and stays zero afterwards. The integrals of $(1-y/b)y\,dy$ and $(1-y_0/b-x/a)x\,dx$ give the displayed value of $K$. The rational interval for $a$ proves the plateau inclusions and the enclosure for $K$ directly. See the reproduction note below.

## 3. A schedule attaining the upper coefficient

Temporarily designate only the cross originals, and set $M=r(a-\sqrt r)+Lr^2$. Fill all $M$ missing cross pairs first. Follow the full optimal biclique internal order at the whole-graph split. On its larger side activate $E=E_1\cup E_2$ first; within the ordinary larger side use increasing rank $1-v$. Within $A$ use increasing rank $u$. The full reference and this cross-only schedule have the same physical graphs. Their difference before internal growth is precisely $M^2/2$ in limiting normalized units. Afterwards exactly those missing originals whose two endpoints are still internally inactive are charged. All exceptional-endpoint holes are dead by ordinary radius $r$; their integrated loss is at most $ar^3/2$ since there are at most $r^2/2$ internal events up to this point and no smaller-side step.

Within the band, $u$ is uniform and $v$ is uniform on the arc $[u-\beta,u]$ modulo one. For any interval threshold on $v$, replacing $v$ by $u$ changes its membership with probability at most $2\beta$ by the union of intervals near the two circle boundaries. The two inactive endpoints under the counterordered ranks therefore have joint band probability
$$
 \left[1-x/a-(y-r)_+/(b-r)\right]_++O(\beta)
$$
at every ordinary step of the full optimal path (including its initial exceptional steps). Its difference from $[1-x/a-y/b]_+$ is $O(r+\beta)$ uniformly. The integrated loss of band edges is $Lr^2[K+O(r+\beta)]$. This explicitly uses the geometry of the band for attainment.

Restore the internal originals $I=E_1\times E_2$ by moving those pairs from their positions in the initial larger-side clique growth to just after the cross-original block, before the cross fills. All originals now form one triangle-free prefix. Until the end of the first $r$ fast ranks, no exceptional vertex has any contact with an ordinary larger-side vertex; there is also no ordinary internal edge. Consequently every ordinary core original is live for **every** fill and every internal pair among the exceptions, before as well as after the move. Pair those events by their own labels. The only old designated originals that can lose credit at these paired events are the exceptional-to-$A$ originals, of total mass $P=r^{3/2}$. Their lost contribution is at most $P(M+r^2/2)=O(r^{5/2})$. Once this early block has finished, both orders are in identical states and the surviving old designated originals coincide. New internal-original credits are nonnegative. This supplies a legal filtration through the designated triangle-free prefix and the lower bound in (C1). Here a suffix through a *designated* prefix may use insertions creating no triangle.

On any optimal-size comparison cut, each exceptional vertex requires cross degree at least $a$ and has actual total degree at most $\sqrt r+r/2$. Summing the resulting mismatch over $E$ overcounts at most the area $r^2/2$ inside $E$. The planted cut has discrepancy $M+r^2/4$. These bounds give $D_*=ar+o(r)$. The upper proof also identifies the constraint on profitable timings: near equality each typical root places nearly all its $A$ contacts by internal coordinate zero, and its $B$ contacts follow ordinary activation in the limit. Internal exceptional originals cannot both survive ordinary internal events and retain this contact schedule.

## 4. Scope and verification

All of (C1) remains valid for arbitrary proportions of exceptional classes of total mass $r$, with any triangle-free internal graph, if each root has all its core originals on $A$, the largest root degree tends to zero, and the prefix is triangle-free. In particular neighborhoods at the scale $r^\theta$ work for every fixed $\theta>0$, with arbitrary overlaps between nonadjacent exceptional vertices. For adjacent exceptional vertices triangle-freeness requires their neighborhoods to be disjoint. The upper uses just the empty limiting core degree, joint-face term and root clocks. The same lower construction moves the actual subset of internal originals as a single operation whose cost is at most $P(M+r^2/2)=o(r^2)$. No bound on the number of exceptional types was used. For arbitrary ordinary masks with **uniform** row and column omission mass and the same $Lr^2$ area, the upper bound in (C1) remains valid by (C3). The displayed matching lower uses reverse-rank alignment of the band; general masks need not have that property. For nonconstant marginals with both maximum degrees $O(r^2)$, one may simply discard the reserve $\gamma DK$ and still obtains the strictly negative coefficient $a^2/2$. The upper also covers the zero-band limit. For diffuse masks at all relative scales, a second proof identifies the exact leading shape functional as a minimization over the two ordinary activation rankings. [General mask expansion](DIFFUSE_MASK_VALUE.md)

The analytic expansion refers to the graph-size limit at each $r,L$. It is not an exact finite barcode or a claim about unrelated macroscopic defective prefixes. Rounding and sampling the stated band and block schedules produces finite triangle-free prefixes with these limiting scores. Arbitrary orders along blow-ups satisfy the corresponding upper comparison by the disjoint-four-vertex projection. The $o(r^2)$ is uniform along the specified approaching family for fixed $L$ and has no asserted effective threshold.

Run from the repository root:
```sh
python3 -B -S workstreams/junqi/certify_constant.py
python3 -B -S workstreams/junqi/low-degree-attachment-rigidity/verify_two_class.py
```
The second program bounds its single square root by integer square roots after exact rational rescaling, checks the initial-clock break and encloses $K$ and the two coefficients. It uses the already certified aspect interval from the first program. [Replay output](two_class_replay.log)
