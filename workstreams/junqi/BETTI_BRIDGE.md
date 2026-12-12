# From the local lifetime estimate to Betti persistence

**PR #9, audited from c9b0831.** [Analytical checks and limitations](PR9_AUDIT.md) · [Reverse comparison](REVERSE_TRANSFER.md) · [Finite sampling](FINITE_SAMPLING.md)

The relevant graph of an arbitrary order is the graph of **all edges free at insertion**. On a normal order it is an actual triangle-free prefix. On an arbitrary order the original graph at the corresponding index can contain triangles. The local estimate controls the Betti sum when every cut limit of these free graphs has target edit at most $10^{-1000000}$. Showing this for every near-maximizing sequence is the outstanding stability step.

The published Conjecture 34 asks for the balanced construction to maximize degree-one total persistence. It already fails over every field at 12 vertices, where the balanced maximum is 519 and the unbalanced witness scores 520. The remaining asymptotic questions are whether the *best split* gives the unrestricted leading coefficient and which graphs near-maximizers must approach. Even a positive answer to both would leave exact finite optimization as a separate problem. [Published question and counterexample](TRANSFER.md) · [12-vertex exhaustion](UNRESTRICTED_N12.md) · [Optimal biclique profile](BIPARTITE_OPTIMUM.md)

## 1. Which graph of the order enters the theorem?

Use one edge per step on $K_n$, adding every clique with its last edge. Write $G_i$ for the state after step $i$, $N=\binom n2$, and $P=\sum_i\dim H_1(X(G_i);\mathbb F)$ for the sum of half-open bar lengths. The field may vary with $n$. Put $\alpha=\alpha_*$, $k=\lfloor\alpha n\rfloor$, $h_*=k(n-k)$ and
$$
 D_n(G)=n^{-2}\min_{|A|=k}|E(G)\triangle E(K_{A,A^c})|.
$$
This is defined even for graphs containing triangles. Set $B_*=F(\alpha)$, $d=10^{-1000000}$ and use the conservative coefficient $c=0.1598167563$ from the local theorem. [Local statement](effective-local-radius/EFFECTIVE_LOCAL_RIGIDITY.md)

| Graph | What the Betti comparison permits |
|---|---|
| A specified triangle-free $H=G_j$ | General suffixes may make additional free insertions. All such $H$ are subgraphs of the free graph. |
| $H_f$, all edges having no common neighbor at insertion, $h=\lvert E(H_f)\rvert$ | Stable sorting realizes it as a connected triangle-free prefix followed by triangle-creating insertions. This is the input to the upper transfer. |
| Actual $G_h$ and $G_{h_*}$ of the unsorted order | The inversion count controls the edit from $G_h$ to $H_f$. A count of indices controls the further change to $G_{h_*}$. |

For a specified $H$, let $L_i$ consist of its present edges lying in no current triangle and let $R_i=G_i-L_i$. Removing those edges keeps the triangle boundary space intact. Thus $P-Q_H=\sum_i[\beta_1(R_i)-c(R_i)+c(G_i)]$, with $c(G)$ here denoting component count. This gives $P\ge Q_H-N(n-1)$ but offers no general small upper error. A spanning double star can be completed freely to a biclique. Even a legal matching inserted into a complete biclique can kill all live originals while a positive density of Betti classes remains. The partition transfer below compares with an **optimized** score on a different order. [Rank identity, examples and transfer](TRANSFER.md)

**The literal initial segment can stay far even for asymptotic optimizers.** Start with an optimal normal order on $n-3$ vertices. Its connected free graph has a spanning tree. Move that tree to the front within the free block. Each affected Betti number equals edge count minus incidence rank, so the total cost is at most $N(n-1)$. Attach three fresh vertices by a path $u x,xy,yz$ from an old vertex $u$ immediately after the tree, then insert $xz$. Resume the remaining old order and finally complete all remaining edges. The added filled triangle is attached by a single bridge and contributes zero to $H_1$ throughout the old replay. The resulting score is at least $M_{n-3}(\mathbb F)-N(n-1)=M_n(\mathbb F)-o(n^4)$ by the [common all-fields limit](TRANSFER.md#4-a-finite-transfer-by-sampling-vertices-in-parts). Yet the longest initial triangle-free segment is a spanning tree. Its $D_n$ tends to $\alpha(1-\alpha)$. Thus even global stability would allow literal designated prefixes far outside the local radius.

## 2. The actual filtration and its normal order

Let $\pi^\uparrow$ stably move the free edges to the front. A triangle-creating edge followed immediately by a free edge can be swapped without changing their types. The triangle-creating edge retains its earlier witness. Moving the free edge earlier cannot supply it with a witness. Only the intermediate state changes. On inserting the triangle-creating edge the homology map is surjective by eliminating that edge with a triangle boundary. The free insertion is injective and raises $\beta_1$ by one when its endpoints were already connected. Triangle-creating insertions cannot change connectivity. A free edge therefore has the same component-merge status when it moves past a triangle-creating insertion. Each such inversion involving a cycle-creating free edge gains at least one unit under sorting. In particular the gain is at least the sum, over those free cycle births, of the number of triangle-creating insertions preceding each in the unsorted order. The component partition is determined just by the earlier free edges, whose relative order is unchanged.

If $l$ of the first $h$ positions were triangle-creating, exactly $l$ free edges occur later. At most $n-1$ of these merge components. With $u_n=l/n^2$,
$$
 P(\pi^\uparrow)-P(\pi)\ge l(l-n+1)_+,\qquad
 |E(G_h)\triangle E(H_f)|=2l.                                      \tag{1}
$$
In particular for $\Delta_n=(M_n(\mathbb F)-P)/n^4$ one has $u_n\le\sqrt{\Delta_n}+1/n$. Also $|h-h_*|/n^2\le D_n(H_f)$. The triangle inequality yields
$$
 D_n(G_h)\le D_n(H_f)+2u_n,\qquad
 D_n(G_{h_*})\le 2D_n(H_f)+2u_n.                                   \tag{2}
$$
The first actual state is controlled unconditionally relative to the free graph. The second is at a predetermined index. [Inversion budget](asymptotic-rigidity/STRUCTURAL_LEMMAS.md#1-a-finite-inversion-budget-uniform-in-the-coefficient-field)

## 3. Transfer at the same limiting edit

Take any subsequence on which the equal-block representations of $H_f$ converge in cut distance to $W$. Write $V_W$ for the maximum marked prefix reward at this limit and $D_*(W)$ for the infimum of prescribed-size edit, allowing atomless lifts. Then
$$
 D_n(H_f)\longrightarrow D_*(W),\qquad
 \limsup \{P(\pi)/n^4+u_n^2\}\le V_W.                                \tag{3}
$$

**Edit.** For a set $A$ of mass $\alpha$ the cost is $\frac12\int W+\alpha(1-\alpha)-2\int_{A\times A^c}W$. The difference between the costs for two aligned kernels is at most $\frac52$ times their cut norm difference, uniformly in $A$, by taking the full square and one rectangle. Taking infima preserves this bound. On common atomless extensions the cost depends only on the fractions of each type assigned to $A$, which can be realized by an independent uniform coordinate. On the finite equal-block graphon the minimum at $k/n$ is exactly the integral minimum. Moving two fractional blocks oppositely gives a concave quadratic cost, hence one can round one of them to an endpoint without increasing cost and iterate. Changing the target from $k/n$ to $\alpha$ costs at most $1/n$. [Rounding proof](low-degree-attachment-rigidity/FINITE_EDIT_TRANSFER.md)

**Score.** Apply Theorem 3 of the transfer note to $\pi^\uparrow$. Use a random balanced partition into $s=\lceil\sqrt n\rceil$ parts, maximum size $b=\lceil n/s\rceil$, and sample one independent uniform representative per part. Let $J$ be the independent-part expansion of the induced free graph on these representatives. Then
$$
 P(\pi^\uparrow)\le\mathbb E Q^*(J)+Nn(s+3b).
$$
This is an all-fields rank inequality. A common witness set supplies unit boundary pivots and the remaining suffix coordinates have triangular pivots from their own insertions. The four-distinct-part comparison weights each sampled success by the product of the part sizes. [Full finite proof](TRANSFER.md#4-a-finite-transfer-by-sampling-vertices-in-parts)

The representatives are a uniform sample without replacement. Each fixed induced pattern frequency converges in probability to that of $W$ by its expectation and the variance bound from overlapping tuples, $O_m(1/s+1/n)$ for pattern size $m$. Expansion changes this frequency by $O_m(1/s+s/n)$ from collisions and unequal part sizes. The graphon sampling theorem gives $J\to W$ in cut distance in probability. Any persistent excess of $\mathbb E Q^*(J)/n^4$ above $V_W$ would, by boundedness, yield a deterministic sequence converging to $W$ and exceeding its upper envelope. The marked compactness theorem rules this out. Since $0\le l^2-l(l-n+1)_+\le l(n-1)=O(n^3)$, combining with (1) proves (3). A labeled sampled graph need not be edit-close to the original labeled graph. Only their intrinsic target-size distances need to agree in the limit. [Fixed-limit transfer](asymptotic-rigidity/STRUCTURAL_LEMMAS.md) · [Definition and upper envelope of $V_W$](asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)

**Exact converse at the level of the envelope.** For this same $W$, [auxiliary witnesses](REVERSE_TRANSFER.md) turn arbitrary template suffixes into normal orders with free graphs tending to $W$. A single sequence attains $V_W$ for both normalized reward and normalized Betti persistence uniformly in the field. Thus (3) identifies the optimized limiting Betti value at each free-graph limit. In particular the maximizing free limits are exactly the maximizing prefix limits. The witnesses have vanishing vertex mass, so simply ignoring them in an individual order would not prove this converse.

## 4. The local consequence for Betti orders

Assume $\limsup D_n(H_f)\le d$. Apply (3) to a cut-convergent subsequence realizing the upper limit below, using compactness of graphons. The local theorem (including its zero-distance case) gives
$$
 \boxed{\limsup_{n\to\infty}
   \left\{P(\pi)/n^4+cD_n(H_f)^2+u_n^2\right\}\le B_* .}              \tag{4}
$$
For normal orders $u_n=0$. For arbitrary orders, (2) and weighted Cauchy–Schwarz allow the two penalties in (4) to be replaced by **either** of
$$
 \frac{c}{1+4c}D_n(G_h)^2,\qquad
 \frac{c}{4(1+c)}D_n(G_{h_*})^2.                                    \tag{5}
$$
In particular if $\liminf P/n^4\ge B_*-\epsilon$ on this local branch, $\limsup D_n(H_f)\le\sqrt{\epsilon/c}$. With $\epsilon=0$ both actual states in (2) have vanishing target edit. For near-global maximizers the score hypothesis follows from the biclique lower bound. Entry into the local branch still needs justification. These are limiting inequalities. In particular (4) does not make the sampling error negligible relative to a shrinking $D_n^2$ at every finite $n$.

**Finite scope.** For arbitrary $H_f$ at $D_n(H_f)\le d/4$ and $n\ge2/d$, the [finite sampling estimate](FINITE_SAMPLING.md) yields an explicit penalty $c(D_n(H_f)-8\eta)_+^2/49$, $\eta=\lceil\sqrt n\rceil/n$, an $O(n^{-1/2})$ error and an additional $\tfrac12\exp(-d^2/(8\eta))$. It applies even if the representative graph has no triangle-creating completion. The finite error can dominate the penalty. The asymptotic comparison (4) retains the full $c$.

For a stronger direct finite comparison, suppose $H_f$ is a complete blow-up with $r$ independent classes, $D_n(H_f)\le d/2$ and $n\ge 2\cdot10^{1000000}$. The direct finite bound is
$$
 \frac{P(\pi)+l(l-n+1)_+}{n^4}
 \le B_*-cD_n(H_f)^2+\frac3n+\frac{N n(4\lceil\sqrt n\rceil+r)}{n^4}.
$$
Here the prefix condition refers to the sorted graph, so (1) also covers an initially interleaved order. The last error is $O(n^{-1/2}+r/n)$, hence $O(n^{-1/2})$ for $r=O(\sqrt n)$. Equation (3) supplies the general asymptotic passage. [Finite transfer, Corollary 4](TRANSFER.md) · [Finite local bound](effective-local-radius/EFFECTIVE_LOCAL_RIGIDITY.md)

**If a specified initial $H$ is already close.** A useful direct check is that every triangle-free enlargement $J\supset H$ stays within $4D_n(H)$ of the target for all sufficiently large $n$. Fix a minimizing cut of masses $a=k/n$, $b=1-a$. Let $D$ be its missing cross mass in $H$. For each internal $J$-edge on the first side the two endpoint missing cross degrees in $H$ sum to at least $b$ in vertex-mass units. Sum over those edges, bounding each internal degree by $a$, to get internal mass at most $aD/b$. The other side gives $bD/a$. The remaining holes cost at most $D$, and $1+a/b+b/a<4$ as $a\to\alpha$. This applies to $J=H_f$. Thus $\limsup D_n(H)\le d/4$ suffices for the local **upper** (4). Its penalty still uses $H_f$. For instance one can omit a small positive fraction of the cross pairs of the target biclique, designate the rest, insert the omissions freely next, and continue optimally. The designated edit is bounded below by the missing density while the free graph is the entire target. Prefix reordering costs at most $N(n-1)$ in Betti sum. A strictly positive quadratic Betti loss in the designated edit would fail here.

## 5. What remains for the main workstream

Let $C_*=\lim M_n(\mathbb F)/n^4=\lim Q_n/n^4\ge B_*$, where $Q_n$ maximizes the designated score over all prefixes. The following are equivalent given the local theorem. Sequences may run along arbitrary increasing sizes and the coefficient field may vary. Equivalently one can fix any field throughout, since the reverse construction is simultaneous.

1. All sequences with $M_n(\mathbb F)-P=o(n^4)$ satisfy $\limsup D_n(H_f)\le d$.
2. Every such sequence satisfies $D_n(H_f)\to0$. The actual $G_{h_*}$ then also satisfies $D_n(G_{h_*})\to0$.
3. The far set has strict separation $\sup_{D_*(W)\ge d}V_W<B_*$ over triangle-free graphons.

**Entry implies convergence.** Apply (4) and the biclique lower construction.

**Strict separation implies entry.** From any violating subsequence extract a cut limit with distance at least $d$ and $V_W\ge B_*$ by the fixed-limit bound (3). This contradicts separation.

**Convergence implies strict separation.** First use (4) on maximizing orders to obtain $C_*=B_*$. If strict separation fails, compactness of the marked decorations and continuity of prescribed edit give a maximizing far law. By the [reverse theorem](REVERSE_TRANSFER.md) there are normal orders with free graphs tending to its prefix and Betti scores tending after normalization to $C_*$. They contradict assertion 2. This argument also works at distance exactly $d$.

**Independent check of this last implication.** Without auxiliary witnesses, the sampling direction of the upper-envelope theorem gives finite designated prefixes $H$ tending to this law's prefix and orders with $Q_H/n^4\to C_*$. Their Betti sums are near-optimal since $P\ge Q_H-N(n-1)$. If $j$ additional edges are free, sort while keeping $H$ first. This weakly increases its designated reward, and designating the full free graph adds at least $j(j+1)/2$ credits in that new block. Hence $Q_n-Q_H\ge j(j+1)/2$, so $j=o(n^2)$. The free graphs have the same positive limiting edit as $H$, contradicting (2) of the list. [Sorting and the extra-original budget](asymptotic-rigidity/STRUCTURAL_LEMMAS.md)

For the value $C_*=B_*$ alone the non-strict far upper suffices. For stability, an equivalent route is to show that every maximizing free limit has zero induced one-edge-triple density. The neighborhood-cut bound gives distance at most $3\sigma$ to some biclique. At $\sigma=0$ compactness of the split parameter identifies a biclique, and the unique maximizing split selects $\alpha_*$. Mere bipartiteness permits incomplete cross neighborhoods. The existing far-set reduction supplies a concrete interface. With $\sigma$ one sixth of the probability of exactly one edge on three independent vertices, it excludes $D_*\ge d$ and $\sigma\le d^3/768$ by a strict gap. A strict upper below $B_*$ for the remaining laws with $D_*\ge d$ and $\sigma>d^3/768$ would finish the stability step. The cited moment hierarchy also permits imposing the single closed constraint $\sigma\ge d^3/768$ for a sufficient certificate. This describes a target for an independent proof. Existence of a successful certificate has yet to be established. [Far-set reduction, Theorems 1–2](second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md) · [Moment hierarchy](global-structural-theory/UNRESTRICTED_PROOF_ARCHITECTURE.md)

## 6. Interface with the LXIV–LXVI estimates

Use whole vertex mass one and unordered pair mass. In those notes $a,b,e$ are the masses of the two independent ordinary sides and a chosen exceptional set $E$, $a+b+e=1$. Write $D_c$ for ordinary cross omissions and $H_E$ for original mass touching $E$. In the signed estimate, the **same** decomposition would have ordinary aspect $a/(1-e)$, $t=e/(1-e)$ and ordinary hole mass $D_c/(1-e)^2$. Its degree caps and residual margins must be checked before using that estimate. The final local theorem instead needs only triangle-freeness and actual target edit, and may choose another decomposition internally. [LXIV](../../lean/FlagPersistenceLean-LXIV/README-LXIV.md) · [LXV–LXVI](../../lean/FlagPersistenceLean-LXV-LXVI/README.md)

The following two tests put the coordinates in common units.

- Assign enough of $E$ to the side of mass $a$ to approach $\alpha$ as closely as possible, then move any outstanding mass. Counting every pair incident with $E$ gives $D_*\le D_c+e(1-e)+e^2/2+\operatorname{dist}(\alpha,[a,a+e])$. One may also exchange $a,b$. A right-hand side at most $d$ certifies entry. In particular, vanishing $e$, vanishing ordinary holes and convergence of the ordinary aspect to $\alpha$ suffice in the limit.
- For any target cut write $x$ for its smaller-side mass in $E$. Its target edge mass touching $E$ is $\alpha e+x(1-2\alpha-e)+x^2$, by subtracting its cross area on the complement. For $e\le1-2\alpha$ this gives $D_*\ge\alpha e-H_E$. The reported $e\in[.02999,.03001]$, $H_E=0$ box therefore has $D_*>.0129$. On the other hand declaring a subset of an optimal biclique exceptional allows positive $e$ at $D_*=0$. A balanced complete core with isolated exceptional mass tending to zero has $D_*\ge |(1-e)^2/4-\alpha(1-\alpha)|$ with a positive limit.

Thus the numerical boxes and the local radius cannot be spliced along the $e$ axis alone. The split curvature interval of radius $.001$ controls only the aspect. For instance the current marking proof imposes $D_*\le\tau^2/32$ even before the root projection, and the latter uses $(D+R)^{1/24}$ with a large loss of precision. Increasing the aspect interval leaves both tests in force. The far proof needs a uniform bound over every allowed decomposition or a rule producing a certified decomposition for each remaining graph.

The LXVI note reports separate boxes and quotes the earlier constant $.04535734976750359\ldots$. The [later global certificate on Junqi's branch](second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md#4-a-sharper-unrestricted-upper-bound) gives $C_*\le1/48+\pi/128-10823373/500000000000=.04535537919350359\ldots$. Neither numerical upper gives the strict separation in §5. The LXIV and LXV–LXVI directories at main commit 101a209 contain the reports only. Their cited DP sources and logs are absent there, so the box values are reported inputs for comparison and are unused in (1)–(5).
