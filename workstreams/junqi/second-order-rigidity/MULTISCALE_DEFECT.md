# A scale-dependent upper theorem with arbitrary exceptional edges

**PROVED — RESTRICTED CLASS, analytical; finite-asymptotic.** Let triangle-free graphs $H$ have a comparison cut with smaller side mass $a\to\alpha_*$, and let $D>0$ be the actual cross-omission count divided by $n^2$ in this cut. Suppose $D\downarrow0$. For each vertex let $d_v$ be the fraction of its opposite class missing at that vertex. Fix any
$$
             3/4<\theta<1,\qquad p=3-2\theta.
$$
Define $E=\{v:d_v>D^\theta\}$ and let $r=|E|/n$. If $r\le K D^p$ for a fixed finite $K$, then, throughout a sufficiently small neighborhood (possibly depending on $K,\theta$),
$$
 \frac{Q^*(H)}{n^4}\ \le\ B_*-10^{-4} D^p
                    -\frac1{20}(a-\alpha_*)^2+O(1/n).          \tag{M1}
$$
No hypothesis is made on the neighborhoods of the removed vertices or on edges between them. The comparison cut is an exhibited cut; a filtering algorithm need not find a maximum cut. $K$ may be any finite constant because the neutral first-order vertex contribution cancels. For example $\theta=4/5$ allows an unrestricted population of mass $O(D^{7/5})$ and gives a loss of order $D^{7/5}$ in the cross defect, even for binary holes with both endpoint supports macroscopic. Near the optimal proportion, the theorem yields $Q^*(H)/n^4\le B_*-D_{\alpha_*}(H)^2/10^5+O(1/n)$ on this class.

**Proof.** An internal original requires its endpoints to have disjoint original neighborhoods in the opposite side, since $H$ is triangle-free. Both endpoints cannot have $d_v\le D^\theta<1/2$. Thus deleting $E$ leaves a genuinely bipartite induced core $C$. Normalize to the core order $m=(1-r)n$, with side masses $a_C,b_C$ and cross-omission density $d$. Removing $r$ vertices in normalized units affects at most $r$ of cross-pair mass; consequently
$$
        (D-r)/(1-r)^2\le d\le D/(1-r)^2,
        \qquad |a_C-a|\le 2r
$$
for small $r$. The sides cannot cross in size near $\alpha_*$. Since $p>1$, $r=o(D)$ and $d/D\to1$. Relative missing degrees of retained vertices increase by at most a factor $1/(1-r/\min(a,1-a))$ in passing to the core. In particular their maximum $\kappa$ satisfies $\kappa\le2d^\theta$ for small $D$.

The earlier finite signed diffuse-core bound, with its uniform additive $O(1/m)$, has the following explicit useful weakening when $a_C\in[.42,.44]$ and $0<\kappa\le1/64$:
$$
 F(a_C)-q_m(C)\ \ge\ .002\,d^3/\kappa^2-
             3\kappa^2(1+\log(1/\kappa))-O(1/m).                \tag{M2}
$$
For clarity, write $h=a_C b_C$, $\mu=h^2/(a_C^2+b_C^2)$. In the signed bound the negative correction to the upper score is $h\mu\kappa z^3/6$ with $z=\min(1-6\kappa,d/(h\kappa))$. Since $d/(h\kappa)\le1$, $z\ge .9d/\kappa$. Here $h>.24$, $\mu>.1$. The positive error there is $h(a_C^2+b_C^2)\kappa^2[8+\log(1/(2\kappa))+6\sqrt{2\kappa}]$, which is at most the displayed error. This signed estimate holds for any arrangement of retained cross holes and any suffix. [Earlier nonuniform core inequality (4)](../exceptional-vertex-rigidity/HIGH_DEGREE_EXCEPTIONS.md)

The ratio $\kappa^4(1+\log(1/\kappa))/d^3$ tends to zero uniformly for $0<\kappa\le2d^\theta$, since the numerator is increasing there and $4\theta>3$. Hence (M2) gives at least $.001d^3/\kappa^2-O(1/m)\ge .00025d^p-O(1/m)$. Add the aspect loss $B_*-F(a_C)\ge(a_C-\alpha_*)^2/5$ locally. Apply the relative projection inequality (U1) to *all* rejected vertices once. The only possibly adverse tangent error is $r\,o(1)=o(D^p)$, and the normalizing polynomial term is nonnegative. Since $(a_C-\alpha_*)^2\ge(a-\alpha_*)^2/2-4r^2$, $u=m/n\to1$, and $u^4d^p/D^p\to1$, the constants in (M1) follow. For actual edit, every internal original hits $E$, so the exhibited cut costs at most $D+r$. Moving an additional $|a-\alpha_*|+1/n$ fraction of vertices gives the target split. For small parameters $D+r\le2D$ and $D^p\ge D^2$, hence the stated quadratic constant by Cauchy–Schwarz. The finite $O(1/n)$ is additive. [Uniform relative remainder](UNIFORM_REMAINDERS.md) · [Restricted curvature interval](../exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md)

The proof gives a computable diffuse-core radius through (M2), but uses a compactness tangent for the deleted vertices. It does not give an effective joint radius for general $K$. The two limits can also be taken in succession for continuum profiles, first approximating each fixed profile by finite instances. If a family is specified directly in terms of finite degree thresholds, (M1) applies directly to that family. Open/closed changes at threshold equalities in a graphon sampling argument can instead be handled by using two thresholds differing by a fixed factor; the proof uses only $\kappa=O(d^\theta)$.

## Summing levels and allowing an exceptional core wrapper

The same conclusion holds if there is a set of outliers of mass at most $K D^p$ such that every remaining vertex has relative cross deficiency at most $K_1D^\theta$, for any fixed $K_1$; the coefficient of $D^p$ then depends on $K_1$. One certificate of this population bound bins degrees by $[2^j D^\theta,2^{j+1}D^\theta]$. If the masses of the rejected bins are bounded by $K_j D^p$ with $\sum K_j\le K$, the whole union costs only $D^p o(1)$ after neutral cancellation. There is no minimum bin width or per-bin compactness error to sum. A Markov estimate from the total missing mass alone only gives $O(D^{1-\theta})$ vertices above threshold and cannot establish (M1).

A different useful input is a covered binary core with arbitrary zeroes in $X\times Y$ and additional supported fractional defects as in (N3). A single outlier population of size $O(D_{*}(C)^2)$, regardless of its own degree distribution and with any triangle-free adjacencies, preserves its actual-edit quadratic loss by (U1)–(U2). This also applies to a core governed by a stronger genuine loss $G(C)$ if the population has mass $O(G(C))$. In a graphon formulation, take a sequence with each fixed core and augmentation sampled jointly and pass to the graph-size limit first; the relative tangent proof is uniform as the sequence tends to the complete-core split. No uniform finite rate is thereby obtained for sampling an arbitrary fractional graphon. [Fractional mixtures](NEAR_CLONE_RIGIDITY.md) · [Finite versus graphon errors](UNIFORM_REMAINDERS.md)

## A diagonal test covered by the maximum-degree theorem

For an explicit binary test outside the hypotheses of (M1), take $j\to\infty$, split the fast side into $j$ equal bins, and put exceptional vertices of total mass $r=j^{-3}$ on the slow side in $j$ equal bins. Omit only the corresponding cross-bin rectangles; every other cross is original. Their total mass is $D=rb/j=bj^{-4}$. Missing row degrees are $b/j$ on the exceptions. Missing column degrees are $r/j$ everywhere on $B$. The exceptional mass is much larger than $D^{7/5}$, the maximum relative core deficiency is much larger than $D^{4/5}$, and the union of the deficient columns occupies the whole faster side. At the optimal whole-graph split, the maximum discrepancy degree is below one quarter for large $j$, so flipping any nonempty set of up to half the vertices strictly increases edit; the actual distance is exactly $D$. The individual first-order slow-row loss coefficient tends to zero like $j^{-3}$, so the unrestricted $o(r)$ error cannot pay it. Shared ranking increases the tangent loss for each *fixed* $j$ and may supply other bounds; a first-order estimate needs a uniform remainder to imply a signed result on this joint sequence. Both maximum degree defects nevertheless tend to zero. The [unrestricted maximum-degree theorem](MAXIMUM_MISSING_DEGREE.md) therefore proves $q\le F(a)-D^2/2$ for all sufficiently large $j$, even though its explicit threshold is very small. This example distinguishes the strength of that criterion from the diffuse threshold and the narrow-support criterion.

## A necessary concentration for any residual near-benchmark sequence

**PROVED — ANALYTICAL, finite-asymptotic.** Fix the optimal-size comparison cut and suppose its edit tends to zero. Let $E$ contain the rows on the smaller side missing more than $10^{-52}/2$ absolute vertex mass and the columns on the larger side missing more than $1/9$ absolute vertex mass. Thresholds here are in whole-graph units. Write $r=|E|/n$, $d$ for the retained cross-omission mass in core units, and $a_C$ for its smaller-side proportion. The selected population has $r\to0$ by the incidence bound $r\le (2\cdot10^{52}+9)D$. The retained core is bipartite since both endpoints of an internal original would miss, between them, the entire opposite side. After normalization it satisfies the [asymmetric maximum-degree caps](MAXIMUM_MISSING_DEGREE.md). For large members its aspect lies in the certified interval. Thus (U1), curvature, and that theorem give
$$
 B_*-q_n(H)\ge (1-r)^4\,[d^2/2+(a_C-\alpha_*)^2/5]
            +r(1-r)^3\bar L-r\,o(1)-O(1/n).                    \tag{M3}
$$
All rejected edges among these vertices and to the remaining two parts retain their original status.

In particular, if $r>0$ and $\bar L\ge\lambda>0$ eventually, the right side is at least $(d^2+(a_C-\alpha_*)^2)/10+\lambda r/4-O(1/n)$. Since $D_*(H)\le d+|a_C-\alpha_*|+r+O(1/n)$, this implies an actual-edit quadratic loss with coefficient $\min(1/30,\lambda/12)$. It allows all binary hole patterns in the retained core, with no assumption on endpoint support, and arbitrary triangle-free attachments from the high-defect population. At the other extreme (U1) already gives a signed quadratic loss when $r=O(d^2+(a_C-\alpha_*)^2)$, including a completely flat exceptional population.

Consequently a sequence approaching the benchmark with loss $o(D_*^2)$, size error $1/n=o(D_*^2)$ and genuine positive defect would, after passing to a subsequence, have to satisfy *both*
$$
 \frac{d^2+(a_C-\alpha_*)^2}{r}\longrightarrow0,
 \qquad \bar L\longrightarrow0.                             \tag{M4}
$$
Indeed a subsequence with the first ratio bounded below is covered by (U1), and one with the second bounded below is covered by (M3). If the retained core has zero aspect and omission loss, (M3) gives the second conclusion directly using $D_*^2=O(r^2+1/n^2)$. The case $r=0$ is covered by the maximum-degree theorem itself. Compactness of the zero set of the continuous one-root loss now forces the conditional proportion of rejected roots in each closed interval of genuinely lossy larger-side degrees to tend to zero. Conditions (M4) are necessary. To dispose of the remaining sequences one must control the $r\,o(1)$ term at the scale of the actual loss, or use an independent signed comparison.
