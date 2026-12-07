# The all-fields problem and a finite-certificate criterion for rigidity

Let $Q_n=\max_H Q^*(H)$ over every triangle-free designated prefix on $n$ vertices. Let $M_n(\mathbb F)$ maximize $\sum_i\dim H_1(X(G_i);\mathbb F)$ over orders of all $\binom n2$ edges. The scores have a common unrestricted limit after division by $n^4$. The audited bounds in this branch give
$$
 0.0437272942214410\ \le B_*\ \le C_*\ \le
 \frac1{48}+\frac{\pi}{128}-\frac{4919043}{250000000000}
 =0.04535734976750359\ldots .
$$
The left decimal is an outward rational endpoint. The right upper bound is an exact expression proved by a rational certificate and an analytic integral. [Lower construction](../BIPARTITE_OPTIMUM.md) · [Upper certificate](GLOBAL_CERTIFICATE_AUDIT.md)

## I and III. Vanishing edit defect and the limiting split

Take **any** cut and write $x$ for its smaller side fraction, $i,d$ for its internal original and missing cross pair counts divided by $n^2$. The finite uniform inequality
$$
 Q^*(H)/n^4\le F(x)+i/2+10d^{4/5}+O(1/n)
$$
holds for all triangle-free $H$ and every suffix. Its proof removes internal originals at a controlled loss, compares the activated rectangles on the two sides to clique growth after shifting the first $O(d^{4/5}n^2)$ internal slots, and bounds the remaining rectangle discrepancy. There is a corresponding lower comparison with error $O_\eta(d+1/n)$ for splits in $[\eta,1/2]$. Thus if the minimum edit density vanishes, the score is at most $B_*+o(1)$. If it is also at least $B_*-o(1)$, every such approximating cut has $x\to\alpha_*$, by $B_*-F(x)\ge c(x-\alpha_*)^2$. Conversely vanishing edit density on cuts with $x\to\alpha_*$ gives convergence to $B_*$. The exact relocation and integrality theorems describe these minimizing cuts even for sequences whose edit distance fails to vanish. [Uniform estimates and full proofs](../asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md) · [Structure of minimizing cuts](MINIMUM_EDIT_STRUCTURE.md)

## II. A necessary and sufficient certificate target for positive defect

For a triangle-free prefix graphon $W$, set $\sigma(W)=\Pr(\text{exactly one original on a random triple})/6$. This is a continuous finite-pattern density. On a finite graph, if $\Sigma$ counts unordered one-edge triples, the with-replacement graphon statistic is $\Sigma/n^3+O(1/n)$ (repeated endpoints can affect only $O(n^2)$ triples). Normalized edit distance $b$ to the nearest biclique satisfies
$$
 \Sigma/n^3\le b\le3\Sigma/n^3.
$$
Indeed an edit affects at most $n$ triples and bicliques have none. For the reverse inequality the cost of the cut around the neighborhood of $v$ counts exactly the one-edge triples containing $v$; average over all roots. Thus a fixed positive lower bound on $\sigma$ is equivalent, up to absolute factors, to macroscopic edit defect. For $s>0$ put
$$
 C(s)=\max_{\sigma(W)\ge s} V_W
$$
on the compact set of feasible marked laws, with maximum $-\infty$ if empty. The proposed qualitative rigidity is equivalent to $C(s)<B_*$ for every $s>0$. In one direction compactness turns absence of a benchmark-reaching law on this closed set into a strict gap. In the other, vertex sampling produces finite orders with convergent triple density and at least the marked score. Combined with regime I this criterion implies both the value and the optimizer characterization.

**Theorem H1 (matching moments for the defect hierarchy).** In D3 take $k\ge6$. Add a parameter $z\in[6s,1]$ and the constraints
$$
 \Pr(T_{123})=z,\qquad \Pr(T_{123}\cap T_{456})=z^2,             \tag{H1}
$$
where $T_{ijk}$ means exactly one original on that triple. Write $U_{m,k}(s)$ for the maximum of (4) over these finite probability vectors, $z$, and $\tau\in[0,1/2]$. Then
$$
 C(s)\le U_{m,k}(s)+\frac1{16m},\qquad
 \lim_{m\to\infty}\lim_{k\to\infty} U_{m,k}(s)= C(s).
$$
In particular a strict fixed-defect gap holds **if and only if** some finite $m,k$ satisfy $U_{m,k}(s)+1/(16m)<B_*$. For rational $s$ such a strict inequality admits a finite rational threshold below $B_*$, and its comparison with the finite problem is decidable by real quantifier elimination. This is an existence and convergence theorem for certificates. The cases for arbitrary positive $s$ are open.

**Proof.** Sampling any feasible marked order gives the upper comparison even for a fractional prefix $W$. To see the rank reduction directly in that case, raise any original credited death below the prefix threshold to that threshold. Every triple containing an original also contains a suffix, so this is feasible. Rank the conditional original deaths, randomizing ties with an independent pair mark. Give a suffix of birth $b$ the conditional original death distribution evaluated at $b$. Both triangle rules follow from the credited inequalities, since a suffix is always later than every original. Independent disjoint pairs give exactly the original suffix reward before rounding, as in D1. Originality marks are unaltered. Rounding gives the stated error, and dissociation gives (H1).

At fixed $m,s$, finite maxima exist whenever feasible. Restricting a larger sample shows monotonicity in $k$. If infinitely many levels are feasible, take a diagonal subsequence of maximizing finite restrictions, $z$ and $\tau$. This produces an infinite consistent exchangeable law and limiting parameters. In its dissociated components the conditional one-edge-triple frequency has first and second moments $z,z^2$, hence is $z$ almost surely. The original-bin frequencies likewise equal $\tau/m$ almost surely by (3) of D3. Each component satisfies the triangle rules. Equation (4) is affine in the remaining frequencies, so a component with score at least the limiting objective exists. Its sampled orders credit this objective and converge to its prefix graphon with $\sigma=z/6\ge s$. Thus $\lim_k U_{m,k}(s)\le C(s)$. Together with the upper comparison this proves convergence in $m$. If the compact feasible infinite set is empty, some finite level must be empty by the same subsequence argument for each fixed palette. Finally a positive gap allows first $m$ and then $k$ large enough for the strict test. The constraints are polynomials of degree at most two in finitely many probabilities and parameters, with rational coefficients for rational $s$. Comparison to $B_*$ can use successively finer rational enclosures and a strictly separating rational threshold. ∎ [Death-rank representation and LP](ORDERED_GRAPHON_THEORY.md) · [Triple-count identities and compact slope criterion](../asymptotic-rigidity/STRUCTURAL_LEMMAS.md)

**A uniform finite converse with slack in the defect.** Write $a_j=(k)_j/k^j$. If $0<\eta<s$, $k\eta^2>1$, then
$$
 a_4 U_{m,k}(s)\ \le\ C(s-\eta)+\frac{1}{4k\eta^2}.           \tag{H2}
$$
Take any feasible finite mixture and let $\widehat z$ be the one-edge frequency of a uniformly random injective triple in the chosen finite colored graph. Its mean is $z$. To bound its second moment, sample two independent injective triples conditional on the graph. They overlap with probability at most $9/k$, and conditional on being disjoint their joint one-edge probability in the mixture is $z^2$ by (H1). Thus $\operatorname{Var}\widehat z\le9/k$. In the equal blow-up of this graph the triple defect is exactly $a_3\widehat z/6$, since a triple with two identical types has zero or two originals. Since $1-a_3\le3/k$, the defect is at least $s-\eta$ whenever $\widehat z\ge z-3\eta$. Chebyshev gives failure probability at most $1/(k\eta^2)<1$. The expected constructed score is at least $a_4$ times (4) by the disjoint-pair proof in D3. Good samples have score at most $C(s-\eta)$ and all samples have score at most $1/4$ by counting all pairs of edges. This proves (H2). In particular a high finite relaxation value can be realized at almost the same structural defect with explicit uniform error. [Rational LP generator and dual verifier](finite_rank_lp.py)

**Which laws remain?** A failure of the conjunction of value and rigidity forces a deterministic indicator prefix attaining $C_*\ge B_*$ with $\sigma>0$. Indeed if $C_*>B_*$ every global maximizer is binary by purification, and $\sigma=0$ would force biclique approximation and value at most $B_*$. If $C_*=B_*$ a positive-defect benchmark-reaching law would itself maximize. In either event its degree function is nonconstant by the regular-limit exclusion. It passes the root variation and independent-class tests, and its weights escape each applicable strict template cell. Where it is a complete positive support blow-up, all internal suffix orders still have to be covered. No finite bound on the number of types in an exact maximizer follows from score-controlled compression. [Degree obstruction](QUALITATIVE_RIGIDITY.md) · [Cloning](SYMMETRIZATION.md) · [Template certificates](WEIGHTED_TEMPLATE_THEOREMS.md)

## IV. Uniform homological transfer

For $N=\binom n2$ and *every* field,
$$
 Q_n-N(n-1)\le M_n(\mathbb F)\le Q_n+4Nn\lceil\sqrt n\rceil .
$$
The lower estimate uses the independent coordinates of triangle-free edges in the edge chain space; the upper uses normal-order sorting and resampling one representative per part before comparing expanded lifetime. Division by $n^4$ gives a uniform $O(n^{-1/2})$ comparison. It also permits a field varying with $n$. Thus H1 for every positive rational $s$, together with regimes I and III, would give the desired value for all fields. For the **value alone** it suffices to prove the upper bound $V_S\le B_*$ for every binary triangle-free support $S$; equality classification is extra.

For structural conclusions about homological optimizers use the stronger fixed-cut-limit transfer. Sort freely inserted edges to the beginning; their graph is unchanged by this sorting. For a convergent sequence of these free graphs with limit $W$, resampling and compactness give $\limsup P(\pi_n)/n^4\le V_W$. For $o(n^4)$-near-maximizing orders, the actual stage at the size of the free graph differs from it by $o(n^2)$ pairs by the inversion estimate. This transfers the necessary nonconstant-degree conclusion now, and would transfer biclique rigidity if regime II were completed. A same-order upper comparison between homological and designated-prefix lifetime for arbitrary fixed prefixes is unnecessary and can fail at leading order. [Uniform transfer theorem](../TRANSFER.md) · [Fixed-limit transfer and inversion bound](../asymptotic-rigidity/STRUCTURAL_LEMMAS.md)
