# Certificates for arbitrary weighted triangle-free templates

Let $T=(I,H)$ be a finite triangle-free graph. For $w_i\ge 0$, $\sum w_i=1$, replace type $i$ by an independent set of $w_i n+o(n)$ vertices, and install **all** pairs of every type in $H$ as the prefix. Throughout, “type” refers to the template vertex of a blown-up vertex or to the unordered template pair of an edge. An original edge is live just after an insertion if it is present and lies in no triangle. Write $V_T(w)$ for the limiting maximum of the sum of live original edges divided by $n^4$. A precedence $a\prec b$ means that every suffix edge of unordered type $a$ must precede every suffix edge of type $b$. A loop type $ii$ means the internal pairs of class $i$. All other interleavings are allowed. Zero-weight types are deleted when evaluating a face. On a face with precedence, this convention concerns identically absent types. A vanishing but nonempty intermediate type can still enforce a transitive precedence.

The rational intervals below concern the leading coefficient. The stratified approximation proves that $V_T(w)$ exists on every fixed support. The bounds hold for all suffix orders in this model. Section 6 specifies their homological quantifiers.

## 1. A convergent, finite rational hierarchy

Choose integers $k_i\ge1$ slots in each positive type, of masses $u_s=w_i/k_i$. Use at least two slots in each type whose loop appears in a precedence. Form the unlooped slot graph with every original slot pair of type $H$. For an order through this graph define $D$ by counting pairs of **disjoint** slot edges $e,f$ for which $e$ is original, precedes $f$, and survives just after $f$, with weight $\prod_{s\in e\cup f}u_s$. Let $D^\star$ be its maximum over the allowed slot orders. In the four independent draws below, a pair “is original” if its endpoint types are adjacent in $H$.

**Theorem 1.** Put
$$
 \epsilon=\tfrac18\Pr[\text{some slot repeats and either pair }12,34\text{ is original}].
$$
Then
$$
 D^\star\le V_T(w)\le D^\star+\epsilon,\qquad
 \epsilon\le\tfrac34\sum_i w_i^2/k_i .
$$
In particular, using $k$ slots per type gives width at most $3/(4k)$, uniformly in $T,w$. The enumeration cost grows exponentially in the number of missing slot pairs.

*Proof.* For the lower bound, blow each slot up to $u_s n+o(n)$ vertices. Insert all original pairs first, respecting the slot order, and insert each distinct suffix slot pair as a full block. In the absence of within-slot pairs a triangle projects to a triangle in the slot graph. Throughout the block for $f$, each counted copy of a disjoint $e$ is therefore present and live. Append within-slot pairs after all blocks. If a precedence involves an internal **type**, insert each within-slot clique immediately after the first block joining that slot to a sibling of its own type. All original edges incident to that slot then have witnesses in the sibling. Earlier inclusion of the clique cannot affect any other original edge, or invalidate a credited pair. Each extra clique immediately follows a block of the same type, so it occurs after every prerequisite type and before every dependent type. Prefix and suffix block sizes converge to the asserted products, and rounding contributes $o(n^4)$.

For the upper bound partition every type as equally as possible among its slots. Choose one uniform representative independently from each slot and restrict the order. Every previously successful pair on four distinct slots remains successful when its four endpoints are chosen, since restriction can only remove witnesses. Weight by the product of the four slot sizes to cancel the sampling probability. The expected contribution bounds the original four-slot part from above by $(D^\star+o(1))n^4$. Remaining pairs on fewer than four actual vertices contribute $O(n^3)$. For four distinct vertices with a slot repetition, at most one chronology of the two unordered edges is successful, and at least one edge must be original. Each unordered pairing has eight ordered endpoint descriptions. Its normalized count is therefore at most $\epsilon+o(1)$. A union bound on the six possible equalities gives the displayed error estimate. These inequalities bound the liminf and limsup along *every* sequence of integer roundings with the prescribed positive masses. Taking $k\to\infty$ proves existence. ∎

**Exact recurrence.** All disjoint pairs of original slot edges contribute their product exactly once during the prefix. Let $P$ be this sum and $L(S)$ the original slot edges live after installing precisely the suffix set $S$. Initialize $d(\varnothing)=P$ and use
$$
 d(S)=\max_{f\in S}\left(d(S\setminus\{f\})+u_f\sum_{e\in L(S),\ e\cap f=\varnothing}u_e\right),
 \qquad u_{ij}=u_i u_j .
$$
Only predecessors that are attainable and contain all required predecessors of $f$ enter. An unreachable state has value $-\infty$. The recurrence decomposes each attainable order at its last insertion and exhausts them all. For the full set it returns $D^\star$. The script evaluates the collision probability by inclusion-exclusion on eligibility of the two marked pairs. The check suite independently enumerates all suffix orders and all ordered quadruples on small graphs. Phase XII used a multinomial sampling approximation for $C_5$. Here stratification removes fluctuations of the empirical type weights. [Phase XII](../../../phases/persistence_phase12/README.md)

## 2. Per-stage representative capacity

Write $h=\sum_{ab\in H}w_aw_b$. At a suffix checkpoint choose one independent representative per type. Mark a nonloop suffix pair when its representatives are adjacent. Mark loop $aa$ when the representative of $a$ is incident to a present internal edge. In this finite looped state, a marked original pair is called live if no third representative witnesses it and neither endpoint loop is marked. Let $Y$ be its summed live-original mass and $X$ the summed installed suffix mass, weighting cross types by $2w_aw_b$ and loops by $w_a^2$.

**Lemma 2.** For an inserted suffix mass $j$ and actual live-original mass $\ell$, one has $2j\le\mathbb E X+o(1)$ and $\ell\le\mathbb E Y+o(1)$.

*Proof.* Between distinct types, sampling is unbiased. If fraction $t$ of one class is incident to internal edges, its internal density is at most $w_a^2t^2/2+o(1)\le w_a^2t/2+o(1)$. A marked loop at an original endpoint yields a genuine witness since the original cross type is complete. All distinct-type witnesses are genuine. Sampling conditional on the two endpoints therefore overcounts possible survivors. ∎

For each protected subset $P\subseteq H$, put $Y_P=\sum_{ab\in P}w_aw_b$. For an original $ab\in P$ and candidate witnessing type $z$, prohibit simultaneous installation of its missing types among $az,bz$. For $z=a,b$ this forbids the corresponding single loop. Triangle-freeness implies that each prohibition has one or two entries. After deleting the forbidden singletons, the remaining constraints form an ordinary conflict graph. Let $X_P$ be its maximum weight independent-set mass with the preceding weights.

**Theorem 3.** Take the upper concave hull of $(0,h)$ and all $(X_P,Y_P)$. Denote its piecewise linear ordinate by $g$. Then
$$
 V_T(w)\le h^2/2+\tfrac12\int_0^{1-2h} g(x)\,dx .
$$
*Proof.* A marked state whose live set is $P$ is an independent set of the protected conflict graph, so $X\le X_P$ and $Y=Y_P$. The hull starts at the largest ordinate $h$ and ends at $1-2h$ for $P=\varnothing$. It is nonincreasing. Thus $Y\le g(X)$. Concavity and Lemma 2 give $\ell\le g(2j)+o(1)$. Prefix area is $h^2/2$, irrespective of its internal ordering. Integration proves the bound. The code exhausts protected subsets and the two branches on inclusion of an independent-set vertex. This relaxes inter-stage transitions and works under every precedence restriction. ∎

## 3. Entire parameter cells and boundary faces

On the simplex without precedences $V_T$ is continuous, including faces. Here is a quantitative version useful for rational box covers. For subprobability vectors $x$ use the unnormalized degree-four convention and put
$$
 A(x)=4h(x)(\sum_i x_i)^2-4h(x)^2,\qquad h(x)=\sum_{ab\in H}x_ax_b .
$$
For $w,v$ in the simplex and their coordinatewise minimum $m$,
$$
 V_T(v)\le V_T(w)+(A(v)-A(m))/8
          \le V_T(w)+[1-(1-\|w-v\|_{\rm TV})^4]/8 .
$$
Indeed, delete down to common masses $m$. Retained success survives deletion, while discarded distinct eligible quartets have mass at most $(A(v)-A(m))/8$ by the eight orientations. Extend from $m$ to $w$ by adding all extra original edges in the prefix and placing extra suffix edges last. A new vertex with only its original incident edges cannot witness a triangle covering an old original pair because $T$ is triangle-free. Thus $V_T(m)\le V_T(w)$. Non-disjoint actual endpoint contributions vanish after normalization. Exchanging $v,w$ proves continuity. In particular all simplex maxima exist. The same argument gives the lower bound by copying an optimal order on any face.

A sharper bound uses positive *relative* weights. Take a positive normalized reference $b$ and a cell with
$$
 \frac{\max_i w_i/b_i}{\min_i w_i/b_i}\le R .
$$
Write $\psi(z)=R^2z/(1-z+R^2z)$. Given the protected rows from Section 2 at $b$, take the upper concave hull $f$ of the origin-side point $(0,1)$ and **all** transformed rows
$$
 \left(\psi(X_P/(1-2h(b))),\;\psi(Y_P/h(b))\right).
$$
When $h(b)=0$, the entire face has zero score.

**Theorem 4.** For $h=h(w)$ and $t\ge h$, every actual limiting survival density is at most $h f((t-h)/(1/2-h))$. In computing an overall upper bound, $h$ may be replaced by any common density cap $\bar h\le1/4$, with the prefix bound $t$ up to $\bar h$.

*Proof.* Relative pair weights change by at most a factor $R^2$ between most- and least-amplified pairs. A subset of fractional mass $z$ within any fixed universe can increase to fraction at most $\psi(z)$, by bounding its odds relative to its complement. Apply this separately to original pairs and to ordered missing pairs, including loop mass. Each independent set admissible for $P$ at $w$ was admissible at $b$; consequently the inequality applies also to the optimum $X_P$. The normalized sampled hull argument of Theorem 3 gives the claim. For fixed $t\ge h$ the normalized suffix fraction $(t-h)/(1/2-h)$ decreases as $h$ increases. As $f$ is nonincreasing and nonnegative, the late bound increases. Where the larger prefix is used it bounds the old one by $t$. ∎

For the density cap, rescale $w_i\propto b_i y_i, 1\le y_i\le R$. Expand $c(\sum b_i y_i)^2-\sum_{ab\in H}b_ab_b y_a y_b$ in the product Bernstein basis of coordinate degrees two. At index $j_i=0,1,2$ set $y_i=1,(1+R)/2,R$, respectively. The coefficient equals the polynomial at these $y$ minus $c(R-1)^2\sum_{i:j_i=1}b_i^2/4$: the middle Bernstein coefficient of the square of one coordinate is $R$, while affine factors evaluate at their midpoint. All basis functions are nonnegative and all resulting denominator coefficients are positive. The largest of the $3^{|I|}$ numerator-to-denominator ratios gives a valid $c$. Weighted Mantel gives the additional cap $1/4$, by applying finite Mantel to blow-ups.

We intersect this decreasing late bound pointwise with the static nontriangular-edge envelope $E$. For $t>1/4$, write $t=(v^4-v^2+2v)/(2(1+v^2)^2)$, $v>1$. Then $E(t)=v/(1+v^2)^2$. The first expression increases from $1/4$ to $1/2$, and the second decreases to zero. This parameterization and its derivation from the published static theorem are recorded in [the global audit](GLOBAL_CERTIFICATE_AUDIT.md) and [Phase VI, §3](../../../phases/persistence_phase6/README.md). The code uses left rectangle sums after $h$, splitting at $1/4$. It lower-rounds $v$ to a multiple of $1/64$ and upper-rounds each cell area to a multiple of $10^{-14}$. The prefix integral remains exact.

The optional projective box cover accepts independent rational intervals $[l_i,r_i]$ before normalization. For center $b=(l+r)/2$ and $S=\sum b_i$, every normalized member is within total variation $\sum(r_i-l_i)/(2S)$ of $b/S$, by the triangle inequality and $|\sum x_i-S|\le\|x-b\|_1$. An all-zero vector is outside the normalized domain. Use the TV bound at every node and the ratio bound when all active lower endpoints are positive. Split the widest interval at its midpoint. The two children cover the entire parent, and the maximum of their certificates bounds it. A depth limit retains any inconclusive leaves explicitly.

## 4. Constructive lower certificates

For a scheduling state let $s$ be the mass of original pairs surviving *after* a proposed next whole suffix block. For a cross block $ij$, all original blocks killed by this transition are incident to exactly one of $i,j$. Split their masses into $d_i,d_j$. At any partial installation, an original destined to die at endpoint $i$ dies exactly when its vertex there first participates in the block. The necessary third-type incidence is already complete. No original surviving the completed block can die earlier.

Let $x,y$ be the activated fractions in $i,j$ after a fraction $u$ of the block has been inserted. Then $u\le xy$ and the live mass is $s+d_i+d_j-d_ix-d_jy$. Assume $0<d_i\le d_j$. Minimization of the loss at fixed $u$ gives
$$
 x=\min(1,\sqrt{d_ju/d_i}),\qquad y=u/x .
$$
These coordinates are monotone in $u$, so nested rectangles attain the pointwise bound. For finite classes, activate rows or columns in order of the continuum thresholds and fill the resulting rectangle after each addition. Rounding each coordinate costs at most one row or column, and simultaneous thresholds can be ordered arbitrarily. The normalized Riemann sums converge, since class sizes tend to infinity on fixed positive support. Integrating up to $u=d_i/d_j$ and thereafter gives the cross-block gain
$$
 w_iw_j\left(s+\tfrac12\max(d_i,d_j)+
          \tfrac{\min(d_i,d_j)^2}{6\max(d_i,d_j)}\right).
$$
When exactly one death mass vanishes, activate the zero-cost side first and saturate each row from the costly side in turn. The correction is zero when both masses vanish. In a loop block within $i$, any positive fraction $u$ of edges needs at least $\sqrt u+o(1)$ of the class activated. Growing a clique attains that minimum, giving gain $(w_i^2/2)(s+d_i/3)$. All gains depend only on the set of completed blocks. Maximizing the sum by subset DP therefore returns the exact optimum among orders that complete one type before starting another. With many blocks the supplied greedy order still gives an exact rational attainable lower bound. The full type order is included. [Cross-block optimization in Phase XCII](../../../phases/persistence_phase92/README.md)

## 5. Certificates and the unclassified weights

For each ordinary graph with at least one edge the closed-simplex supremum is at least $B_*$. Put the optimal biclique proportions on its two endpoints. The same lower bound on the supremum over strictly positive weights follows by continuity. A strict upper bound below $B_*$ on a full simplex is therefore impossible for every nonempty template. For a complete bipartite support the objective depends only on the sums of the type weights on its two sides, since the resulting graph is the corresponding complete bipartite graph. Its maximum over weights is exactly $B_*$, and its positive optimizers have the certified split up to swapping sides. An edgeless support has $V_T=0$. An arbitrary zero-weight face reduces exactly to its positive induced support. The same statements apply after merging types with identical open neighborhoods, since their union induces the very same blow-up. [Restricted biclique theorem](../BIPARTITE_OPTIMUM.md)

The following strict upper bounds hold for **every** positive normalized weight in the indicated full-dimensional cells, with unrestricted suffix order. Here $R$ bounds the maximum-to-minimum ratio of $w_i/b_i$, and $b$ is specified up to scale. Every entry is strictly below the rational benchmark $0.0437272<B_*$. Cycle and path vertices follow their usual linear order starting at zero.

| Template | Reference $b$ | $R$ | Rational upper bound |
|---|---|---:|---:|
| $P_5$ | equal | $2$ | $869129689611/20000000000000$ |
| $C_5$ | equal | $3/2$ | $359807162044639187/8236900000000000000$ |
| $C_7$ | equal | $6$ | $1330165487559688557/30580900000000000000$ |
| $P_7$ | $(1,3,2,4,3,2,1)$ | $5/4$ | $28613379058540456461/709956025000000000000$ |
| $C_8$ | $(3,2,4,1,2,3,4,2)$ | $6/5$ | $2331072729711153679/65065528125000000000$ |
| Eight-cycle with opposite pairs | $(2,1,2,1,2,1,2,1)$ | $11/10$ | $471109133075249977/11544012500000000000$ |

The independent edge-labelled catalogue covers all connected triangle-free templates on at most six vertices. To pass from $n$ to $n+1$, attach one vertex to every nonempty independent subset of the previous graph and minimize the sorted edge list over all permutations. Every connected graph of order at least two has a vertex whose deletion keeps it connected (take a leaf of a spanning tree); its neighbors are independent by triangle-freeness. Thus induction proves completeness. The numbers for orders one through six are $1,1,1,3,6,19$. For the equal reference and $R=6/5$, the respective numbers with certified strict upper bounds below the benchmark are $1,0,0,1,4,13$. This count includes the singleton of zero value. The ledger stores bounds per graph and classifies every nonempty support mask as edgeless, a spanning biclique, or unresolved by the face test. A biclique face classification gives its supremum over all weights supported there. Some boundary supports have a biclique component and isolates, for which the biclique shortcut does not apply. Entries marked open can admit subregions excluded by other tests.

For $P_5,C_5,C_7$, the interval between the biclique lower bound and the global upper bound on their full simplex maximum remains open here. The ratio certificates exclude a whole range of non-biclique configurations from attaining the benchmark. They do not force every maximizing sequence to approach a biclique. No weighted template in these computations has a certified lower bound exceeding $B_*$. The adaptive example excludes the entire $P_5$ projective box $[2,3]\times[2,3]\times[1,2]\times[2,3]\times[1,3]$, splitting its last coordinate at $2$.

## 6. Interpretation over arbitrary coefficient fields

Let $P$ denote integrated first Betti number. For **any** order through the designated prefix, $\beta_1$ at each stage is at least its number of live original edges minus $n-1$, since these nontriangular edges have zero coordinates on all triangle boundaries. Thus every realized lower score here also lower-bounds the asymptotic attainable actual persistence. For a **normal** order (each suffix insertion already has a common neighbor), the partition theorem bounds the Betti sum using sampled disjoint successes, with error $Nn(K+3b)$ for $K$ parts of maximum size $b$ and $N=\binom n2$. This estimate is field independent. On the stratified partition of Theorem 1, the sampled order obeys all inherited precedences. Its weighted disjoint score is at most $D^\star+o(1)$ in normalized units. The proof of the partition theorem bounds the Betti sum directly by that sampled score plus the displayed error. Choosing increasingly many slots after taking the large-$n$ limit gives $P/n^4\le V_T(w)+o(1)$ for normal restricted orders. Indeed the error divided by $n^4$ tends to at most $(3/2)\max_i w_i/k_i$ for fixed $k_i$ and then vanishes; Theorem 1 gives $D^\star\le V_T(w)$. [Partition proof, equations (5)–(8)](../TRANSFER.md)

For saturated triangle-free prefixes all suffixes are normal. Saturation of dense fixed classes means every absent nonloop type has a common neighboring original type and each positive type has an original neighbor. In this case the hierarchy and all class-specific bounds apply directly to the asymptotic optimum of actual persistence. The script also tests whether its concrete lower block order has a prior full common-neighbor type for each block. When this test succeeds, that lower bound is available specifically for normal orders. If a template admits a free insertion after the designated prefix, unrestricted homological continuation can create new bars. For that quantity the script returns the field-independent **global** static upper bound unless saturation applies. Its proof sorts an unrestricted global optimizer into normal form, bounds global persistence by global lifetime to leading order, and integrates $t$ on $[0,1/4]$ and the published envelope thereafter. The documentation and machine labels distinguish this from the sharper designated-original upper bound. In particular the $C_5$ and eight-vertex Möbius ladder examples are saturated; $P_5$ and $C_7$ are not. [Normalization and global transfer](../TRANSFER.md)

## Reproduction

Run from this directory with Python 3.10 or later.

~~~sh
PYTHONDONTWRITEBYTECODE=1 python verify_weighted_templates.py
python weighted_templates.py input.json
python weighted_templates.py input.json --check saved-answer.json
~~~

The first command regenerates the catalogue in memory, checks the saved rational results and verifies small conflict-graph capacities, finite DP scores and collision masses by direct enumeration. The JSON input may be one case or a list. Specify vertex weights as integers or rational strings, and give unordered edges as zero-based index pairs. The optional original list selects the blocks initially installed and scored, defaulting to all supplied edges. Other permitted keys are shown in the worked inputs. A precedence is a pair of suffix types, for example the two pairs in the ordered $P_3$ case. For stratified enumeration use a positive slot count or a count per class and adjust the explicit subset-state size limit if desired. The upper bound fields for the reference vector, relative-weight cell, and projective box concern different domains. A false “strictly below target” marker records an unresolved box. All computations use integer arithmetic and rational fractions. [Solver](weighted_templates.py) · [Independent checks](verify_weighted_templates.py) · [Instances, certificates and face ledger](weighted_template_certificates.json)
