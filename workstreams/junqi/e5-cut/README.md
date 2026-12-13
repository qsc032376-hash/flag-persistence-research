# Maximum cuts in two moment ranges

Let $H$ be a simple triangle-free original graph, with vertex masses $1/n$ and unordered edge masses $1/n^2$. Set $h=e(H)/n^2$, $f=\deg_H/n$, $V=\operatorname{Var} f$ and let $\sigma$ be the number of unordered one-edge triples divided by $n^3$. We use the two moment projections from [Joint budgets](../JOINT_BUDGETS.md), releasing the prescribed split, internal cap and all other support and suffix parameters.

For **every maximum cut** write $a\le b=1-a$ for the side masses, $I=I_A+I_B$ for internal originals and $D_0=ab-h+I$ for missing cross pairs. A maximum cut minimizes the number of internal edges. The cut minimizing the sum of internal edges and missing cross pairs may be different.

| Assumptions | Smaller side | Internal originals | Missing cross pairs |
| --- | --- | --- | --- |
| $h\ge .24007$, $\sigma\ge .007576368$ | $a>.454100787$ | $I<.000967824$ | $D_0<.010897824$ |
| $.19707\le h\le .19713$, $V\ge .04167636$ | $.26993<a<.27046$ | $I<.00000069$ | $D_0<.000178$ |

The first row includes the entire focused rectangle of **actual** $h,\sigma$ from §4 of Joint budgets. In that rectangle the supremum of $I$ is between $.000967823$ and $.000967824$. For the first row we also prove the joint constraint
$$
 V\ \ge\ h^2(b-a)^2/(ab)+.30I.                                          \tag{1}
$$
These conclusions concern the original graph, independently of every suffix choice. They give the same upper on current cross omissions for the **same fixed cut** throughout an order. Other geometric or chronological conditions still require proof. No persistence gap is inferred.

## 1. Choosing the cut and finding a bipartite core

One-edge triples counted by their unique edge give $V+\sigma=h-4h^2$. For a vertex $w$, $N(w)$ is independent, so the cut around $N(w)$ has crossing mass $\int_{N(w)}f$. Averaging gives $h-\sigma$, whence $I\le\sigma$. Also, by the variance of the two side means,
$$
 V\ge \frac{[h(b-a)+I_A-I_B]^2}{ab}.                                 \tag{2}
$$
Write $c=h-I$. For use below we recall $cD_0\le b(\sigma+bI)$ from [Joint budgets, §1](../JOINT_BUDGETS.md). Indeed, in the crossing graph alone, choose a present pair $uv$ and an absent pair $u'v'$, with $u,u'\in A$. If $uv'$ is absent, $u,v,v'$ induce one edge. Otherwise $u,u',v'$ induce one edge. In each case the triple determines three roles and the remaining vertex has mass at most $b$. The two triple types are disjoint. Each restored internal original destroys at most $b$ triple mass per unit edge mass, giving the claim.

In the chosen maximum cut each internal degree is at most the cross degree, by a single flip. Let $E$ consist of vertices whose cross degree is **at most half** the opposite side mass. The retained sets $X=A\setminus E$ and $Y=B\setminus E$ are independent, since any two retained vertices on a side share an opposite neighbor. This selection uses the [two-sided repair](../../../lean/FlagPersistenceLean-XLVI/README-XLVI.md). Set
$$
 e=|E|/n,\quad x=|X|/n,\quad y=|Y|/n,\quad
 r=e(H[E])/n^2,\quad eg=\int_E f,\quad
 D=xy-h+eg-r.
$$
Thus $D$ counts missing pairs in $X\times Y$, $0\le D\le D_0$ and $r\le e^2/4$ by Mantel. If $e=0$ then $I=0$ and estimates requiring $g$ may be skipped. Counting missing incidences separately in $A,B$ gives $e\le 2D_0/(ab)$. Write $a=1/2-s$ and the two exceptional masses as $e/2+z,e/2-z$. Their missing incidences double-count at most $e^2/4-z^2$ pairs. Consequently
$$
 D\le D_0-e/4-sz+e^2/4-z^2
 \le 1/4-h+I-e(1-e)/4.
$$
Here $s^2+sz+z^2\ge0$ was dropped.

For $v\in E$ let $p_v\le q_v$ be the two sorted original degrees into $X,Y$. Both are at most $b/2$. Put $U=\int_E p_v$ and $t=\max_E p_v$. Placing each exception on its less connected side costs at most $U+r$ internal edge mass. By optimality,
$$
 I\le U+r\le\min(et+e^2/4,eg/2),\qquad \int_E(p_v+q_v)=eg-2r.          \tag{3}
$$
The rectangle between the retained neighborhoods of each $v$ is missing. Hence $p_v q_v\le D$ and $t^2\le D$. If $vv'$ is an edge in $E$, both pairs of neighborhoods are disjoint, so $p_vq_v+p_{v'}q_{v'}\le D$. Summing the deficits $D-p_vq_v$ at the two ends over these edges, using internal degree in $E$ at most $e$, gives
$$
                       \int_E p_vq_v\le (e-r/e)D.                     \tag{4}
$$
This charges the exceptional internal edges to the same missing area used for reassignment.

## 2. Focused projection and the closed cover

Here $\delta=.00993$ bounds $1/4-h$, $\mu=.48014$ bounds $2h$ below and $v_0=.0019592124$ bounds $V$ above. The moment identity gives $I\le\sigma<.00954$. Equation (2) excludes $a\le .43$, and $D_0<.0195$. Thus $e<1/2$ from the incidence bound, and $e(1-e)\le4(\delta+I)$ gives $e<.09$. Take $M=.285$, so $p_v,q_v\le M$. We have $t<.14$ and $p_v+q_v\le M+D/M$ by expanding $(M-p_v)(M-q_v)\ge0$. In particular $g\le M+D/M+e/2<.43$.

To test $I\ge J=.000967824$, put
$$
 d=\delta-e/2+e^2/4+eg.
$$
As $xy\le(1-e)^2/4$, we have $D+r\le d$. Equation (3), the bound $r\ge J-et$ and the preceding degree sum imply
$$
 2J\le eg,\qquad J\le et+e^2/4,\qquad
 t^2+(J-et)_+\le d,\qquad M(g-M-e/2)\le d.                           \tag{5}
$$
Integrate $(M-q_v)(t-p_v)\ge0$ and apply (4). This gives
$$
 (M-t)J\le et(M-g)+(M+t)r+(e-r/e)D.
$$
Substituting $D\le d-r$ is valid since $r\le e^2/4$. The right side becomes at most $et(M-g)+ed+(M+t-e-d/e)r+r^2/e$. Maximizing this convex quadratic on $[0,e^2/4]$ yields
$$
 (M-t)J\le et(M-g)+ed+\frac e4[e(M+t-3e/4)-d]_+.                     \tag{6}
$$

There is a further cost in **within-core variance**. Choose $t$ neighbor mass in each retained side from one exception attaining $t$. Between these sets all pairs are missing. Their union has mass $2t$ and mean total degree at most $(1+e)/2-t$, by independence of each retained side. The core itself has mean $(2h-eg)/(1-e)$. Variance decomposition first between $E$ and the core, then within the core between the selected union and its complement, gives
$$
 v_0\ge \frac{e(\mu-g)^2}{1-e}
 +\frac{2t(1-e)}{1-e-2t}
 \left[\mu+\frac{e(\mu-g)}{1-e}-\frac{1+e}2+t\right]_+^2.             \tag{7}
$$
The replacement $2h\mapsto\mu$ lowers both terms since $g<\mu$. When $t=0$ the second term is zero.

**Exact replay.** The [verifier](verify.py) covers $[0,.09]\times[0,.43]\times[0,.14]$ in $(e,g,t)$ by bisection, starting from the full closed box and retaining shared boundaries. For each interval write $-,+$ for the lower and upper endpoints.

* For (5), substitute the most favorable endpoints and use $d_+=\delta-e_-/2+e_+^2/4+e_+g_+$. A strict contradiction rejects the box.
* In (7), the first term and second prefactor use $e_-,g_+,t_-$. The bracket uses the same endpoints except for the subtracted $e/2$, which uses $e_+/2$ rounded up to a multiple of $10^{-10}$. Each substitution weakens the lower bound.
* In (6), first increase the **single** variable $d$ to $d_+$, valid since the combined slope is at least $3e/4$. Use $t_+$ on the left. On the right use $g_-$ and the upper endpoint of $et$ if $M\ge g_-$, its lower endpoint otherwise. For the remaining terms use $e_+,t_+$ except for the subtracted $3e^2/4$ inside the bracket, where the lower endpoint is used.
* Unrejected boxes are split on the largest width after multiplying the three widths by $10,1,3$, respectively. All endpoints have denominator $10^{10}$. Integer division floors the midpoint on that grid and the verifier fails if the selected axis cannot be subdivided. No inequality is tested by floating point.

The run visited 99,459 boxes at maximum depth 70, with 49,730 rejected leaves and zero unresolved. Of the leaves, 421 and 9,834 failed the two pairs of inequalities in (5), 48 and 12,496 failed the first and full tests of (7), and 26,931 failed (6). Thus $I<J$, and $D_0\le\delta+I<.010897824$.

## 3. The sharp obstruction to imbalance

First (2) gives $a>.452102$. Write $j_u,c_u$ for each internal and crossing degree at this same maximum cut. For every internal edge $uv$ the two missing rectangles between the internal and crossing neighborhoods have disjoint sides by triangle-freeness. Thus
$$
 j_u^2+j_v^2\le j_uc_u+j_vc_v\le D_0,\qquad j_u+j_v<.148.
$$
On a side $Z$ with mass $z$, opposite mass $w$ and degree mean $m_Z$, we have $2m_Z-w\ge 2(h-I)/z-1+z>.420$. The last expression with $h,I$ replaced by $.24007,J$ is decreasing up to $.548$ and exceeds $.420$ there. As $c_u+c_v\le w$, each internal edge contributes $(m_Z-f_u)+(m_Z-f_v)>.272$. Integrating over the internal edges on that side gives
$$
 .272 I_Z\le \int_Z j_u(m_Z-f_u),\qquad \int_Z j_u^2\le .148 I_Z.
$$
Cauchy–Schwarz implies $\int_Z(m_Z-f)^2\ge .495 I_Z$, including $I_Z=0$. Adding the two sides to the between-side variance in (2) yields (1), since $2h(b-a)/(ab)<.195$. In particular,
$$
 a\ge\frac{1-\sqrt{V/(V+4h^2)}}2
 \ge \frac{1-\sqrt{v_0/(v_0+\mu^2)}}2>.454100787 .
$$
The middle numerical bound is sharp in the limit. Choose a smaller mass just above that lower endpoint, set $h=.24007$ and use a bipartite graph regular on each side, with cross density $h/(ab)$. This attains equality in (1) at $I=0$, with $\sigma$ in the focused interval for all sufficiently close aspects. For rational aspect and cross density $p/q$, split each side into $q$ equal classes and use $p$ cyclic shifts of the class indices, with equal integer blow-ups within each side. In particular $a=.454101$ passes the checks.

## 4. Small defect in the variance projection

The identity for $V+\sigma$ gives $I\le\sigma\le s_0=.0000473004$. From $ab\ge h-I$ we get $b<.733$. Now $cD_0\le b(\sigma+bI)$ gives $D_0<.00031$, whence $ab\le h+D_0$ implies $a<.271$. Thus $e<.0033$, $.45<y-x<.47$, and the retained edge mass $c_g=xy-D\ge h-e>.1937$. In particular $p\le\sqrt D<.018$ and $q<.367$ for the sorted retained degrees of each exception.

For one exception write $P,Q$ for the **unsorted** degrees into $X,Y$ and $z=P-Q$. If $z>0$, then $q=P\le .136$. Indeed on the original larger side we have $P\le a/2$, while on the smaller side the single-flip condition gives $P\le Q+e=p+e$. Let $K$ be the mass of unordered core pairs inducing one edge together with this exception. Within the two independent sides, pairs with just one endpoint adjacent to the exception contribute $P(x-P)+Q(y-Q)$. A cross edge also qualifies unless it touches a neighbor of the exception. A neighbor in $X$ has at most $y-Q$ possible core neighbors by triangle-freeness, and a neighbor in $Y$ has at most $x-P$. Thus the mass of qualifying cross edges is at least $c_g-P(y-Q)-Q(x-P)$. Hence
$$
 K\ge c_g+(x-y)z-z^2 .
$$
If $z\le0$ the correction is nonnegative. Otherwise it is at least $-(.47+.136).136$. Thus $K>.111$ in both cases, so $e\le\sigma/.111<.00043$ and $c_g>.1966$.

Let $\sigma_C$ count one-edge triples inside the core, in whole-graph units. For each core hole, summing the two core endpoint degrees counts one-edge triples with this unique missing cross pair. Each retained vertex has core degree at least half its original opposite side mass minus $e$. Every core hole contributes at least $.5-2e$. In the missing rectangle of a fixed exception, area $pq$, the contribution is at least $(1-e)pq-(p+q)D$ by subtracting full missing degrees. The remaining holes add at least $(.5-2e)(D-pq)$. As $p+q<.5-2e$, we obtain
$$
 \sigma_C\ge pq(1-e-p-q)\ge p^2(1-e-2p).
$$
The last inequality uses monotonicity in $q$ through $.367$. The right side increases in $p$ through $.018$, so $p<.007$.

We claim $K\sqrt{\sigma_C}\ge .195p$. If $z\le0$ use $K>.1966$ and $1-e-2p>.985$. For $0<z\le .136$, $q=p+z$, and when $p>0$,
$$
 K^2\sigma_C/p^2\ge (.1966-.606z)^2(1+z/.007)(.985-z)>.195^2.
$$
All factors are positive and the logarithm is concave, so checking the two endpoints suffices. The claim is immediate for $p=0$. Integrating, and counting only disjoint triple types, gives
$$
 .195U\le \sqrt{\sigma_C}(\sigma-\sigma_C)
 \le \frac{2}{3\sqrt3}s_0^{3/2}.
$$
Adding $r\le .00043^2/4$ gives $I<.00000069$. Substitution back into $cD_0\le b(\sigma+bI)$ and $ab=h-I+D_0$ proves the remaining table entries.

## 5. Realizations and scope

For parameters $e,t,x$ put $y=1-e-x$. Take the complete blow-up of a five-cycle with cyclic class masses $(e,t,y-t,x-t,t)$. The internal mass in a maximum cut is the smallest neighboring class product. To see this, the cut reward is affine separately in the split of each class, so some maximum cut leaves each class whole. Every two-coloring misses at least one cycle edge and can miss just a prescribed one. Both examples below have smallest product $et$.

| Projection | $e$ | $t$ | $x$ | $I$ |
| --- | ---: | ---: | ---: | ---: |
| Focus | $.013421174$ | $.0721116577$ | $(1-e)/2$ | $.0009678231054201398$ |
| Variance | $.00016$ | $.00395$ | $.2700599$ | $.000000632$ |

Their exact moments are in the [replay](replay.log). Every rational blow-up is finite after clearing denominators. These examples establish a limitation of graph-only moment restrictions. They supply neither the prescribed LX split nor an order with large persistence.

The arguments apply to finite graphs and pass to limiting moment and cut parameters. For the upper on minimum internal mass, graphon sampling preserves the moments and maximum cut value in the limit. The focus interval contradiction uses closed outer relaxations and strict rejections, and hence excludes a limiting tuple at $I=J$ as well. Alternatively, for an attained graphon maximum cut, the single-flip condition holds almost everywhere by moving arbitrarily small subsets. The same integral arguments use essential suprema and approximate maximizing vertices. For a fractional cross kernel, missing area counts $1-W$, and a pair of positive conditional neighbor sets still forces a zero rectangle by triangle-freeness. The estimates require no particular choice among tied maximum cuts.

Run `python3 -BS verify.py` in this directory with assertions enabled. This is a mathematical argument with exact arithmetic replay. It has no Lean certification.
