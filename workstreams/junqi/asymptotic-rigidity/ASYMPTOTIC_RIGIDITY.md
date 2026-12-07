# Stability near a spanning biclique

Use unordered edge counts divided by $n^2$. Fix a cut with part sizes $pn,qn$, $p+q=1$. Let $K$ be its complete bipartite graph, $i_0 n^2$ the edges of a triangle-free prefix $H$ inside the cut, and $d n^2$ the missing cross edges. The edit distance to this specified biclique is $i_0+d$. Let $F(p)=F(q)$ be the [restricted optimum](../BIPARTITE_OPTIMUM.md). Constants below are universal except where explicitly indexed.

**Theorem 1.** Uniformly over cuts, triangle-free prefixes, and $n\ge3$,
$$
 Q^*(H)/n^4\le F(p)+i_0/2+10d^{4/5}+O(1/n).                  \tag{1}
$$
If $\min(p,q)\ge\eta>0$, there is also a lower bound
$$
 Q^*(H)/n^4\ge F(p)-(4/\eta+1)d-O(1/n).                       \tag{2}
$$
The error in (1) measures continuity at the biclique. Its sign is insufficient to prove that every edit decreases the score.

### The finite upper comparison

Deleting the $I=i_0 n^2$ internal originals costs at most $IN$ in the upper comparison, $N=\binom n2$. Indeed replay the original suffix on the crossing prefix and append the deleted edges last. On retained suffix events the surviving cross originals only increase; each omitted original could have contributed at most $N-h$ suffix events, where $h=|H|$. The prefix sum difference is $hI-I(I-1)/2$. Hence it suffices to treat a bipartite $H$ on the specified cut.

At any time let $u n^2,v n^2$ be the internal insertion counts in the two sides and $x=\sqrt{2u}$, $y=\sqrt{2v}$. Then $x\le p$, $y\le q$. Write $\ell$ for the original live count divided by $n^2$. For $x>0$ assign each first-side vertex of normalized internal degree $g$ the weight $\min(1,2g/x)$. Their sum divided by $n$ is at least $x$. In fact if the mass of weight-one vertices is $k$ and the full weight sum is $m$, counting edges among weight-one vertices and incidences to the rest yields
$$
 u\le k^2/2+(m-k)x/2\le\max(m^2/2,mx/2).
$$
The second inequality is convexity in $k\in[0,m]$. Now if $az$ is live with $a$ on this side, every current internal neighbor of $a$ is an original cross omission at $z$. Summing the weight of $a$ over live pairs and dividing by $n^2$ consequently gives at most $2pd/x$. This uses original omissions even when some have already been filled. Use the same argument on the other side. The factor left after removing endpoint weights is bounded by its sum over the full cross product, since $(1-w_a)(1-w_z)\ge0$. We obtain
$$
 \ell\le(p-x)(q-y)+2pd/x+2qd/y .                              \tag{3}
$$
Either side's estimate can be switched off: replace its activation by zero and omit its error, using zero weights on that side. In particular this covers zero internal counts.

Suppose $d>0$, put $\kappa=d^{4/5}$ and $k=\lceil\kappa n^2\rceil$. In the comparison order on $K$ omit the first $k$ internal insertions of each side (all if fewer); retain all other internal slots with their side labels. In these slots insert the next edge in that side's clique-growth order. Append all unused internal edges at the end. Define $x'=\sqrt{(x^2-2\kappa)_+}$ and $y'$ likewise. At a retained slot the resulting biclique order has live mass at least
$$
 K_\kappa=(p-x')(q-y')\quad\text{minus }4/n.
$$
Indeed the first $j>0$ clique-growth edges activate the least $t$ with $\binom t2\ge j$, which is at most $\sqrt{2j}+2$, and zero edges activate nobody.

Charge a retained first-side slot at $x>0$ its own error $2pd/x$. If $y\le\sqrt{2\kappa}$, switch off the second-side weights and (3) gives $\ell\le K_\kappa+2pd/x$. Otherwise
$$
 K_\kappa-(p-x)(q-y)\ge (p-x)(y-y')\ge(p-x)\kappa/y .
$$
This covers the second-side error whenever $p-x\ge2qd/\kappa$. On the remaining first-side slots the uncovered error is at most $2qd/\sqrt{2\kappa}$. Their number divided by $n^2$ is at most $2pq d/\kappa+1/n^2$: the length of the interval of $u=x^2/2$ with $p-x<t$ is at most $pt$. The own-error sum over all first-side slots divided by $n^2$ is at most $2p^2d$, by the right-endpoint sum for $\int_0^{p^2/2}du/\sqrt{2u}=p$. Interchange the two sides for second-side slots. In particular the two own-error sums total at most $2d$ and the two uncovered sums are at most $4\sqrt2 d^2/\kappa^{3/2}+O(1/n^2)$ since $d/\sqrt\kappa\le1$. This use of the chronology matters: each side pays its own error only once per value of its own insertion count.

The omitted $2k$ internal slots cost at most $2k|H|\le kn^2/2$. The $D=dn^2$ cross fills in the old order cost at most $D|H|$, already covered by the comparison prefix gain $D|H|+D(D+1)/2$. Every appended reward is nonnegative. The discrepancy $4/n$ at retained events costs at most $2/n$ after normalized summation. Since $d^2/\kappa^{3/2}=d^{4/5}$ and $d\le1$, the total upper error is at most $10d^{4/5}+O(1/n)$. For $d=0$ the crossing prefix already equals $K$.

Finally $|Q^*(K)/n^4-F(p)|=O(1/n)$ uniformly. At each pair of internal edge counts clique growth maximizes both live original counts and Betti counts on the two sides: it simultaneously minimizes nonisolated vertices and component merges. On these schedules the isolated count differs from the reduced component count by at most one per side, giving error at most $n$ per suffix step. In the prefix the difference is at most $n$ by the graph cycle-rank formula. Maximizing over interleavings preserves the resulting error bound $nN$, and the finite restricted Betti theorem gives the claimed estimate. Degenerate empty-side cuts have zero crossing score. This finishes (1).

### An order attaining the lower comparison

Call a vertex bad if it misses at least half its opposite side in $H$. There are at most $t=2dn/p+2dn/q\le4dn/\eta$ bad vertices. Every internal original edge has a bad endpoint, since its endpoints' opposite neighborhoods are disjoint. The good core is bipartite. Choose an optimal order of $K$, permuting its prefix freely so retained core originals come first. In $H$ insert all originals with the same relative order on core originals; fill missing core cross edges in reference order, then run the core internal slots in reference order. Delay all other suffix edges to the end. A successful pair in the reference order is preserved if its live edge is a core original and its event is a core edge. During shared core slots the core graph is the reference restriction (with the indicated prefix ordering). A bad vertex cannot witness a triangle on a core original: before the end of these slots its incident edges belong to $H$ and $H$ is triangle-free. At most $(tn+D)N$ pairs are lost on the live-edge side and $tnN$ on the event side. Division by $n^4$ gives (2), including the stated looser constant.

**Corollary 2 (identification of the split).** If $Q^*(H)/n^4\ge B_*-\epsilon$, then for the smaller side $p$ of any comparison cut,
$$
 |p-\alpha_*|\le C_0\sqrt{\epsilon+i_0/2+10d^{4/5}+O(1/n)}.
$$
Indeed $B_*-F(p)\ge c(p-\alpha_*)^2$ on $[0,1/2]$ by strict negative curvature at the unique maximizer and compactness off its neighborhood. In particular *any* sequence within $o(n^2)$ edits of bicliques and reaching the benchmark has limiting smaller-side proportion $\alpha_*$. Conversely such edit closeness at that split suffices for attainment of the benchmark at leading order. The finite result supplies no assumption that a good cut exists.

## Exact scores with diffuse omissions

For $0<\rho\le1$ let $W=\rho S$ where $S$ is the biclique graphon with side masses $p,q$ and $s=2pq$. The exact fixed-limit envelope of normalized scores is
$$
 V_{\rho S}=\rho F(p)+\rho(1-\rho)s^2/8 .                     \tag{4}
$$
The integral $A$ in the [support theorem](GRAPH_LIMIT_REDUCTION.md) is linear in the weight at fixed complement order, and $V_S=F(p)$. For the latter equality a sample with prefix $S$ is literally a complete bipartite graph, so the sampling upper comparison with the finite optimum applies; sequences of optimal finite biclique orders give the reverse inequality. Substitution in the support theorem yields (4). For a nonconstant $W$ with the same full biclique support the upper bound $V_W\le F(p)-(s-\int W)^2/8$ still holds. This includes cut-convergent sequences with a vanishing density of internal originals; sampling proves an envelope and does not require a common finite partition respecting every edge.

For **genuinely bipartite** sequences on this split converging in cut norm to $\rho S$ with parts aligned, (4) is the limit of $Q^*(H_n)/n^4$ for *every* such sequence. For the lower bound fill the holes first, then copy an optimum clique-growth schedule of the full biclique. After filling, live originals are exactly the original edges in the rectangle of the two internally isolated sets. Uniform cut discrepancy is $o(n^2)$, so their count differs from $\rho$ times the corresponding complete count by $o(n^2)$ uniformly at all slots. Prefix and fill give the first two terms of (1) of the support theorem. The upper bound holds by that theorem for all approximating sequences.

**A necessary condition already at $B_*$.** Let a cut limit reaching the benchmark have support $S$ and oriented support excess $\delta=\int(S-W)$. For any cut of $S$ with internal and missing cross masses $i_S,d_S$ (unordered conventions),
$$
 B_*+\delta^2/8\le V_S\le F(p)+i_S/2+10d_S^{4/5}.
$$
For the upper inequality sample an attaining decoration of $S$ together with the cut labels. The sample cuts have the stated masses in probability by the overlap variance bound, so the finite comparison applies. In particular a support close enough to a biclique to have $i_S+d_S=o(1)$ cannot hide a positive limiting diffuse deficit in a sequence reaching $B_*$. Without any cut information, the published XLVI bound gives the unconditional restriction $\delta<5733/50000=0.11466$ on every benchmark-reaching limit. Indeed use $\pi<355/113$ in XLVI and the certified lower endpoint of $B_*$. The lower bound on $B_*+(5733/50000)^2/8$ exceeds this rational upper bound on $C$ by $49730568499/339000000000000000$. This last numerical corollary uses XLVI's published certificates; the support penalty itself is independent of them.
