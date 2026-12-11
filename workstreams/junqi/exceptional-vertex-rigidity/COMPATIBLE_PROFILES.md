# When several exceptional types attain their one-root bounds together

**PROVED — ANALYTICAL.** The core has mass one and optimal proportions $a=\alpha_*, b=1-a$. The exceptional population has conditional probability law $\nu$ and no exceptional-to-exceptional originals. Its original core neighborhoods are prescribed binary measurable sets. Write $N_z$ for the neighborhood of root $z$, and $d_z$ for its mass. Nonempty neighborhoods are on one side of the complete core. Let $d_0$ be the unique crossover in $(0,b)$ of $g(d)=a^2d-ad^2/2-d^3/6$ and $(b-d)^3/6$. The certificate places it in $(.102579550375,.102579550376)$. Degrees $d<d_0$ on $B$ use the $g(d)$ branch of the envelope. [One-root proof](EXCEPTIONAL_PROFILE_OPTIMIZATION.md) · [Rational crossover](verify_constants.log)

**Compatibility theorem.** For this fixed population, in unnormalized core units,
$$
 V'(0+)=4B_*-\int\lambda(S_z,d_z)\,d\nu(z)
$$
if and only if there is one measurable rank $R:B\to[0,b]$, pushing core measure to Lebesgue measure, with the following properties for almost every exceptional root. Equalities of sets are modulo null sets.

| Original neighbors | Requirement on the common rank |
|---|---|
| On $B$, $0<d_z<d_0$ | $N_z=\{R<d_z\}$. |
| On $B$, $d_0<d_z<b$ | $B\setminus N_z=\{R<b-d_z\}$. |
| On $B$, $d_z=d_0$ | Either of those two requirements. |
| On $A$, or empty, or all of $B$ | No rank restriction. |

In particular, selected initial sets at equal masses must coincide. At unequal masses they must be nested. Root clocks may differ between types.

## Necessity

The [first-variation formula](FIRST_VARIATION.md) attains the derivative as the maximum of $J$ on the face $P_0=B_*$. If the integral upper is attained, almost every root must attain its individual upper because all root deficits are nonnegative. There is one $B$ activation rank on the entire core, given by clique growth on this maximizing face. Write $c=.47$, $k=.49$; the branch estimates below use §§2–3 of the [one-root analysis](EXCEPTIONAL_PROFILE_OPTIMIZATION.md).

For a partial root on $B$, consider first the early branch, in which its first positive $A$ contacts start at larger-side rank $r\le c$. Necessarily $N_z\subseteq\{R\le r\}$ and $d\le r$. Its loss is at least
$$
 f_d(r)=a^2r-ar^2/2-[r^3-(r-d)^3]/6.
$$
Here $f_d(d)=g(d)$ and $f_d(c)\ge g(c)$. The function is strictly concave in $r$. Put $m=b-d$. When $m\le k$, the strict estimate $g(c)>k^3/6$ makes $f_d(c)$ strictly larger than the target minimum loss. When $m>k$, use $g(c)>a^2(b-k)\ge g(d)$. Thus this branch can attain equality only when $g(d)$ is minimal and $r=d$. The inclusion and the two equal masses then give $N_z=\{R<d\}$.

In the late branch, $m>k$ gives strictly greater loss than $g(d)$. If $m\le k$, the comparison gives loss at least $m^3/6$, strictly more when any positive opposite contact precedes rank $m$. In the latter case the proved event surplus strictly exceeds the missing tail of the original-edge integral. For equality with $m^3/6$, no such earlier contact is possible. Writing $M=B\setminus N_z$, the comparison to the full $B$-neighbor root before rank $m$ gives the lower loss
$$
 \int_0^m y\,|M\setminus\{R\le y\}|\,dy\ \ge\ \int_0^m y(m-y)\,dy=m^3/6.
$$
The event surplus after this interval is nonnegative by the late-branch argument. The integrand difference is $y|\{R\le y\}\setminus M|$. Its vanishing integral forces $M$ to contain each initial rank segment up to $m$ modulo null sets, by a sequence of good $y\uparrow m$. Since $|M|=m$, this is exactly $M=\{R<m\}$. The strict comparison of the two polynomials on either side of $d_0$ selects the alternatives in the table.

One can use a core-rank refinement in the ordered graphon representation without weakening this criterion on the original atomless populations. To see this, couple the decorated and prescribed vertex presentations so the binary neighborhood indicators agree. For each prescribed $B$ vertex let $S$ be the conditional mean of its decorated rank. Whenever a prescribed set of mass $u$ is initial on the decorated space, the conditional mean is strictly below $u$ almost everywhere on that set and strictly above it almost everywhere off the set. This uses the zero rank mass at $u$. At the crossover, for a given prescribed root both its original set and its complement cannot be initial on the same rank space, since two positive initial segments overlap. Thus a successful tie choice descends for almost every root by disintegration. Rank $S$ in increasing order on the original space, breaking positive-mass ties by any atomless ranking within each level. For each constrained root, its initial set is precisely the sublevel of mass $u$, so ranking preserves it as an initial set of the same mass. All rootwise assertions follow simultaneously up to a $\nu$-null set by Fubini.

## A common optimal core path

Fix a canonical optimal clique-growth path with the prescribed $B$ rank and any uniform rank on $A$. The reference full comparators needed by both branches attain $4B_*$ *on this same path*. The following check avoids choosing limits of different perturbed optimal orders for different types.

Use its deterministic core order with true live indicators, and let $K$ be the indicator of a successful pair of disjoint edges, on four ordered vertex labels. Its integral divided by four equals $B_*$. Reweight the core vertex probability by $1+\epsilon f$ for a bounded centered $f$ and both signs of sufficiently small $\epsilon$. This preserves the relative order, full bipartite prefix and almost-everywhere witness relations, since the new and old measures are equivalent. Thus the normalized score of the same order is the integral of $K\prod_{i=1}^4(1+\epsilon f(x_i))/4$. It is bounded by $B_*$, the maximum over all complete-bipartite splits, and agrees at zero. Differentiating shows that the sum of the four one-coordinate rooted integrals divided by four is constant almost everywhere. Integrating that constant gives $4B_*$. This is precisely the one-root value of a usual clone of a typical core vertex on this path. Sorting the core originals before root originals does not change this coefficient: comparing a root original with a core original in either order credits the earlier at the later event. [Complete-bipartite optimum](../BIPARTITE_OPTIMUM.md) · [Root variation](../asymptotic-rigidity/STRUCTURAL_LEMMAS.md)

Pick a typical $B$ vertex of activation rank $0<r<y_0$, before $A$ grows. Its clone has all $A$ original, contacts the first $r$ of $B$ at $y=r$, and later ranks of $B$ at activation. Advancing those first $r$ contacts to their respective activations earns $ar^2/2$ more on core originals and loses exactly $ar^2/2$ on the root's own originals. Thus the *fast comparator* with all $A$ original and every $B$ contact at activation also has value $4B_*$. For the other comparator take any typical clone of a core $A$ vertex of positive activation rank. It has all $B$ original and no $A$ contact until $A$ starts growing, after $B$ passes $k$. Its single-root value is again $4B_*$. Both schedules preserve the same core score.

## Sufficiency

Place all core originals first, then all exceptional originals. Keep all exceptional-to-exceptional pairs until the end. The following schedules depend measurably on the root's degree and its tie choice. At a tie choose the low branch whenever the symmetric difference with $\{R<d_0\}$ has measure zero; this is a measurable test.

* A root with original neighbors on $A$, including the empty root, fills its $A$ holes before core-internal growth, then contacts each $B$ vertex at activation. Its contact-event rewards equal those of the fast comparator. Both roots have zero original-edge rewards at positive core-internal coordinates.
* A low-branch root on $B$ starts with exactly the first $d$ ranks of $B$ original. At $y=d$ it contacts all of $A$, then contacts the later $B$ ranks at their activations. Up to $y=d$ it has no $A$ contact; subsequently all its present $B$ contacts are active. Relative to the fast comparator it gains $ad^2/2$ on the initial $B$ contact events, loses $a^2d$ on $A$ contacts and gains $d^3/6$ on its original edges at core events. Its net loss is $g(d)$.
* A high-branch root on $B$ fills its missing first $m=b-d$ ranks before core-internal growth, then copies the full $B$-neighbor comparator's $A$ contact clocks. Here $m\le k$: $m>k$ gives $g(d)<m^3/6$ by the strict certificate. During $0\le y\le m$ there is no $A$ growth and the missing original neighbors that would still have been alive have mass $m-y$. The loss is exactly $\int_0^m y(m-y)\,dy=m^3/6$. For the full $B$ neighborhood the same schedule has $m=0$.

Superpose these clocks on the fixed core path, breaking ties measurably within each projected-time burst (an extra continuous coordinate suffices). Core events can precede root events at the same projected coordinate. Inactive core cross pairs have no exceptional witness: each root's present inactive contacts lie on at most one side throughout, including after its bursts. A root original acquires no witness through another root since all exceptional-to-exceptional pairs are withheld. Consequently the stated one-root credits hold simultaneously, and contacts of different exceptional roots contribute no further terms to $J$. For formal sampling one can use the resulting ranked decorated order; at a vertex's activation coordinate the clique and root star events may tie before ranking. Disjoint core events have atomless core coordinate, activation ranks have no vertex atoms, and the live core mass $L$ is continuous through each burst. Thus the prescribed endpoint convention gives the same integrals; equivalently refine a finite grid with cut events ordered first and let its mesh tend to zero. This constructs an admissible law on the maximizing face, proving the reverse implication.

## An explicit failure of first-order additivity

Give two equally weighted exceptional classes disjoint $B$ neighborhoods of mass $d=1/20$ each and no other original incidences. The individual upper loss is $g(d)$. In any common $B$ rank, at least one class has essential last original rank at least $2d=1/10$ by the total mass of the two disjoint sets. For every root in that class, its early-branch parameter must satisfy $r\ge 2d$. Its early loss is consequently at least $\min(f_d(2d),g(c))$ by concavity. Its late loss is at least $kc^2/2-c^3/3$ since $m>k$. Using the enclosing interval $a\in[432/1000,433/1000]$ in the displayed polynomials gives the following rational inequalities.
$$
 f_d(2d)\ge\frac{490547}{30000000},\quad
 g(c)\ge\frac{6775379}{300000000},\quad
 kc^2/2-c^3/3=\frac{117077}{6000000},\quad
 g(d)\le\frac{528817}{60000000}.
$$
For the first two use the lower endpoint for $a^2$ and the upper endpoint for subtracted linear terms in $a$; reverse them for the last bound. The other class still loses at least $g(d)$. Averaging yields
$$
 V'(0+)\le 4B_*-g(1/20)-\frac{150759}{40000000}.
$$
All quantities concern the first derivative of the optimized score for the specified fixed prefix law. The loss arises even though the exceptional classes share no original edge.
