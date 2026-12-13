# J1 · The score price of a sharp internal-original obstruction

Use limiting designated-original rewards in unordered pair units; the prefix is triangle-free and the suffix arbitrary. Let $h$ be its original mass, $\sigma=h-\int f^2$ the one-edge triple mass, and $I$ the internal original mass left by a maximum cut. Write $\alpha=\alpha_*$, $h_*=\alpha(1-\alpha)$, $B_*=F(\alpha)$, $k=2/h_*$. All little-oh claims below are sequential as $h\to h_*$, $0<\sigma\to0$. This is an analytical deduction, conditional on the cited core and star estimates. It does not assert macroscopic exclusion.

**Results.**

1. For every such sequence,
$$
 B_*-q\ \ge\ \frac{\alpha^2}{2} I-o(\sigma^{3/2}).                 \tag{1}
$$
In particular, benchmark deficit $o(\sigma^{3/2})$ forces $I=o(\sigma^{3/2})$. A stronger nonnegative term is available on the right below.
2. If $I/\sigma^{3/2}\to 2/(3\sqrt3 h_*)$, set $t=\sqrt{\sigma/3}$. Then
$$
 B_*-q\ \ge\ \left[\frac{k\alpha^2}2+\frac{\alpha}6-
              \frac{229}{15360 k}+o(1)\right]t^3.                   \tag{2}
$$
The coefficient is sharp, about $0.83264314532$ in $t^3$ or $0.16024224803$ in $\sigma^{3/2}$. This is not a bound with that latter constant on all small-defect prefixes.
3. On the fixed-density sharp five-cycle family from SHARP_MAXCUT_INTERNAL.md, (2) is an equality to leading order for the optimized score. The attaining orders grow a common smaller-side contact set across the roots, with a simultaneous partial burst at zero and a nontrivial final catch-up.

## Inputs and units

The structural input is SHARP_MAXCUT_INTERNAL.md. The following analytical inputs are from [Junqi's tree at 7c808e7](https://github.com/qsc032376-hash/flag-persistence-research/tree/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi):

* U = low-degree-attachment-rigidity/UNRESTRICTED_LOCAL_RIGIDITY.md §§1–2, especially its uniform one-star upper (4).
* T = low-degree-attachment-rigidity/UNIFORM_TRIMMED_CLOCK.md, especially (2)–(4), (7) and the radial estimate following (7).
* C = second-order-rigidity/CORE_ORDER_STABILITY.md, (3), (5)–(7).

Here $I$ always means internal original mass, not the clock inversion in those files; write $J_{\rm inv}$ for the latter. We work in the limit first, or with arbitrarily fine finite approximations at each fixed parameter. An expansion at scale $t^3$ is not claimed uniformly without finite rounding errors.

## 1. Geometric preparation and the equality case

Start with a maximum cut, smaller side first. Its internal mass and missing mass are $O(\sigma)$ and its sides converge to $\alpha,1-\alpha$ by the structural input. First use the half-degree marking in that input, with exceptional set $E_0$ of mass $O(\sigma)$ and independent retained sides. For a root write $p\le p'$ for its two retained original degrees. Then $pp'=O(\sigma)$ and
$$
 I\le\int_{E_0}p+O(\sigma^2).
$$
For any fixed $\delta>0$, retain as special roots just $p\ge\delta\sqrt\sigma$. They all have both degrees $O_\delta(\sqrt\sigma)$; omitted roots contribute at most $O(\delta\sigma^{3/2})$ to this integral, with the implied constant independent of $\delta$.

For the equality hypothesis in (2), instead choose the high group $p\ge\sigma^{2/3}$ from the structural input. Write $\sigma_C$ for one-edge triple mass entirely within the half-degree retained core. Its proof gives
$$
 p\le(1+o(1))\sqrt{\sigma_C},\qquad
 |\text{high group}|\le(\sigma-\sigma_C)/(h_*-o(1)),\qquad
 \sigma_C\ge pp'(1-o(1))
$$
uniformly there. The dropped integral is $O(\sigma^{5/3})$. Equality and uniqueness of the maximum of $\sqrt z(1-z)$ force $\sigma_C/\sigma\to1/3$, group mass $(k+o(1))t^2$, and $p/t\to1$ in probability on the group. The last inequality forces $p'/t\to1$ there too. Discarding $o(t^2)$ mass gives a special group with both degrees $(1+o(1))t$ uniformly.

In fact these roots see a common approximate square hole. For one such root, with rectangle area $pp'$, let $D_0$ be all holes in this retained core and $e_0=|E_0|$. The actual estimate before the last relaxation in the structural input is
$$
 \sigma_C\ge (1-e_0)pp'-(p+p')D_0+(1/2-2e_0)(D_0-pp').
$$
Thus $D_0=t^2+o(t^2)$. Two special rectangles both contained in the same holes have intersection at least $t^2-o(t^2)$; since their side lengths are $(1+o(1))t$, on each side their neighborhoods have symmetric difference $o(t)$. The score upper will not require exact common neighborhoods.

## 2. A fixed finer core and the competitive scale

Fix an arbitrarily small positive cap $\eta<10^{-52}$. Apply the removal and simultaneous reassignment in U §1 to the maximum cut, using threshold $\eta/4$ instead of its fixed threshold. Its proof only uses that the cut approaches the optimal proportions and has vanishing discrepancy. For this cut the removed mass is $O_\eta(\sigma)$; the final ordinary core is bipartite with both absolute omission caps $\le\eta$, and residual roots miss a fixed positive amount of both sides. All special roots stay outside because their degrees vanish. The two retained cores differ on $O_\eta(\sigma)$ vertices, so their degrees for any special root differ by $O_\eta(\sigma)$, also after renormalizing. Henceforth normalize the finer core to one, with masses $a\to\alpha,b=1-a$, absolute missing area $D=O_\eta(t^2)$, roots of total mass $r=O_\eta(t^2)$ and special group mass $r_s=O(t^2)$, where $t=\sqrt{\sigma/3}$ in both cases. Write $d$ for a special root's original degree into $B$, the larger ordinary side.

We need only consider $q\ge B_*-O(t^3)$ since the proposed losses are $O(t^3)$. Sort the ordinary originals first. Use internal radii $x,y$, internal measure $ds=x\,dx+y\,dy$, $u=a-x,v=b-y,L=uv$. Let $R=F(a)-D^2/2-P_0$ where $P_0$ is actual ordinary-only reward, including external suppressions. The ordinary score tends to $B_*$ by boundedness of the other coefficients and T's upper. Thus T's receipt gives $J_{\rm inv}+X_D=O(R)$ and $R\ge\int Z_z\,ds$ for each typical root. By U (4), C (6)–(7), a root's one-root coefficient satisfies
$$
 J_z\le J_f(Y_*)+O_\eta(D+\sqrt R),\qquad J_f(Y_*)=4F(a)-aF'(a).
$$
Here $J_f(Y)$ is the canonical contact reward for the actual path, $ah_c+\int L\,dy$ with $h_c=ab$, and $J_f(Y)-J_f(Y_*)\le O(\sqrt R)$. The core-plus-star expansion with remaining terms $O(r^2)$ and C (7) give
$$
 R\le O(t^3)+O_\eta(r\sqrt R+rD+r^2),\qquad R=O_\eta(t^3),
$$
using $F(a/(1+r))\le B_*$. Consequently $x=O_\eta(t^3)$ while $y\le .49$ by C (3), and $\sqrt R=o(t)$. All nonspecial roots can be bounded by $J_f(Y_*)+o(t)$ uniformly. In every fixed-$\eta$ argument the little-oh may depend on the fixed thresholds.

## 3. Two debits with no overlap

For one special root let $C_A,C_B$ be its contacted masses, including originals, and $m=a-C_A$. In the early region $0\le y\le d$, put $C(y)=C_A$ when $B$ reaches radius $y$, with the chronological convention at bursts. Every $B$ increment is counted once. For its original $B$ contacts one has $C_B\ge d$ after the prefix. At any such cut the ordinary live credit $\ell$ satisfies
$$
 \ell\le L-C_A(d-y)+6\eta d+O_\eta(t^3).                          \tag{3}
$$
Indeed for actual active masses $X\ge x,Y'\ge y$, every active endpoint has live degree $\le\eta$ by choosing one internal neighbor. Among inactive endpoints the contacted rectangle cannot earn, so
$$
 \ell\le (a-X)(b-Y')-(C_A-X)_+(d-Y')_++\eta(X+Y').
$$
The first two terms together are nonincreasing in both active masses. For $X+Y'\le6d$ replace $X,Y'$ by $0,y$, and use $bx=O_\eta(t^3)$. For $X+Y'>6d$ the loss relative to $h_c$ is at least $(\min(a,b)/2-\eta)(X+Y')>a d$, sufficient since $ay+C_A(d-y)\le ad$. On initial original-to-$A$ events the possible absence of prior $B$ contacts costs at most $O_\delta(t^2)$ per slot as $C_A=O_\delta(t)$ there. One can also order the rooted $B$ originals before the rooted $A$ originals.

**Ordinary debit.** In T (2) retain the early charge $[C_A(d-y)-6\eta d-O_\eta(t^3)]_+$ instead of its earlier $Z_z$ on $y\le d$. This is permissible by (3): all allowed positive fees in T (3) remain unchanged, and at each cut the maximum of the two admissible charges works. Thus
$$
 R\ge\int_0^d C(y)y(d-y)\,dy-3\eta d^3-o(t^3).                    \tag{4}
$$
Use this per root, or average over the special group with **probability** weights, never summing without normalization.

**Star debit.** We claim
$$
 J_z\le J_f(Y_*)-\frac{a^2d}2-\frac12\int_0^d m(y)^2dy
                  +6a\eta d+o(t).                                  \tag{5}
$$
Here and below these are uniform upper estimates on the chosen special group. To check uniformity it suffices to select any sequence violating the proposed bound by a fixed positive multiple of $t$. Its score tends to $4B_*$ by the preceding upper, so T (4) holds: $\sup|C_B-y|=o(1)$ and $C_A\to\alpha$ at every fixed positive interior core time. Both original degrees are $O_\delta(t)$ (or $O(t)$ on the equality group). Root-original reward after the ordinary prefix is $o(t)$: ordinary fill slots cost $O_\delta(tD)$; on any initial internal interval of length $s_0$ use $O_\delta(ts_0)$, and thereafter use T (6), since $C_A,C_B$ are bounded away from zero and $M\le D$. Then let $s_0\downarrow0$.

For contacts use T (3) outside (3)'s improvement: all its fees integrate to $O_\eta(D+J_{\rm inv})=o(t)$ against contact mass. Integrating $L$ by parts relative to $J_f(Y)$ gives $\int(C_B-y-m)(-dL)$. On $y\le d$ the $C_B-y$ term costs $o(t)$ since its supremum vanishes and the variation of $L$ is $O_\delta(t)$. The negative $m$ term retains $-a\int_0^d m\,dy+o(t)$ since $x=O_\eta(t^3)$. On $y>d$ the positive part $W=(C_B-y-m)_+$ costs $o(t)$: apply T (7) with delay coefficient one and its following radial estimate restricted to that region. Explicitly on $u\ge u_0$ or $u\ge cv$ it has $uW\le C Z_z$ and bounded $v/u$, giving $O(\sqrt R)$ by splitting each radial integral at $\sqrt R$; on the remaining terminal region it costs $O(J_{\rm inv})$. The use of T (7) here is only for the contact term; no root-original payment or extra delay reservation is required.

Finally (3) improves the early $A$ slots by $\int_0^a c(d-y(c))_+dc$ up to $6a\eta d+o(t)$, where $c$ ranks contacts in their reference order, even inside a burst. By Tonelli this integral is $\int_0^d C(y)^2dy/2$. Combine $am+C^2/2=a^2/2+m^2/2$ and use C (6). This proves (5). The ordinary debit (4) counts ordinary events; (5) counts root contacts. They are different credits.

## 4. General consequence and exact optimization at the endpoint

Using (5) in the four-endpoint expansion and retaining $R$ gives
$$
 (1+r)^4\big[F(a/(1+r))-q\big]\ge R+
 \int_{\rm special}\left[\left(\frac{a^2}2-6a\eta\right)d+
                  \frac12\int_0^d m(y)^2dy\right]dz-o(t^3).           \tag{6}
$$
For (1), discard the nonnegative terms $R$ and the square. The integral of $d$ over the special group is at least $I-O(\delta\sigma^{3/2})-O_\eta(\sigma^2)$ by §1. First pass to the limit in the sequence, then let $\eta,\delta\downarrow0$. This proves (1), since $F(a/(1+r))\le B_*$. The aspect loss $B_*-F(a/(1+r))$ is retained in (6) at each fixed threshold.

For (2), uniformly $d=t+o(t)$ and $r_s=(k+o(1))t^2$. Extend or truncate the integrals to $t$, costing $o(t^3)$ in total, and average (4) over the special group. After division by $t^3$, the right side of (6) is at least the group average of
$$
 \frac{k\alpha^2}{2}+\int_0^1
 \left[(\alpha-m(ts))s(1-s)+\frac{k}2m(ts)^2\right]ds
 -O(\eta)-o(1).
$$
Here $m$ is nonincreasing. The decreasing least-squares projection of $f(s)=s(1-s)$ is $G=3/16$ up to $3/4$ and $G=f$ thereafter: $\int_0^z(G-f)=z(3/4-z)^2/3$ up to $3/4$ and zero beyond it. Thus $\int m f\le\int m G$ by integration by parts, with equality for $m=G/k$. This choice is feasible since $3/(16k)<\alpha$. Completing the square and using $\int_0^1G^2=229/7680$ proves (2) after $\eta\downarrow0$.

## 5. Matching schedule

Take the cyclic masses $(r_0,w,y_0-w,x_0-w,w)$ with $r_0=k w^2$, $x_0+y_0=1-r_0$, $x_0 y_0=h_*+w^2-2r_0w$ and $x_0\to\alpha$. This is the fixed-density family in SHARP_MAXCUT_INTERNAL.md. In ordinary units let $d=w/(1-r_0)$, $r=r_0/(1-r_0)=k d^2+O(d^4)$, $a=x_0/(1-r_0)=\alpha+O(d^2)$. Here $d/t\to1$. The core lacks just the $d$-by-$d$ root neighborhood rectangle $P\times Q$.

Sort ordinary originals first, then all remaining originals. Fill $P\times Q$ before further events. No ordinary original dies during these fills: roots still contact only $P,Q$, and no ordinary internal pair is present. Use the optimal nested ordinary path with $Q$ first on $B$. During $0\le y\le d$ let all roots have the same nested $A$ contact prefix containing $P$, of size
$$
 C(y)=a-G(y/d)/k .
$$
At zero insert the burst from $d$ to $C(0)$ in increasing $A$ rank, synchronizing roots one rank at a time. Continue synchronously as $C$ grows. After $y=d$, all $A$ contacts are present; insert each remaining root-to-$B$ contact exactly at that ordinary $B$ activation. Finish any root-root edges last. This limiting schedule is obtained with vanishing-width common rank blocks at each fixed $d$; rounding errors can be sent to zero before $d\downarrow0$.

At an early ordinary internal event the missing live area beyond the ideal path is exactly $C(y)(d-y)$: the inactive $Q$ portion cannot earn opposite the common contacted prefix, including the holes never designated. After $d$ the ideal ordinary live area is restored. The core prefix-plus-fill loss is $d^4/2$. At early root-to-$A$ rank $c\ge d$ the ordinary credit is exactly $a(b-y)-c(d-y)$ in the limit, and initial original ranks contribute only $O(d^2)$ error per root to this formula. The first $d$ root-to-$B$ ranks earn the ordinary prefix mass instead of their canonical activation reward, differing in total by $O(d^2)$ per root. Later such ranks earn exactly $L$. Dropping nonnegative root-original and multi-root credits gives a lower bound matching (4)–(6) with $\eta=0$ up to $o(d^3)$, by the same Tonelli identity. The aspect loss is $O(d^4)$ since $a/(1+r)=\alpha+O(d^2)$. Thus this schedule attains (2) to leading order.

The companion replay checks the rational pooling identities, an independent finite-grid isotonic optimization, and convergence of the schedule integrals. These checks concern the new arithmetic and chronology; they do not independently reprove the cited analytical inputs.

## 6. Optimality of the universal coefficient in (1)

For any fixed $K>0$, repeat the last construction with $r_0=K w^2$ and the same equations for $x_0+y_0,x_0y_0$. Simply take $C(y)=a$ throughout, a complete initial burst. The calculation in §5 gives
$$
 B_*-q\le(K\alpha^2/2+\alpha/6)w^3+o(w^3),\qquad
 I=K w^3,\quad \sigma\sim(1+Kh_*)w^2 .
$$
The last two facts follow by taking the smallest adjacent class product and counting one-edge triples as in SHARP_MAXCUT_INTERNAL.md. If a larger fixed coefficient than $\alpha^2/2$ worked in (1), choose a **fixed** $K$ with $\alpha/(6K)$ less than that improvement, then let $w\downarrow0$. This contradicts the displayed schedule even with an arbitrary $o(\sigma^{3/2})$ allowance. No uniformity in $K$ is needed.
