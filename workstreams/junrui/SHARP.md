# Sharp transfer bounds and field rigidity

**Follow-up.** [Field rigidity through fourteen vertices](FIELD.md) settles the 13-vertex case left open below, proves the exact unrestricted optimum at 13 and extends field independence through 14.

Junrui, Assignment II, based on [PR 11](https://github.com/qsc032376-hash/flag-persistence-research/pull/11). See [the previous note](RESULTS.md) for definitions, normal ordering and the original proofs. All sums count stages after insertion. Write $N=\binom n2$, $T=\binom{N+1}2$ and $D=N+n\binom{n-1}2$.

**Proved here.** Uniformly in the field,
$$
 Q_n-A_n\le M_n(\mathbb F)\le Q_n+
 \frac{\sqrt3}{4}n^{7/2}+O(n^3),\qquad
 A_n=N(n-1)-3(n-1)(n-2)/2.
$$
The lower side is inherited. The upper coefficient falls from about 1.225 to 0.433. A separate all-fields proof through 12 vertices uses the published torsion census. At 13 vertices all torsion stages containing a smaller induced torsion graph are excluded from normal optimizers. The remaining irreducible case is open.

**Proved for the restricted optima.** Their difference is of exact cubic order. A finite split maximizing persistence need not maximize the live-edge objective. **Conditional for unrestricted optima.** If $M_n-B_n=o(n^3)$ then $Q_n-M_n=\Omega(n^3)$. Eventual complete-bipartite optimality would suffice. The unconditional cubic upper bound, its optimal exponent, general field independence and eventual complete-bipartite optimality remain open.

## 1. A conditioned sample bound

Fix $4\le k\le n$. Let $s_1,\ldots,s_k$ be positive integers summing to $n$, as equal as possible. Set
$$
 \rho=\frac{e_4(s)}{\binom n4},\qquad
 \lambda=\frac{\binom{n-k+2}2}{\binom{n-2}2},
$$
where $e_4$ is the fourth elementary symmetric polynomial. The finite inequality is
$$
 M_n\le (1-\lambda)T+\lambda D+\frac{\lambda}{\rho}Q_n. \tag{1}
$$
In particular an additive error is $(1-\lambda)T+\lambda D+(\lambda/\rho-1)_+T$, since $Q_n\le T$. One can minimize over k or retain any better earlier bound.

Take a normal maximizing order with free prefix H. For each insertion $f=uv$ at index i, and each earlier H edge e disjoint from f, let $p_{ef}$ be the probability that e is nontriangular immediately after f in the graph induced on a uniform k-subset conditioned to contain all four endpoints. Put $W_i=\sum_e p_{ef}$ and $W=\sum_i W_i$.

**Rank estimate.** Include u and v in S and choose $k-4$ other vertices uniformly without replacement from the remaining $n-2$. Thus $|S|=k-2$. If $a_i$ counts present edges meeting S and U counts present H edges outside S without a common neighbor in S, then $\beta_i\le a_i+U$. Indeed project boundaries onto the outside coordinates. Each witnessed outside edge gives a unit column up to sign. Quotient out these coordinates. Each remaining outside suffix edge has a triangle at birth with only earlier other suffix coordinates. These columns are triangular with unit diagonal on the remaining suffix rows. This gives rank at least $i-a_i-U$ in any characteristic.

Let $d_i$ count present edges meeting f including f itself. Every disjoint present edge avoids S with probability exactly $\lambda$. Conditional on avoiding S, adjoining its two endpoints to S produces precisely the four-endpoint conditional sample above. Neither endpoint witnesses its own edge. Hence
$$
 \mathbb E a_i=(1-\lambda)i+\lambda d_i,\qquad
 \mathbb E U=\lambda W_i.
$$
The second equality retains the same avoidance factor as the first. Summing, $\sum d_i=D$ since every incident pair of distinct edges is counted once. We obtain $M_n\le(1-\lambda)T+\lambda D+\lambda W$.

**Expansion.** Sample a uniform ordered list of k distinct vertices. Replace position j by $s_j$ independent clones, expand the induced order into complete cross blocks and append internal edges. The induced H prefix expands to a triangle-free designated prefix. A successful disjoint pair contributes at least the product of its four sizes throughout the later block, since a triangle would project to a triangle on the sample. Distinct pairs count disjoint incidences. For each original pair the chance all four appear is $\binom k4/\binom n4$. Given appearance, the positions are uniform independently of the selected set, so the expected size product is $e_4(s)/\binom k4$. Thus $Q_n\ge\rho W$, proving (1). This refines [Junqi's chronological pivot and sampling argument](https://github.com/qsc032376-hash/flag-persistence-research/blob/19208d2357d9acc87c2ebaf26e7c538eafdb43c3/workstreams/junqi/TRANSFER.md).

**Asymptotics.** For $k=\lfloor\sqrt{3n}\rfloor$, expansion gives
$$
 \lambda=1-2k/n+O(1/n),\qquad \rho=1-6/k+O(1/n).
$$
Indeed $\sum s_j^2=n^2/k+O(k)$ and $\sum s_j^r=O(n^r/k^{r-1})$ for $r=3,4$. Substitute in $24e_4=n^4-6n^2\sum s_j^2+3(\sum s_j^2)^2+8n\sum s_j^3-6\sum s_j^4$. The two first-order losses agree, so $\lambda/\rho=1+O(1/n)$. Now $T=n^4/8+O(n^3)$ and $D=O(n^3)$ prove the displayed coefficient. For $k\sim c\sqrt n$ the leading coefficient of this particular additive budget is $\max(2c,6/c)/8$, minimized at $\sqrt3$. This explains the square-root barrier in this estimate alone.

**Why a direct stagewise comparison fails.** Begin with the complete bipartite graph on two parts of size 2m. Insert a perfect matching on the first side, then grow a clique on m vertices of the second side. Throughout that growth no cross edge is live, yet the join formula gives at least $(m-1)m$ Betti units at each of $\binom m2$ stages. Earlier prefix discrepancy costs only $O(m^3)$ and later live counts remain zero. Thus even normal orders can have $P-Q_H=\Omega(n^4)$ on the same order. Here the designated H is the entire free prefix. This rules out a uniform same-order cubic upper transfer. It gives no lower bound on $M_n-Q_n$.

## 2. Field exclusion by subgraph bounds

Use [Adamaszek, Theorem 1 and Lemma 3](https://arxiv.org/pdf/1208.3892). The [graph6 data](torsion.g6) are the 4 and 363 records in the [source appendix](https://arxiv.org/src/1208.3892), in order. Completeness relies on that published computer-assisted classification. We replay the following bounds independently of the [existing unrestricted 12-vertex optimization](https://github.com/qsc032376-hash/flag-persistence-research/blob/54be8407c203f4fac4901e0df640a1cdbfa395c3/workstreams/junqi/N12_RESULTS.md). We need only the explicit 520 lower witness from PR 11. We make no new claim to determine the exact unrestricted value.

For a census graph G on v vertices with t edges, let b be its graph cycle dimension minus the number of integral unit pivots in its triangle matrix in forest coordinates. These pivots work in every field, hence $\beta(G)\le b$. Find any packing of l edge-disjoint triangles. Sort the costs $c_e=(|N_G(u)\cap N_G(v)|-1)_+$ for $e=uv$ in decreasing order. Every i-edge subgraph has Betti number at most
$$
 F(i)=\min\left\{U(\min(i,\lfloor v^2/4\rfloor,t-l)),\
 b+\sum_{j=1}^{t-i}c_j\right\},
$$
where $U(0)=0$ and $U(x)=x+1-\min\{s:\lfloor s^2/4\rfloor\ge x\}$ otherwise.

For the first term order the subgraph edges and move free insertions first. The free graph misses at least one edge of each packed triangle. Its Betti number is bounded by the incidence-rank Mantel argument of PR 11, and later insertions cannot increase it. U is nondecreasing. For the second term restore the absent edges. If an edge creates r triangles, the boundary rank grows by at most r and for $r>0$ the cycle dimension grows by one. Its loss is at most $(r-1)_+$, bounded by the full graph cost. This also proves the claim for disconnected subgraphs.

**Extra vertices.** Put $m_s=\min_{|S|=s}e(G[S])$. At a stage with r missing core edges and j present neighbors in the core, adjoining one vertex raises $\beta_1$ by at most the reduced component count of its link, by Mayer–Vietoris. If the link has c components, representatives give $m_c\le r$. Also $m_j-r\le\binom{j-c+1}2$ by concentrating each component into a clique and maximizing at one large component. Let $g(j,r)$ be the largest $c-1$ passing both tests for $1\le c\le j$, or zero if none. For a second extra vertex with j neighbors including possibly the first, use $\max(g(j,r),1+g(j-1,r))$ when $j>0$, and zero otherwise. Deleting one link vertex can decrease its component count by at most one. The simpler bound using only $m_c\le r$ also suffices in several cases. Each count uses the missing edges at that stage, even when the core is incomplete.

**Twelve vertices.** A torsion stage is either a listed 12-vertex graph or contains one listed 11-vertex graph induced. For the former sum F through t and add $(66-t)b$. For the latter let d be the final extra degree at the torsion stage, from 0 through 10 since degree 11 gives a cone. At index i maximize $F(i-j)+(\min(j,\max\{s:m_s\le t-i+j\})-1)_+$ over feasible $0\le j\le d$, $0\le i-j\le t$. Cap by $U(\min(i,36))$. Sum through $t+d$ and use that last bound for all remaining stages. This works because the torsion stage follows the free prefix of a normal order. The largest ceilings are respectively 375 and 506, both below 520. A normal maximizer therefore avoids torsion. Its total agrees with characteristic zero by universal coefficients, and every rational total is at most its modular counterpart. This proves field independence through 12 together with PR 11.

**Thirteen vertices.** Suppose the torsion stage contains a proper induced torsion subgraph. By the classification it contains one of the listed cores. Every vertex at the torsion stage has degree at most 9 by Adamaszek's suspension lemma. For a 12-vertex core take one extra vertex and use the simpler link bound above. For an 11-vertex core take two extras and maximize the sum of their g bounds over splits of j into counts at most 9 each, counting their mutual edge only at the second vertex. At earlier stages maximize over j compatible with the core size and degree caps, relaxing the final extra-edge count. Cap by $U(\min(i,42))$. At the torsion stage $T_0=t+d$ use the full core and exactly d extra edges to obtain the bound L. Sum earlier caps through $T_0-1$, then add
$$
 (67-T_0)L+\min(1,L).
$$
Indeed at 67 edges the complement has 11 edges and is disconnected. The flag complex is a join over complement components. Nonzero first homology requires exactly two factors, each disconnected as an original graph. On a vertices disconnectedness requires at least $a-1$ missing edges, with equality forcing exactly two components. The two budgets sum to 11, so $\beta_1\le1$ there and vanishes later. The maximum over 3,706 cases is 752, strictly below $B_{13}=756$. Consequently a field-dependent maximum at 13 would require an irreducible torsion stage. This test does not exclude such a stage or predict its characteristic.

## 3. Sharp cubic order inside the complete-bipartite family

Write $Z(p,q)=Q^*(K_{p,q})$, $Z_n=\max_{p+q=n}Z(p,q)$ and use $B(p,q)$ for the analogous homological maximum, $p\le q$. Let $R=\binom{pq+1}2-P_{\rm pre}(p,q)$ from [PR 11, equation (1)](RESULTS.md). Then
$$
 R\le Z(p,q)-B(p,q)\le R+\binom q3. \tag{2}
$$

After the cross prefix a live edge joins two internal isolates. At any fixed internal edge count the most isolates and the most components are simultaneously attained by growing a single clique. Indeed i edges need at least the least a with $\binom a2\ge i$ active vertices, and graph rank r permits at most $\binom{r+1}2$ edges. Thus optimizing the interleaving of these two clique chains suffices for both objectives. In a clique expansion only its first edge changes the weight, and moving the rest immediately after it cannot decrease the total. This justifies both block recurrences in the checker.

Once both sides start, isolates equal reduced component counts on each side. Before that, a block growing one side to size j gives excess $(j-1)(q-j)$ if the growing side has size q, and similarly for p. Summing all possible initial blocks costs at most $\sum_{j=2}^q(j-1)(q-j)=\binom q3$. The prefix difference is exactly R. Compare on each common schedule and then maximize to prove (2), including singleton sides.

At a B-maximizing split both sides are linear in n. Indeed the balanced prefix gives $\Omega(n^4)$ while persistence never exceeds $Npq$. Hence $R=\Theta(n^3)$ there, for example by the rank lower bound on the last half of the prefix. The upper bound in (2) is uniformly cubic. Thus $Z_n-B_n=\Theta(n^3)$, even allowing different optimizing splits. At 40 the unique smaller sides are 18 for B and 17 for Z, disproving identical finite rounding. The corrected leading order is shared, so by [Phase V's unique restricted maximum](../../phases/persistence_phase5/README.md) both smaller-side proportions approach the same limit. No eventual rounding formula is asserted.

Since $Q_n\ge Z_n$, any field with $M_n-B_n=o(n^3)$ must have a cubic lower gap $Q_n-M_n$ along that sequence. Conversely $|Q_n-M_n|=o(n^3)$ would force an unrestricted improvement of order at least cubic over B. Equality $C_*=B_*$ alone controls only the quartic scale and implies neither premise. Equation (1) and the inherited lower bound keep the normalized field spread $O(n^{-1/2})$ uniformly. No new leading-order obstruction to equality follows.

## Reproduction

Run from the repository root with Python 3.10+ and Lean 4.8.0. No Python packages or network are needed.

~~~sh
python -B workstreams/junrui/sharp.py
lean workstreams/junrui/Sharp.lean
~~~

[Python](sharp.py) imports the PR 11 verifier. It evaluates the finite ceilings, checks conditional ranks and disjoint successes on 100 seeded normal orders with exhaustive sample counts, and checks (2) on every split through 60. [Lean](Sharp.lean) checks only natural-number combination and exclusion lemmas. The graph arguments and census completeness are outside the Lean formalization. See the [execution log](sharp.log).
