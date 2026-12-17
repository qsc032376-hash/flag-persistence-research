# From first-triangle times to degree-one total persistence

Let $N=\binom n2$. Write $M_n(\mathbb F)$ for the largest degree-one total persistence of a complete edgewise flag filtration, and $Q_n=\max_H Q^*(H)$ for the largest prefix-only lifetime reward. The maximum here ranges over **all** triangle-free prefixes on the same $n$ vertices. For every field and $b=\lceil\sqrt n\rceil$, we prove

$$
 Q_n-N(n-1)\ \le\ M_n(\mathbb F)\ \le\ Q_n+4Nnb. \tag{1}
$$

The upper bound compares different filtrations. Section 4 gives a version that preserves a prescribed complete blow-up prefix and accommodates a growing number of classes. Section 2 gives an exact identity for each individual filtration. Section 6 independently derives the archive's 12-vertex counterexample to the published conjecture and a positive rational lower bound on the gap between the balanced and unrestricted leading coefficients.

## 1. The published question and the two objectives

Fix a vertex set $V$, $|V|=n\ge4$, and a field $\mathbb F$. Order all unordered pairs $e_1,\ldots,e_N$. Write $G_i=(V,\{e_1,\ldots,e_i\})$ and $X_i=X(G_i)$ for its clique complex. Every clique enters together with its last edge. Use unit edge-index time and half-open barcode intervals. Stage zero adds zero to degree-one persistence, as does the final simplex. Reduced and ordinary homology coincide in degree one. If $\beta_i=\dim H_1(X_i;\mathbb F)$, interval decomposition and double counting give

$$
 P(\pi)=\sum_{[a,d)}(d-a)=\sum_{i=1}^N\beta_i.
$$

Indeed an interval has dimension one at exactly the indices $a,\ldots,d-1$. This convention fixes both the scale and endpoints. A partial edge order from the empty graph can also be completed with nonnegative additional Betti terms.

Conjecture 34 in the **published SoCG version**, §8, asserts that the §7 filtrations attain the maximum of this sum among all edgewise flag filtrations in degree one. Section 7 works on $K_n$, with fixed $n$. Its Theorem 31 assumes a maximum number of bars. By Corollary 25 that constraint is equivalent to visiting the balanced $K_{\lfloor n/2\rfloor,\lceil n/2\rceil}$ at its edge count. Theorem 16 and Definition 13 supply a fiberwise optimal initial segment through that graph. Theorem 31 prescribes the subsequent clique growth up to $\binom{n-1}{2}+1$ edges. Theorem 18 gives vanishing afterwards. The conjectural step is removing the bar-count constraint. [Published paper, §§2, 4–8](https://doi.org/10.4230/LIPIcs.SoCG.2025.14)

Now designate a triangle-free graph $H=G_h$. The empty prefix and isolates are allowed. For $e\in H$ let $b_e$ be its insertion index, and define its first-triangle index by

$$
 d_{uv}=\min_{w\ne u,v}\max\{b_{uv},b_{uw},b_{vw}\},
$$

where insertion indices on the right are defined for all edges. Let $L_i$ be the set of edges of $H$ already inserted and in no triangle of $G_i$. Counting edge-index incidences gives the archive's score

$$
 Q_H(\pi)=\sum_i |L_i|=\sum_{e\in H}(d_e-b_e)
 =\frac{h(h+1)}2+\sum_{i=h+1}^N |L_i|,\qquad Q^*(H)=\max_{\pi:\,G_h=H}Q_H(\pi).
$$

The suffix is arbitrary. An edge born outside $H$ contributes no reward, even when it closes a long cycle. Reordering the prefix preserves $Q_H$ for a fixed suffix. Counting only disjoint pairs $(e,e_i)$ removes at most $N+n\binom{n-1}{2}$ terms, since each pair of different incident edges has at most one contributing order. [Lean-XVI, §1](../../lean/FlagPersistenceLean-XVI/README-XVI.md) · [Lean-XX, §2](../../lean/FlagPersistenceLean-XX/README-XX.md) · [Phase XII](../../phases/persistence_phase12/README.md)

Write $M_H^{\rm arb}$ for the maximum of $P$ through $H$. Write $M_H^{\rm leg}$ when every suffix edge is required to complete a triangle at insertion, called a **legal suffix** in the archive. Prefix order is free in both optimizations. Use the latter maximum only if such a continuation exists. For a connected prefix, repeatedly joining vertices at distance two completes the graph legally, since a connected noncomplete graph has a shortest path of length two between some nonadjacent pair. Conversely, legal edges never merge components, so connectedness is necessary.

## 2. Exact transfer on a given order

For a spanning graph $A$, write $c(A)$ for the number of components including isolates, $B(A)$ for the span of its oriented triangle boundaries in the edge chain space, and $\beta(A)=\dim H_1(X(A);\mathbb F)$. Since the graph incidence rank is $n-c(A)$,

$$
 \beta(A)=|E(A)|-n+c(A)-\dim B(A). \tag{2}
$$

A spanning forest gives the incidence rank, with every other edge column a linear combination along its forest path. Boundaries in degree one come from triangles, regardless of higher cliques. Their rank counts independent relations over the given field.

**Proposition 1 (the exact correction).** Delete $L_i$ from $G_i$ to obtain the spanning graph $R_i$. Then

$$
 P(\pi)-Q_H(\pi)=\sum_{i=1}^N
 \big[\beta(R_i)-(c(R_i)-c(G_i))\big]. \tag{3}
$$

In particular

$$
 Q_H(\pi)-\sum_i(c(R_i)-c(G_i))\le P(\pi)
 \le Q_H(\pi)+\sum_i\beta(R_i).
$$

Thus $M_H^{\rm arb}\ge Q^*(H)-N(n-1)$. A schedule-wise upper transfer $P\le Q_H+E$ follows whenever the sum of residual Betti numbers is at most $E+\sum_i(c(R_i)-c(G_i))$.

*Proof.* No triangle uses a deleted edge. The two triangle boundary spans agree under coordinate inclusion. Subtract (2) for $R_i$ from (2) for $G_i$ and sum. Before or at $h$, $R_i$ consists of isolates, so the exact prefix shortfall is $\sum_{i=1}^h(n-c(G_i))$. ∎

One can also separate the lives of homology classes from those of edges. For $i\ge h$ let $r_i=\dim B(G_i)$ and $s_i$ be the rank of the projection of $B(G_i)$ onto the $i-h$ suffix-edge coordinates. Then the persistent rank from $h$ to $i$, and the dimension at $i$ contributed by bars born later, respectively, are

$$
 \begin{aligned}
 \operatorname{rank}(H_1(X_h)\to H_1(X_i)) &= h-n+c(H)-r_i+s_i,\\
 \dim\operatorname{coker}(H_1(X_h)\to H_1(X_i)) &= i-h+c(G_i)-c(H)-s_i. \tag{4}
 \end{aligned}
$$

In fact $B(G_i)\cap C_1(H)$ consists of cycles and has dimension $r_i-s_i$. Quotient the cycle space of $H$ by this intersection for the first equality, then subtract from (2) for the second. Dependency among triangles, killing an old class, and creating a later bar are all accounted for by these ranks.

Adding an edge with no common neighbor introduces no triangle. It gives an injection on $H_1$ and one new class exactly when its endpoints were already connected. If a common neighbor exists, subtract a multiple of a newly formed triangle boundary from any cycle to eliminate the new edge. The resulting old cycle represents the same class, so the map is surjective. This proves that a legal suffix has zero cokernel in (4), even though many edges of $H$ that are already triangular may still support old classes.

## 3. Passing to normal orders

Call an insertion free when it creates no triangle. If a triangle-creating edge $f$ is immediately followed by a free edge $e$, swap them. The witness for $f$ existed before either insertion, and removing $f$ cannot supply a witness for $e$. The types therefore persist. The only changed state goes from $G+f$ to $G+e$. The surjection and injection just proved give $\beta(G+f)\le\beta(G)\le\beta(G+e)$. Repetition puts every free insertion first, with a connected triangle-free prefix and a legal suffix. Thus $M_n$ is attained by a normal order over every field. The same swap increases the sum of all nontriangular-edge counts, since a free edge raises the count by one and $f$ cannot raise it. On a normal order all live edges belong to the prefix. On any order the prefix-only count is bounded by the all-edge count. Consequently the maximum of the latter sum equals $Q_n$ **at finite $n$**. These normalizations can produce different optimizers. [Phase VI, §1](../../phases/persistence_phase6/README.md) · [Phase VII, §§1–2](../../phases/persistence_phase7/README.md)

For fixed $H$, sorting only within the suffix preserves the visit to $H$, but can enlarge the free prefix to a triangle-free $J\supseteq H$. It yields the useful reduction $M_H^{\rm arb}\le\max_{J\supseteq H}M_J^{\rm leg}$ over connected triangle-free $J$. Any upper bound used on the right must allow all such enlargements.

## 4. A finite transfer by sampling vertices in parts

**Lemma 2 (rank after choosing witnesses).** In a filtration with triangle-free prefix $H$ and legal suffix, choose any $S\subseteq V$ at any stage $i$. Write $U_i(S)$ for the present prefix edges with both ends outside $S$ and **no** common neighbor in $S$. If $a_i(S)$ counts present edges incident to $S$, then

$$
 \beta_i\le a_i(S)+|U_i(S)|. \tag{5}
$$


*Proof.* Project triangle boundaries to the present edge coordinates disjoint from $S$. An outside edge with a common neighbor in $S$ gives a nonzero unit vector on that coordinate, up to sign. Quotient by all these unit directions. For each remaining outside suffix edge use a triangle from its own insertion. Its boundary still has a nonzero coefficient on that edge, and all other suffix entries in it are earlier. Restricting to the remaining outside suffix coordinates gives a triangular matrix with nonzero diagonal. Thus the rank of $B(G_i)$ is at least the number of outside coordinates except those in $U_i(S)$. Apply (2) and $c(G_i)\le n$. During the prefix there are no suffix coordinates and the argument also applies. ∎

**Theorem 3 (partition bound).** Partition $V$ into $k$ nonempty parts of size at most $b$. Select one uniformly random representative per part, independently, and let $R$ be their set. Expand $H[R]$ back to $V$ by replacing each representative by its independent part and each edge by all cross pairs between its parts. Denote this triangle-free graph by $J_R$. For every normal order $\pi$ with prefix $H$, over every field,

$$
 P(\pi)\le {\mathbb E}_R Q^*(J_R)+Nn(k+3b). \tag{6}
$$

If the parts are independent in $H$ and every pair of parts is complete or empty in $H$, then $J_R=H$ for every sample.

*Proof.* Write $s_A$ for the size of part $A$. Restrict $\pi$ to pairs of representatives, keeping relative order. Expand each representative edge into a consecutive block of all its cross pairs, and append all within-part edges at the end. This gives a full order through $J_R$. Call a representative pair of edges $(e,f)$ successful if their four parts are distinct, $e\in H[R]$ precedes $f$, and $e$ is nontriangular on the representatives just after $f$. If their parts are $A,B,C,D$, this pair contributes at least $s_As_Bs_Cs_D$ to the expanded score. During the entire $f$ block all copies of $e$ are present. A triangle covering a copy would project to a representative triangle already present after $f$, since within-part edges are still absent. Different pairs count distinct edge-index incidences. Let $W(R)$ be the sum of the displayed weights over successful pairs. Hence $W(R)\le Q^*(J_R)$.

For original edges $e\in H$ and $f=e_i$ in four distinct parts with $e$ already present at $i$, let $p_{e,f}$ be the probability that $e$ has no common neighbor in $G_i[R]$, **conditioned on the four endpoints being the representatives**. The conditional event is evaluated after inserting $f$. The chance to select these endpoints is $1/(s_As_Bs_Cs_D)$. Expanding the expectation and cancelling this probability with the weight gives

$$
 {\mathbb E}W(R)=\sum_{(e,f)}p_{e,f}. \tag{7}
$$


Fix an insertion $f$ between distinct parts $C,D$. To apply (5), sample $S$ by fixing the two endpoints of $f$ as representatives and independently sampling the other parts. Always $a_i(S)\le nk$. For $e$ in two further distinct parts, couple this sample with the four-endpoint conditional sample by replacing the representatives of the two parts of $e$ by its endpoints. If $e\in U_i(S)$, it is present, and neither newly chosen endpoint can witness its own edge. All other representatives are unchanged. Thus $\Pr(e\in U_i(S))\le p_{e,f}$. The sample for (5) is common to every $e$ for this $f$; only this last comparison uses a different conditional sample per pair.

Write $I=\sum_A\binom{s_A}2\le nb/2$. At a between-part insertion at most $I+2bn$ potential edges $e$ fail the four-part condition, by counting within-part edges and edges incident to $C\cup D$. For the $I$ within-part insertions $f$, bound $\beta_i\le N$. Sum (5) in expectation, use (7), and bound the accumulated error by

$$
 IN+N(nk+I+2bn)\le Nn(k+3b).
$$

This proves (6) including all prefix indices. The final assertion follows from the definition of a complete blow-up. ∎

**Corollary 4 (unrestricted and fixed-prefix optima).**

Equation (1) holds. In particular $M_n(\mathbb F)=Q_n+O(n^{7/2})$ uniformly in $\mathbb F$. If $H$ is a complete blow-up of a triangle-free graph on $r$ nonempty classes and has a legal continuation, then

$$
 M_H^{\rm leg}\le Q^*(H)+Nn(4\lceil\sqrt n\rceil+r). \tag{8}
$$

The upper error in (8) is $o(n^4)$ even for $r=o(n)$. If $H$ is maximal triangle-free then every suffix is legal and (3) gives the reverse bound $M_H^{\rm leg}\ge Q^*(H)-N(n-1)$. For $U_n$ any upper bound on $Q^*(H)$ uniform over all triangle-free $H$, (1) gives the finite bound $M_n\le U_n+4Nn\lceil\sqrt n\rceil$. In particular any uniform leading-order upper bound transfers with its coefficient.

*Proof.* Normalize an optimal Betti order by §3. Partition arbitrarily into at most $b=\lceil\sqrt n\rceil$ parts of size at most $b$. Every $J_R$ qualifies for the maximum defining $Q_n$. Apply (6), and apply (3) to an order attaining $Q_n$ for the lower bound. For (8), split each original class into parts of size at most $b$. This takes at most $n/b+r$ parts and gives $J_R=H$ identically. Maximal triangle-freeness supplies a common prefix neighbor for every missing edge. The last claim is substitution. ∎

For completeness the common normalized limit exists. The sequence $Q_n/n^4$ is bounded since $Q_n\le N^2$. Take a maximizing template on $m$ vertices, with at least $Q_m-\binom m2-m\binom{m-1}2$ successful disjoint pairs by §1. For arbitrary $n\ge m$, give each template vertex $\lfloor n/m\rfloor$ independent copies. Keep the remaining vertices isolated until the final completion. The block construction in Theorem 3 yields at least $\lfloor n/m\rfloor^4$ times the disjoint count. Taking the lower limit in $n$, then taking $m$ along a subsequence realizing the upper limit, proves convergence. Equation (1) transfers that limit to Betti persistence uniformly over fields. This argument gives no finite equality of optimizing orders. [Phase VIII, §1](../../phases/persistence_phase8/README.md)

## 5. Counterexamples and the roles of the hypotheses

**Component and rank corrections.** An isolated edge already contributes one to the live count and zero to $\beta_1$. For $K_4$ the four triangle columns have rank three over every field. Three faces incident to a fixed vertex have distinct opposite edges, and the boundary of the oriented tetrahedron gives the fourth relation. This is the smallest graph with dependent triangle columns. Replacing rank by the number of triangles gives a negative Betti number at this stage.

**Late births and tied maximizers.** On four vertices take $H=\varnothing$ and insert a square before its diagonals. Its one bar has length one while $Q^*(H)=0$. Four is minimal for nonzero flag $H_1$, since on three vertices the only graph cycle is a filled triangle. A connected example of a late birth takes a spanning path on four vertices as prefix and closes its square. Even fixing a nonempty prefix and maximizing $Q_H$ need not select a Betti maximizer. Start with edge $01$ and follow either $23,13,12,03,02$ or $23,13,02,12,03$. Both attain $Q^*(\{01\})=4$, since before $01$ enters a triangle at most one edge from each of vertices 2 and 3 to its ends can be present. The Betti totals are zero and one. This failure also first becomes possible on four vertices.

There is an order-$n^4$ obstruction even for a connected designated prefix with arbitrary suffix. Take the spanning double star $H$ of $K_{m,m}$ formed by all cross edges incident to either end of one fixed edge, with $n=2m$. The two centers and the two sets of leaves give four blow-up classes. Then $Q^*(H)\le(n-1)N$. Complete the biclique first. Once the tree is present and before any internal edges, $\beta(G_i)=i-n+1$, so these stages alone give $\sum_{j=1}^{m^2-n+1}j=\Theta(n^4)$. Replacing $M_H^{\rm leg}$ by $M_H^{\rm arb}$ in a proposed uniform fixed-prefix $o(n^4)$ transfer can therefore fail.

**Triangular edges supporting old homology.** Begin with $K_{4,2}$, then add two disjoint edges inside the four-vertex part. Every edge is triangular, yet the internal parts each have two components and $\beta_1=1$ by Proposition 5 of the paper. Both insertions are legal. Six is minimal for positive flag $H_1$ with no nontriangular edges. Indeed graph cycles span the cycle space over every field, and splitting along chords shows that some induced cycle of length at least four must represent a nonzero class. On at most five vertices an induced pentagon has no triangle at all. For an induced square every triangle covering a perimeter edge would have to use the single possible outside vertex. Covering the perimeter forces that vertex to cone off the square. This contradiction proves minimality.

The discrepancy can accumulate to leading order **on the very same legal order**. Begin with $K_{2t,2t}$, $t$ even. Insert a perfect matching in one part, so all live prefix edges disappear. Make the union of the vertices of $t/2$ of those pairs a clique, and complete the graph arbitrarily afterwards. The clique-building interval has $\binom t2-t/2$ steps. Throughout it the first part has at least $1+t/2$ components, the other $2t$, so $\beta_1\ge(t/2)(2t-1)$ while $|L_i|=0$. Before the end of the matching the total negative contribution to $P-Q_H$ is at most $N(n-1)$ by (3), and all later contributions are nonnegative. Thus $P-Q_H=\Omega(n^4)$ along these orders. This also explains why an optimized transfer such as (8) needs freedom to change the suffix.

## 6. The Section 7 benchmark

**Proposition 5 (the archive's 12-vertex witness).** Over every field the Section 7 extremal value for $n=12$ is 519, and a full edgewise filtration has total persistence 520.

*Proof.* Label the vertices $1,\ldots,12$. First insert the opposite-parity pairs on $1,\ldots,11$ in order of increasing larger, then smaller, endpoint. To form the balanced prefix, join 12 to the six odd vertices in increasing order. For the competing prefix join it to the five even vertices instead. Write $B$ for the side containing 12 and $A$ for the other side. Use the same within-side order, increasing larger endpoint first, throughout the suffix. Exponents in the next display count **edges** taken from that side's list.

$$
\begin{array}{c|l}
 K_{6,6} & B^6 A^6 B^4 A^4 B^5 A^5\\
 K_{5,7} & B^{15} A^6 B^6 A^4
\end{array}
$$

Both full orders exhaust all 66 pairs. The balanced prefix is Definition 13 and the suffix grows first to clique sizes $(4,4)$, then $(5,5)$. The next edge connects one entire part and kills the last class. This is the $n=12$, $j_n=\lfloor(3n-2)/8\rfloor=4$ case of Theorem 31, hence it realizes the constrained maximum.

Here is an all-fields calculation of the scores. At vertex $v=2,\dots,11$, the $\ell$th attachment to the preceding connected active vertices gives $\beta=i-v+1$, where $i$ is the current edge count and $1\le\ell\le\lfloor v/2\rfloor$. Summing in these ten blocks gives respectively $0,0,1,3,9,15,30,42,70,90$, total 260. The first five attachments of vertex 12 have Betti numbers 20 through 24. Once all cross pairs are present, the flag complex is a join and $\beta_1=(c_A-1)(c_B-1)$ by the reduced join formula over a field (published Proposition 5). Growing an internal clique from size $k-1$ to $k$ reduces its part's component count on the **first** of its $k-1$ edges. The block totals below use these post-insertion counts.

| Prefix | Stages 1–35 | Further prefix | Suffix block sums | Total |
| --- | ---: | ---: | --- | ---: |
| $K_{6,6}$ | 370 | 25 | 80, 32, 8, 4, 0, 0 | 519 |
| $K_{5,7}$ | 370 | 0 | 140, 10, 0, 0 | 520 |

For the balanced order the six suffix sums are $20+2(15)+3(10),\,8+2(6)+3(4),\,4(2),\,4(1),\,0,\,0$. For the unbalanced order the four are $20+2(16)+3(12)+4(8)+5(4),\,3+2(2)+3(1),\,0,\,0$. These give 124 and 150, respectively. This proves the strict inequality using integer counts and the published constrained theorem. The unrestricted maximum at 12 may be larger. [Phase III witness](../../phases/persistence_phase3/README.md) · [Published Theorem 31](https://doi.org/10.4230/LIPIcs.SoCG.2025.14)

The constrained suffix bound 124 also admits a short independent certificate. In a part of size six with $c$ components, the edge count is at most $\binom{7-c}{2}$. Indeed merging the excess sizes $|C|-1$ of two components into one only increases the sum of the component edge capacities. At each internal edge count a growing clique attains this component bound. Thus for each interleaving of the two sides it suffices to consider two growing cliques. Expansion block $i$ consists of $i$ edges, and the component count falls only at its first edge. Move each remaining edge of that block to immediately after the first, preserving within-side order. Moving a component-preserving edge before an opposite-side edge weakly increases the intervening Betti number by the join formula. Processing the blocks in the order of their first edges yields a maximizing block interleaving.

Let $D(i,j)$ be its optimal exclusive reward up to the completion of blocks $i,j$ on the two sides. With $w=(5-i)(5-j)$, the last block gives $D(i,j)=\max\{D(i-1,j)+iw,D(i,j-1)+jw\}$, omitting negative indices and setting $D(0,0)=0$. The rows in order $i=0,\ldots,5$ are

$$
\begin{pmatrix}
0&20&50&80&100&100\\
20&36&62&88&104&104\\
50&62&80&100&112&112\\
80&88&100&112&120&120\\
100&104&112&120&124&124\\
100&104&112&120&124&124
\end{pmatrix}.
$$

Thus the attained 124 is also an upper bound for every continuation of $K_{6,6}$. Combining it with the prefix bound from Theorem 16 recovers 519 independently of Theorem 31's suffix classification.

**A leading-order separation.** A rational example also separates the balanced candidate from the unrestricted optimum at scale $n^4$. Take $n$ a multiple of 16, part sizes $xn,yn$ with $x\le y=1-x$, and put $d=y-x$. Insert all cross edges first. Grow a clique in the larger part to size $(j+d)n$, then one in the smaller to $jn$. Next alternate expansions, larger part first, increasing both sizes one vertex per round, and finish the filtration. Take the balanced prefix order above generalized by alternating vertices for the balanced candidate. For any cross-prefix order, (2) gives the prefix sum $(xy)^2n^4/2+O(n^3)$.

The full leading coefficient for this schedule is

$$
 A(x,j)=\frac{x^2y^2}{2}
  + x\int_0^{j+d} z(y-z)\,dz
  +(x-j)\int_0^j z(x-z)\,dz
  +\int_j^x(2z+d)(x-z)^2\,dz .
$$

Indeed at clique size $zn$ an expansion has $zn+O(1)$ edges. The two reduced component counts divided by $n$ are the remaining fractions on each side up to $O(1/n)$. In the alternating rounds they are both $x-z+O(1/n)$ and the two expansions together have $(2z+d)n+O(1)$ edges. There are $O(n)$ expansions. After division by $n^4$ the sums are Riemann sums of the displayed polynomials with error $O(1/n)$, including the one-vertex rounding and the initial empty internal graphs.

For the balanced filtration Theorem 31 permits the size $3n/8$ when $16\mid n$. Elementary integration gives

$$
 A(1/2,3/8)=1051/24576,\qquad
 A(7/16,5/16)=1427/32768,\qquad
 A(7/16,5/16)-A(1/2,3/8)=77/98304.
$$

For instance the last integral is $(x-j)^3/3-(x-j)^4/2$ since $2x+d=1$. Thus the second explicit family beats the best through-balanced family by $(77/98304)n^4+O(n^3)$ along these sizes. This calculation uses no optimization of the split, no numerical quadrature and no assumption about the global optimum. The archive treats more general choices of sizes and schedules. [Phase IV](../../phases/persistence_phase4/README.md) · [Phase V](../../phases/persistence_phase5/README.md)

## 7. Scope of the transfer

The rank and sampling arguments establish the finite comparison (1) without a graph removal lemma. The archived Phase VI static cleaning argument deletes edges before counting survivors. Its transfer to a lifetime upper bound uses reordering at common checkpoints and optimization over the resulting full orders. Its pointwise lower bound follows directly from (3). Phase XXX–XXXIII, Theorem C, instead keeps a fixed blow-up prefix and allows its legal Betti suffix to become arbitrary when optimizing reward. Lemma 2 uses its chronological pivot idea. Theorem 3 supplies a quantitative proof in that setting and explicitly identifies the prefix after sampling outside it. The protected-edge bounds of Lean-XVI–XXIII can enter (1) or (8) only with their own domain and hypotheses. [Phase VI, §§2, 4](../../phases/persistence_phase6/README.md) · [Phase XXX–XXXIII, §§4–6](../../phases/persistence_phase30/README.md) · [Lean-XXIII](../../lean/FlagPersistenceLean-XXIII/README-XXIII.md)

A uniform bound $Q^*(H)\le (B+o(1))n^4$ across all triangle-free $H$, together with a Betti construction attaining the coefficient $B$, determines the unrestricted leading coefficient. Bounds for selected prefix families require an additional argument covering the optimizing prefixes. Fixing an arbitrary prefix after resampling, transferring a restricted suffix rule through the expansion, obtaining finite exact optimality, and determining the unrestricted extremizers each require additional information. The explicit comparisons in §6 already rule out the balanced answer to Conjecture 34. The value of the unrestricted leading coefficient and the exact unrestricted optimum at 12 remain undetermined here.

The published paper and arXiv submission history were checked on 2026-12-06. The arXiv record listed v1. A title, author, and conjecture search located no separate published correction or independent published resolution. The archive contains the earlier counterexample and asymptotic research drafts cited above. The present proofs stand independently of their numerical files. [DROPS record](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SoCG.2025.14) · [arXiv version history](https://arxiv.org/abs/2502.21294)
