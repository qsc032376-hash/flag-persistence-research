# Necessary conditions on an unrestricted extremizer

## 1. A finite inversion budget, uniform in the coefficient field

For an order of $K_n$ call an insertion free if it creates no triangle and legal otherwise. Let $I$ count pairs consisting of a legal insertion followed later by a free one. Let $I_{\rm cyc}$ count just those for which the free edge's endpoints are connected by preceding free edges. For a designated triangle-free prefix $H$ write $Q_H$ for its score, $P$ for the Betti sum, and $T$ for the sum over all nontriangular edges. Stable sorting free edges to the front gives
$$
 Q_n-Q_H\ge I+(T-Q_H),\qquad M_n(\mathbb F)-P\ge I_{\rm cyc}
 \ge I-(n-1)\binom n2 .                                      \tag{1}
$$
Indeed insert each free edge in original order just after its free predecessors. At a swap with a preceding legal edge $f$, that edge's old witness persists, and the free edge $e$ cannot acquire a witness. The difference of middle live counts is one plus the number of previously live edges killed by $f$. For Betti numbers it is the free cycle increment plus the kernel dimension of the map on $H_1$ on inserting $f$, by injection at a free insertion and surjection at a legal one. Legal insertions never join components, so the free cycle increment is exactly the connectivity indicator in the preceding free graph. At most $n-1$ free edges are component merges. After sorting $T$ counts only original edges in the full free prefix, proving (1). In particular every Betti maximizing order places all cycle-creating free edges ahead of every *earlier-in-time candidate inversion* (equivalently no legal edge precedes any such free edge). Each crossed legal edge must also induce an injection at the comparison stage for equality. At leading order, a deficit $o(n^4)$ allows only $o(n^4)$ inversions, uniformly over fields.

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
