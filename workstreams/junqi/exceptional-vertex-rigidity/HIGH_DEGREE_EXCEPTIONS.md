# Exceptional vertices over an incomplete core

**PROVED — ANALYTICAL.** The relative gain from adding $k=o(m)$ exceptional vertices to a nearly complete, nearly optimally proportioned bipartite core of order $m$ obeys the same upper tangent as for an exactly complete core. This includes $k=1$. For absolute scores there is an additional contribution from the core itself. We give a signed bound for this contribution for nonuniformly distributed holes subject to a maximum missing-degree condition. All scores here are designated-original lifetimes with arbitrary suffixes.

## 1. Finite chronological comparisons

Write $A,B$ for the independent core classes, $C=H[A\cup B]$, $m=|A|+|B|$, $k=|E|$, $a=|A|/m\le b=|B|/m$, $t=k/m$. All degrees and missing areas below use **core units**. Set $D=|K_{A,B}\setminus C|/m^2$. For $z\in E$ set $u_z=|N_H(z)\cap A|/m$, $v_z=|N_H(z)\cap B|/m$. A credit consists of an original and an insertion after which it is present and triangle-free. Write $Q^*(J)$ for the maximum over the prefix order and suffix, and $N=\binom{m+k}2$.

1. **Remove originals.** For $L\subset E(H)$, $Q^*(H)\le Q^*(H-L)+N|L|$. On $H-L$ play the old suffix, appending $L$ last. Every surviving retained original at a retained suffix slot is still present and triangle-free. With $h=|H|$, the prefix difference is at most $h|L|$, and the removed originals could have earned at most $(N-h)|L|$ later credits.
2. **Project to the core.** The number $P_0$ of actual credits with both edges entirely in the core is at most $Q^*(C)$. Project the filtration to these vertices, dropping external witnesses. Conversely $Q^*(H)\ge Q^*(C)$. Play the core originals, then the remaining originals, then an optimal core suffix, delaying the other suffix events until the end. A triangle on a **core original** through an exceptional vertex would require both of its incident pairs to be original in this schedule, contradicting triangle-freeness of $H$. All the core's credits are therefore realized.
3. **Remove minority contacts.** Triangle-freeness forces the rectangle $N_A(z)\times N_B(z)$ missing, hence $u_zv_z\le D$. With $s=u_z+v_z>2\sqrt D$, the smaller contact mass is at most $(s-\sqrt{s^2-4D})/2\le 2D/s$. In every case it is at most $\sqrt D$. Assign each exception opposite its larger neighborhood, breaking ties arbitrarily. Delete its minority originals and all exceptional originals internal to this extended cut. This yields a bipartite subprefix $H'$ satisfying
   $$
   Q^*(H)\le Q^*(H')+N\left(m\sum_z\min(u_z,v_z)+I_E\right),                  \tag{1}
   $$
   where $I_E\le\binom k2$ counts the deleted exceptional–exceptional pairs. If a group of $k_S$ vertices is assigned opposite a core side $S$ of mass $s_S$, and $d_z$ is its core degree into $S$, then its internal exceptional edge count is at most $(k_S-1)\sum_z(s_S-d_z)/s_S$ for $k_S\ge1$. Indeed adjacent exceptions have disjoint original neighborhoods on $S$, so their missing masses sum to at least $s_S$. In particular there is no such edge between two roots each seeing more than half of $S$.

The deleted-original bound is directional. An edge inside $E$ can witness triangles on many other originals. Even when the direct four-endpoint credits involving two exceptional positions are of order $t^2$, arbitrary original edges inside $E$ cannot be freely inserted in a schedule attaining a one-root lower bound.

## 2. A uniform relative tangent, including bounded exception counts

Put $a_*=\alpha_*, b_*=1-a_*$ and
$$
 L(v)=\min\{a_*^2w-a_*w^2/2-w^3/6,\ (b_*-w)^3/6\},
 \qquad w=\min(v,b_*).
$$
For $m\to\infty, a\to a_*, D\to0, 1\le k=o(m)$, one has
$$
 Q^*(H)\le Q^*(C)+k m^3\left(4B_*-\frac1k\sum_{z\in E} L(v_z)+o(1)\right).
                                                                    \tag{2}
$$
No bound on the ratio $D/t$ is required. The remainder tends to zero along **every** family with these limits. In particular it remains valid for a single exceptional vertex while a growing number of core pairs are missing.

**Proof.** Sort all core originals before all exceptional originals, keeping each group's order. The triangular prefix area depends only on its size, and all suffix states are unchanged. For the resulting maximizing order decompose its actual credit count into $P_0+m^3\sum_z J_z+R$, where $J_z$ counts, divided by $m^3$, pairs having exactly one exceptional endpoint position, occupied by $z$. Repeated core endpoints in $J_z$ have absolute mass $O(1/m)$. Counting ordered quadruples with at least two exceptional positions and dividing by four (the two orientations of each edge) gives
$$
 0\le R/m^4\le (6t^2+4t^3+t^4)/4.
$$
This also bounds credits that use the same exceptional vertex twice. Keep $P_0\le Q^*(C)$ **exactly** throughout the finite comparison.

If (2) fails by a fixed positive amount in the parentheses, then $P_0/m^4\to B_*$. Indeed each $J_z$ is bounded by one, $t\to0$, and $Q^*(C)/m^4\to B_*$ by the two-sided continuity comparison for a nearly complete bipartite core. Choose $z$ maximizing $J_z+L(v_z)$; along a violating subsequence this sum exceeds $4B_*$ by a fixed amount. Pass to convergent subsequences of $u_z,v_z$. Their product tends to zero.

We detail the rooted compactness step because an absolute $O(1/m)$ discretization error on $P_0/m^4$ would prevent division by $t$ when $k=1$. Keep all marks on pairs of core vertices and on contacts with the selected root, retaining their actual death times in the full order. Rank the original clock by the mixture giving weight $1/2$ to a uniform core pair and $1/2$ to a uniform root contact. For every retained birth time this distribution has jump at most $1/m$ for large $m$. Apply the same cumulative distribution to death times, the original-prefix thresholds and all births. Inserting a retained event between birth and death is unchanged away from endpoint ties. For two disjoint sampled edges with at most one root these ties have probability $O(1/m)$. With replacement the birth sample is independent of marks on the other core vertices and its conditional edge-type clock is dominated by twice the mixture, allowing for the jump at a clipped endpoint. Repeated core vertices have probability $O(1/m)$ as well. Equivalently a death among removed events falls in a single gap and can tie only its immediately preceding retained birth.

Sample core vertices independently with replacement, retaining their sides and their root-contact marks as unary labels. Give pairs from repeated samples of the same old vertex arbitrary marks, since a fixed sample contains such a collision with probability $O(1/m)$. Take a diagonal weak limit of all finite-dimensional joint distributions of these labels, pair marks and thresholds on compact cubes. Restrictions are consistent. Independence for disjoint sets of sampled core vertices passes to the limit. The mixture birth marginal is uniform, so the strict birth/death comparisons in credit counts have null boundaries for disjoint endpoint sets. The triangle inequalities on death tags are closed and pass to the limit for both ordinary triples and triples including the fixed root. The prefix separation inequalities also pass, and their threshold boundaries have null birth measure. Thus the limiting array has a complete bipartite core at aspect $a_*$, a single rooted contact process, and core score exactly $B_*$. Completeness follows directly from $D\to0$. Triangles through the root still constrain core deaths. The root has one-sided original neighbors by $u_zv_z\to0$. This rooted array is within the one-root comparison theorem. Replicate the distinguished root as a type, with identical contact labels at each sampled core vertex, and give pairs within that type late birth times beyond the retained clock. The new triangles involving two root copies satisfy the old death inequalities. The copying only establishes admissibility for an **upper** comparison.

The limiting one-root contribution is the limit of $J_z$. On the maximizing core face this is at most $4B_*-L(\lim v_z)$, including when both degrees tend to zero. This contradicts the violation by continuity of $L$ and proves (2). The argument never divides a core-only finite-sampling error by $t$. [One-root chronological upper bound](EXCEPTIONAL_PROFILE_OPTIMIZATION.md) · [Two-sided core continuity](../asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md)

For a concrete exclusion, suppose a fraction at least $\rho>0$ of the roots has $v_z\in[\delta,b_*-\delta]$ for fixed $\delta>0$. Then the average loss in (2) is at least
$$
 \rho\min(\delta/100,\delta^3/6).
$$
Indeed $a_*^2-a_*w/2-w^2/6\ge a_*^2-a_*b_*/2-b_*^2/6>1/100$ by the certified enclosure. Thus half this displayed constant is a valid explicit strict gap in the relative gain for all sufficiently large members of any such family. Roots mostly attached to the smaller core class and roots with degree tending to zero can have zero first-order loss, even when they differ from both full clone profiles. At the other extreme $L(b_*-s)=s^3/6$ for all sufficiently small fixed $s>0$. The little-oh in (2) gives no cubic relative estimate when $s$ itself tends to zero.

In whole-graph units, $e=k/(m+k)$. Multiplying (2) by $(m/(m+k))^4$ gives
$$
 \frac{Q^*(H)}{(m+k)^4}
 \le B_*+(1-e)^4\left(\frac{Q^*(C)}{m^4}-B_*\right)
       -e(1-e)^3\overline L+o(e),                                 \tag{3}
$$
since the corresponding mass expansion has error $O(e^2)$. For arbitrary core holes we can upper bound the centered core term using $Q^*(C)/m^4\le F(a)+10D^{4/5}+O(1/m)$. Thus an absolute strict deficit follows, for instance, if $\overline L$ stays positive and $D^{4/5}+1/m=o(e)$. For $k=1$ the sharper statement is the finite relative estimate (2). [Uniform arbitrary-hole comparison](../asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md)

## 3. A signed bound for nonuniform core holes

Let $h=ab,\ \theta=D/h$. Let $\kappa$ be the largest original missing-degree fraction of the opposite class over all core vertices, so $0\le\theta\le\kappa$. Suppose the smaller aspect is bounded below and $0<\kappa\le1/64$. Put
$$
 \mu=\frac{a^2b^2}{a^2+b^2},\qquad c=1-6\kappa,\qquad
 r=\min(c,\theta/\kappa),\qquad q=\sqrt{2\kappa}.
$$
Then
$$
 \frac{Q^*(C)}{m^4}\le F(a)+h\left[
   (a^2+b^2)\kappa^2\big(8+\log(1/(2\kappa))+6q\big)
   -\frac{\mu\kappa r^3}{6}\right]+O(1/m).                        \tag{4}
$$
The comparison applies to every arrangement of the holes with the stated parameters. In particular no minimum missing degree, quasirandomness, or regularity on either side is needed. The proof retains the inactive-rectangle loss in terms of the actual *mean* hole fraction and uses the maximum only for its boundary.

**Proof.** In each side $i=A,B$, with $m_i$ vertices and $I_i$ current internal edges, let $x_i=\sqrt{2I_i}/m_i$. Write $u_i,v_i,w_i$ for the fractions with zero internal degree, with degree in $(0,\kappa m_i]$, and with larger degree, respectively. An original cross edge touching a vertex counted by $w_i$ is dead, since that edge's opposite endpoint misses at most $\kappa m_i$ vertices on side $i$. A vertex counted by $v_i$ has live degree fraction at most $\kappa$, since all its live neighbors must be original omissions at any one of its internal neighbors. Define
$$
 T_i=1-u_i-x_i\ge0,\qquad R_i=(x_i-w_i)_+ .
$$
Capacity of the active set gives $T_i\ge0$. Counting all strong–strong edges, then incidences at weak vertices, gives $x_i^2\le w_i^2+2\kappa v_i$. It follows that $R_i\le\min(\sqrt{2\kappa v_i},2\kappa/x_i)$ when $x_i>0$, and $v_i\le T_i+R_i\le 2T_i+2\kappa$. The last inequality uses $\sqrt{2\kappa v_i}\le v_i/2+\kappa$.

Write $x=x_A,y=x_B$, $P=(1-x)(1-y)$ and let $\ell$ be the live fraction of the full cross rectangle. For all $x,y$,
$$
 \ell-P\le 8\kappa^2+\kappa(R_A+R_B).
$$
Indeed the weak–inactive classes contribute at most $v_i\min(\kappa,u_j)\le T_i u_j+\kappa R_i$. The weak–weak class contributes at most $\kappa\min(v_A,v_B)\le T_A T_B+8\kappa^2$. For this last bound, when both $v_i>8\kappa$, one has $T_i\ge v_i/2$ by the capacity bound. Otherwise $8\kappa^2$ suffices. Add the inactive–inactive capacity $u_Au_B$ and use $P=(u_A+T_A)(u_B+T_B)$.

The number of original omissions in the inactive–inactive rectangle as a fraction of all cross pairs is at least $\theta-\kappa(x+y+T_A+T_B)$, because every omission outside it touches an active vertex. Using $\kappa(v_A+v_B)$ for all live edges touching any weak vertex, and writing $T=T_A+T_B$, gives
$$
 \ell-P\le -\theta+\kappa(x+y)+4\kappa^2+
                 [3\kappa-(1-x-y)/2]T.
$$
Here $P-u_Au_B\ge[T_A(1-y)+T_B(1-x)]/2$. For $x+y\le c$ the coefficient of $T$ is nonpositive. In the same range one can drop the hole penalty altogether and obtain $\ell-P\le4\kappa^2$, by the identical argument using zero as the lower bound on inactive holes. Combined these inequalities give the uniform state estimate
$$
 \ell-P\le 8\kappa^2-\kappa(r-x-y)_+
       +\kappa(R_A+R_B)\mathbf1_{x+y>c}.                          \tag{5}
$$

Compare with a complete core that replays the sequence of internal side labels using nested clique growth in each part. Its normalized live fraction is at least $P-O(1/m)$ at the corresponding slot because $j$ edges can be supported on at most $\sqrt{2j}+2$ vertices. At the missing-cross slots of the old order there are at most $|E(C)|$ original credits per insertion. All these credits and the old prefix area are covered within the full biclique's prefix area.

Integrate (5) over internal insertion steps of mass $1/m^2$, at their post-insertion radii. The total clock is at most $(a^2+b^2)/2$. For $s\le r$, before the first step crossing $x+y\ge s$, the clock has mass at least $\mu s^2/2-1/m^2$, by Cauchy–Schwarz at that step. The end radii sum to more than one for sufficiently large $m$. Integrating this estimate for $0<s<r$ gives a total reward reduction at least $\kappa\mu r^3/6-O(1/m^2)$.

For the last positive term of (5), the $A$-step clock in the coordinate $x$ is the right-endpoint sum for $a^2 x\,dx$. Its own-radius contribution from $R_A$ divided by $a^2$ is bounded above by $\int_0^1 x(2\kappa/x)\,dx=2\kappa$, since $1/x$ decreases. The opposite contribution in the late region is at most $2\kappa/(c-x)$ if $x<c-q$, and at most $q$ afterwards. This bounded nondecreasing majorant has total variation at most $q$, so its right-sum discretization error in the original clock is at most $q/m^2$. Its integral against $x\,dx$ is at most
$$
 2\kappa\log(c/q)+q(1-c+q)
 \le \kappa\log(1/(2\kappa))+6\kappa q+2\kappa,
$$
using $x\le1$ and $c>q$. The $B$-step bounds interchange $a,b$. The two error terms and the integral of $8\kappa^2$ now give (4) after multiplication by $h$, since each live fraction is measured in units of the full cross rectangle and the normalized complete-core optimum is $F(a)+O(1/m)$. The discretization estimates are uniform as $\kappa\downarrow0$ for side masses bounded below. [Biregular predecessor and activity estimates](../global-structural-theory/QUALITATIVE_RIGIDITY.md) · [Finite restricted comparison](../BIPARTITE_OPTIMUM.md)

For example if $\kappa\le R\theta$ at fixed $R\ge1$, then $r\ge c\theta/\kappa$ and $\kappa r^3\ge c^3\theta/R^2$. For sufficiently small $\kappa$, uniformly for aspects in a compact subinterval of $(0,1/2]$, (4) gives
$$
 Q^*(C)/m^4\le F(a)-h\mu\theta/(24R^2)+O(1/m).
$$
More generally the negative term dominates the positive terms if $\theta^3/[\kappa^4(1+\log(1/\kappa))]\to\infty$. Combining (3) with this signed estimate gives a loss from core holes and a separate loss $e(1-e)^3\overline L$ from incomplete larger-side neighborhoods. For fixed $R$ and $\overline L$ bounded away from zero, the absolute deficit is strictly positive for all sufficiently large members whenever $1/m=o(\theta+e)$. The finite $O(1/m)$ and tangent $o(e)$ errors remain part of this assertion.

## 4. What absorption proves

After assigning each exception opposite its majority neighborhood, define its majority-side missing mass $s_z-d_z$, with $s_z=a$ or $b$. The whole-graph missing-cross density on this cut is at most
$$
 D'=(1+t)^{-2}\left[D+\frac1m\sum_z(s_z-d_z)+t^2/2\right].
$$
The two-sided continuity theorem gives an actual order scoring at least $F(a')-(4/\eta+1)D'-O(1/(m+k))$ in whole-graph units whenever the new smaller-side mass $a'\ge\eta>0$. It deletes high-omission vertices from the **comparison schedule**, plays the retained core events and postpones peripheral suffixes, so this lower comparison allows original edges inside $E$. Thus near-complete clones can be absorbed with an explicit chronological lower loss bound. For instance, if $D=o(e)$, the mean majority deficiency is $o(1)$, $1/m=o(e)$, and $(a'-a_*)^2=o(e)$, the resulting score is at least $B_*-o(e)$, using bounded curvature near $a_*$. Conversely moving or cloning a partial vertex need not strictly improve the leading first variation. Every fixed degree into $A$, including zero, admits a one-type construction attaining the full tangent. Formula (2) isolates the directions with provably strict linear loss. Neither (1) nor (4) gives a global strict deficit for arbitrary concentrated holes or a second-order upper bound on the flat directions. [Absorption schedule](../asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md) · [Sharp one-type constructions](EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

## 5. An overlap penalty that survives core imperfections

**PROVED — ANALYTICAL.** In (2) one may subtract an additional explicit quantity inside the parentheses. Call a root high if $v_z\ge c_0=47/100$. For two high roots let $S_z,S_w$ be their missing original neighborhoods in $B$, with masses $s_z,s_w$ in core units. Let $i_{zw}=|S_z\cap S_w|/m$ and set
$$
 C_{zw}=(s_z+s_w)(s_z-i_{zw})(s_w-i_{zw}).
$$
Set $C_{zw}=0$ if either root is outside this high class, including cases of partial orientation elsewhere. The additional penalty is
$$
            \frac1{4k}\max_{\pi}\sum_{z\in E} C_{z,\pi(z)},        \tag{6}
$$
where the maximum is over permutations of the $k$ exceptions. This refinement permits arbitrary original adjacencies inside $E$ and unrestricted degrees on the other exceptions. In particular it controls configurations with a positive frequency of two nonnested missing neighborhoods.

To prove this, retain two chosen roots in the finite limiting argument of §2, sampling their two contact labels jointly on each sampled core vertex. Rank the clock by a mixture with positive weights on core pairs and the two root-contact distributions. Endpoint ties are again $O(1/m)$. The two labels on the **same** sampled core vertex preserve the intersection mass. At a maximizing core face the per-root upper for each high root includes the loss integral over its missing set of $\min(\rho,c_0)^2/2$, where $\rho$ is the *same* activation rank on $B$. This follows directly from the upper bound preceding (J), since its cutoff $y_0$ is larger than $c_0$. The comparison is per root and hence still applies in the presence of other low or mixed roots. If selected roots coincide, use the single-root comparison and $C_{zz}=0$. [Shared-rank comparison (J)](JOINT_PROFILES.md)

For two distinct high roots, add the integrals on the union and on the intersection of their missing sets. Each set of mass $d\le c_0$ costs at least $\int_0^d y^2\,dy/2=d^3/6$. Both sets meet this size condition since $2(b_*-c_0)<c_0$. The separate one-root losses of the two high roots equal $s_z^3/6,s_w^3/6$ in the limit. The extra loss in their **sum** is therefore at least
$$
 \frac{(s_z+s_w-i_{zw})^3+i_{zw}^3-s_z^3-s_w^3}{6}
      =\frac{C_{zw}}2 .
$$
On other pairs sum the two single-root bounds. In the finite contradiction argument choose a maximizing permutation and an ordered pair $(z,\pi(z))$ maximizing $J_z+L(v_z)+J_{\pi(z)}+L(v_{\pi(z)})+C_{z,\pi(z)}/2$. Its value is at least twice the left-side average including (6). Pass to a subsequence of its finite high/low labels and the three masses. Limits of the finite high class satisfy $v\ge c_0$. If the proposed strengthening failed, the resulting pair would violate the sum bound just proved. For two equally weighted binary high types on a complete core, pairing the two types gives equality in this overlap correction. Ranking the intersection first and the remainder of the union next minimizes both integrals, and (J) supplies the attaining chronological construction.
