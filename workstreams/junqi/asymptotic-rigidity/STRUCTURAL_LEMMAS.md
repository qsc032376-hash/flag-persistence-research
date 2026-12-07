# Necessary conditions on an unrestricted extremizer

## 1. A finite inversion budget, uniform in the coefficient field

For an order of $K_n$ call an insertion free if it creates no triangle and legal otherwise. Let $I$ count pairs consisting of a legal insertion followed later by a free one. Let $I_{\rm cyc}$ count just those for which the free edge's endpoints are connected by preceding free edges. For a designated triangle-free prefix $H$ write $Q_H$ for its score, $P$ for the Betti sum, and $T$ for the sum over all nontriangular edges. Stable sorting free edges to the front gives
$$
 Q_n-Q_H\ge I+(T-Q_H),\qquad M_n(\mathbb F)-P\ge I_{\rm cyc}
 \ge I-(n-1)\binom n2 .                                      \tag{1}
$$
Indeed insert each free edge in original order just after its free predecessors. At a swap with a preceding legal edge $f$, that edge's old witness persists, and the free edge $e$ cannot acquire a witness. The difference of middle live counts is one plus the number of previously live edges killed by $f$. For Betti numbers it is the free cycle increment plus the kernel dimension of the map on $H_1$ on inserting $f$, by injection at a free insertion and surjection at a legal one. Legal insertions never join components, so the free cycle increment is exactly the connectivity indicator in the preceding free graph. At most $n-1$ free edges are component merges. After sorting $T$ counts only original edges in the full free prefix, proving (1). In particular every Betti maximizing order has no legal edge preceding a cycle-creating free edge. Each crossed legal edge must also induce an injection at the comparison stage for equality. At leading order, a deficit $o(n^4)$ allows only $o(n^4)$ inversions, uniformly over fields.

Let $H_f$ be the free graph and $h=|H_f|$. If $m$ legal edges occur in the first $h$ positions, there are also $m$ later free edges. At least $(m-n+1)_+$ of the latter close cycles in the preceding free graph. Therefore
$$
 m(m-n+1)_+\le M_n(\mathbb F)-P,\qquad
 |E(G_h)\mathbin{\triangle}E(H_f)|=2m
 \le 2(n-1)+2\sqrt{M_n(\mathbb F)-P}.
$$
In an exact maximizing order every free edge after the first legal one is a bridge of the **final** free graph: from that first legal insertion onward all free edges merge components, so none can acquire an alternate path via the subsequent forest of merges. Thus every nonbridge free edge occurs before the first legal edge. In particular, if the maximizing free graph is bridgeless, the order actually visits it. For a near-maximizing Betti sequence with $o(n^4)$ deficit the actual stage $G_h$ and the free graph have the same cut limits and differ by $o(n^2)$ edits. This conclusion applies even if the original order starts interleaving the two insertion types early.

If $k$ free insertions lie outside a designated $H$, the entire free-edge block may be designated after sorting. Sorting within the suffix weakly increases $Q_H$ because a free insertion kills no original edges and the two states differ only in the middle. The $k$ extra originals then earn at least $k(k+1)/2$ during their own block. Thus $Q_n-Q_H\ge k(k+1)/2$. This statement allows arbitrary suffixes of $H$.

**Transfer at a specified cut limit.** Let a sequence of normal orders have free prefixes converging in cut distance to $W$. For any choices of fields,
$$
 \limsup P/n^4\le V_W .                                      \tag{2}
$$
Apply the [partition transfer theorem](../TRANSFER.md) with $k=\lceil\sqrt n\rceil$ nearly equal parts, first chosen by a uniformly random vertex permutation, and one independent uniform representative per part. The transfer error $Nn(k+3\lceil n/k\rceil)$ is $o(n^4)$. The expanded representative prefix $J$ converges to $W$ in cut distance in probability. Indeed the representatives are a uniform sample without replacement. For each fixed pattern its induced frequency on the representatives has the correct expectation and variance $O(1/k+1/n)$ by coupling disjoint tuples to independent samples. Expansion into nearly equal parts changes that frequency by $O_m(1/k+k/n)$ for a pattern on $m$ vertices (repeated part and part-weight discrepancies). Pattern convergence implies cut convergence. If $\mathbb E Q^*(J)/n^4$ exceeded $V_W$ by a fixed amount along a subsequence, boundedness and convergence in probability would give deterministic $J$ tending to $W$ and exceeding its upper envelope. This contradicts [Theorem 1](GRAPH_LIMIT_REDUCTION.md). Hence (2). Sorting any near-optimal Betti order preserves its free graph and weakly raises $P$. The unrestricted all-fields transfer and (2) now force every cut limit of its free graphs to attain $C$ and therefore to be indicator-valued. This is an optimizer-level conclusion about free graphs; same-order Betti and lifetime totals can differ by order $n^4$.

## 2. Root and compression tests for deterministic orders

For a saturated deterministic maximizing order from the [order reduction](GRAPH_LIMIT_REDUCTION.md), write $K(x_1,\ldots,x_4)$ for the symmetrization over the four labels of the indicator that edge 12 was original and credited at event 34. Keep the original clock coordinates and tags in this definition; $\int K=4C$. For a bounded mean-zero $g$ change the vertex law by $1+t g$ for either sign of small $t$. The same order is feasible after replacing the birth clock by its quantiles under the new pair law. This law is atomless by absolute continuity. Equivalent vertex measures preserve all a.e. witness inequalities and null witness neighborhoods. In particular the old successful disjoint comparisons retain their relative order. The resulting score is at least $\int K\prod_i(1+tg(x_i))/4$. At a maximum the first derivative vanishes and the second is nonpositive. Testing all bounded centered functions yields
$$
 \int K(x,x_2,x_3,x_4)\,dx_2dx_3dx_4=4C\quad\text{a.e.},\qquad
 \int K g(x_1)g(x_2)\,dx_1\cdots dx_4\le0 .
$$
These continuum tests are consistent with the [finite disjoint-pair variations](../../../phases/persistence_phase87/README.md). Stationarity alone is insufficient to classify a maximum.

Here is a quantitative test that also changes neighborhoods. Pass vertex types through any measurable factor into a standard probability space. Pull back to an atomless representation if necessary. Form the conditional pair-mark laws given the two new types. Keep the old pair marginal, but resample different pairs independently conditional on their new endpoint types. Write $W'$ for the resulting prefix probabilities. Suppose $S'=1_{W'>0}$ is triangle-free. In the new coordinates put $a_{uv}=\mathrm{ess\,inf}(b\mid u,v)$ and $m_{uv}=\mathrm{ess\,inf}_z\max(a_{uz},a_{vz})$. Clip the original death tag to $\min(d,\max(b,m_{uv}))$. By Fubini the clipped tag obeys the triangle inequalities, including every two-suffix witness; prefix membership and the birth marginal are unchanged. The score lost is precisely $E/4$, with $E=\mathbb E[p(d-\max(b,m_{uv}))_+]$. The support theorem then gives a deterministic competitor of score at least
$$
 V-E/4+(\textstyle\int S'-\int W')^2/8.                      \tag{3}
$$
Thus a genuinely improving selective compression is proved whenever the squared new support excess exceeds $2E$. Every maximizing order passes the reverse inequality for every triangle-free-support factor. The feasibility hypothesis and the clipping loss are both essential issues; arbitrary identification of nonadjacent types need not even have triangle-free support.

## 3. A scalar stability criterion with a finite hierarchy

Let $\sigma(W)$ be one sixth of the probability of exactly one original edge on three sampled vertices. If $h=\int W/2$ and $g(x)=\int W(x,y)dy$, triangle-freeness gives
$$
 \sigma=h-\int g^2=h-4h^2-\operatorname{Var}(g).
$$
For instance integrate $W(x,y)(1-W(x,z))(1-W(y,z))$ and multiply by $1/2$. In finite graphs $\Sigma=n|H|-\sum_v d_v^2$ counts one-edge triples. Normalized edit distance $b(H)$ to the nearest biclique (allow an empty side) satisfies
$$
 \Sigma/n^3\le b(H)\le 3\Sigma/n^3 .
$$
Each edit changes at most $n-2$ triples. For the upper bound the cut $N_H(v)$ versus its complement costs exactly the number of one-edge triples through $v$, by considering whether $v$ is their isolated vertex or an endpoint. Average over $v$. [Earlier rooted-cut identities](../../../lean/FlagPersistenceLean-XIV/README-XIV.md)

Define the compact maximum $C(\lambda)=\max(V+\lambda\sigma)$ for $\lambda\ge0$ over all feasible decorations. It exists since the triple prefix pattern has a continuous bounded indicator in the discrete marks. In particular $C(0)=C$. Then
$$
 C'_+(0)=\max_{V=C}\sigma .                                    \tag{4}
$$
Test any maximizer at zero for the lower bound; for the upper bound pass to a convergent subsequence of maximizers at $\lambda\downarrow0$. Boundedness of $\sigma$ makes the limit attain $C$, and the corresponding difference quotients are at most the respective $\sigma$.

The condition **$C'_+(0)=0$** is equivalent to the benchmark upper bound together with qualitative edit stability in Task A. If the slope vanishes take an extremizing sequence and a convergent decoration subsequence. Its limiting defect is zero, hence the finite rooted-cut bound puts that sequence within vanishing edit distance of bicliques. The near-biclique comparison forces $C\le B_*$, and the restricted construction gives equality. Now the same argument applies to every sequence reaching the benchmark. Conversely, sampling each maximizing decoration gives finite approximations attaining $C\ge B_*$ with one-edge density tending to its $\sigma$. Task A forces that density to vanish. By (4) the slope vanishes. This criterion does not require knowing $C$ in advance. A stronger sufficient condition $C(\lambda)\le C+K\lambda^\gamma$ for all small positive $\lambda$, $\gamma>1$, implies a signed stability power $r=\gamma/(\gamma-1)$: take $\lambda=(\sigma/(\gamma K))^{1/(\gamma-1)}$ for small $\sigma$ and use $V+\lambda\sigma\le C(\lambda)$. For larger $\sigma$ compactness gives a positive gap. The finite asymptotic version follows by subsequences and the rooted-cut bounds.

There are explicit finite approximations. For a $k$-vertex order and designated prefix let $D$ count successful ordered disjoint undirected edge pairs. Set
$$
 U_k(\lambda)=\max\{D/(k)_4+\lambda\Sigma/(k)_3\},\qquad
 L_k(\lambda)=\max\{D/k^4+\lambda\Sigma/k^3\}.
$$
For $k\ge4$, $L_k\le C(\lambda)\le U_k$ and $U_k-L_k\le(3/4+\lambda/2)/k$. The upper inequality samples $k$ vertices from an attaining decoration: each credited disjoint pair still succeeds and the triple indicator is exact. For the lower inequality blow up every vertex into equal independent classes and expand each pair into its full block in order before appending within-class edges. All successful disjoint pairs lift and every triple from three distinct classes has its original pattern. The error uses $D/(k)_4\le1/8$, $\Sigma/(k)_3\le1/6$ and $1-(k)_j/k^j\le\binom j2/k$. This is a convergent hierarchy of finite optimizations. It supplies no uniform derivative bound at zero without an additional inequality.

## 4. Closure prices after filling the support

The exact support formula permits the closure dual on a **binary support with nonuniform original-edge weights**. In the notation of that theorem, at complement mass $j$ let $x$ indicate the inserted pairs outside $S$, and $y$ the pairs in $S$ with positive current codegree. Write $q_W=\int_S Wy$. For an original-support pair $uv$ having tag $y_{uv}=0$, almost every third vertex fails to witness a completed triangle. This statement holds simultaneously almost everywhere on triples, by integrating the nonnegative witness indicator over such pairs. It gives the next constraints, with all pair and triple integrals in the ordered convention.

Let $K$ consist of measurable symmetric box variables $x$ on $S^c$ and $y$ on $S$, satisfying $x_{uv}\le y_{uz},y_{vz}$ a.e. when $uv\notin S$ and $uz,vz\in S$. For $\lambda>0$ and any nonnegative integrable $\mu(u,v,z)$ supported on $uv\in S$, $uz,vz\notin S$, set
$$
 U(\lambda,\mu)=\sup_K\left\{\int_{S^c}x-\lambda\int_S Wy+
   \int\mu(u,v,z)(1-x_{uz}-x_{vz}+y_{uv})\right\}.
$$
The one-suffix inequalities put the actual state in $K$; its two-suffix triangles give $x_{uz}+x_{vz}\le1+y_{uv}$. Consequently $j-\lambda q_W\le U(\lambda,\mu)$. For fixed data the supremum is unchanged by restricting $K$ to indicators: common uniform thresholding preserves all implications and recovers the objective in expectation. For $\mu=0$ this gives the weighted witness-closure price. Indeed for a dead set $D\subset S$ the best inserted set consists of every complement pair $uv$ satisfying
$$
 \int S(u,z)S(v,z)\big(2-1_D(u,z)-1_D(v,z)\big)\,dz=0 .
$$
Thus the price is the supremum of this eligible mass less $\lambda\int_D W$. Nonzero multipliers impose an additional charge for triangles using just one support edge. These are continuum counterparts of [XLIII](../../../lean/FlagPersistenceLean-XLIII/README-XLIII.md) and [XLIV](../../../lean/FlagPersistenceLean-XLIV/README-XLIV.md). For step data and step multipliers, averaging the box variables on pair cells preserves all linear inequalities and the objective, giving a finite LP; thresholding the averaged solution also supplies whole-cell indicators for the remaining closure problem.

For any set of chosen prices and multipliers, integrating the live mass in the support theorem gives
$$
 4 V_W\le \tau^2/2+\tau(s-\tau)+
 \int_0^{1-s}\!\left[\tau-\max\!\left(0,\sup_{\lambda,\mu}
                \frac{j-U(\lambda,\mu)}{\lambda}\right)\right]_+dj .
$$
In particular the relevant codegrees and the set of two-suffix constraints are those of the support; the loss charged to a covered pair is its original prefix weight. In the indicator case the measure of oriented triples eligible for $\mu$ is $2\sigma$, tying this dual to the variance and edit identities above. The integral relaxes compatibility of optimal dead sets at successive times. No uniform strict bound from the prices for all deterministic supports has been established.

## 5. A biclique continuation deficit

For a specified interleaving at a complete prefix, write $a,b$ for current numbers of nonisolated vertices in the parts of sizes $P,Q$, and $r_i,r_j$ for the minimum feasible numbers at these internal edge counts. The gap between the actual live count and the maximal count for this interleaving, in the direction of loss, is exactly
$$
 (a-r_i)(Q-b)+(b-r_j)(P-r_i).
$$
This follows by subtracting $(P-a)(Q-b)$ from $(P-r_i)(Q-r_j)$. Sum over slots and add the nonnegative gap between the optimized interleaving and the clique reward for the specified interleaving. This decomposes the entire finite suffix deficit. In particular if the normalized loss tends to zero, for every fixed $\epsilon>0$ the number of slots with $a-r_i\ge\epsilon n$ and $Q-b\ge\epsilon n$ is $o(n^2)$, and likewise with the parts exchanged. This gives a near-equality statement on the actual internal degrees of activation even without uniqueness of the optimal interleaving.
