# Local sign, a necessary concentration theorem, and the remaining comparison

**PROVED — RESTRICTED CLASS.** For every optimal-aspect bipartite prefix with arbitrary binary cross holes on an $s$ by $e$ patch, $s\le1/8$, $e\le10^{-15}$, all suffixes have score at most $B_*-D_*^2/2$. The exact value is lower by the decreasing-degree integral in (T). The planted cut is uniquely nearest, so here $D_*$ really is the planted missing mass. The four-class conclusion uses both sides' internal graphs, partial fills, and the actual insertion clock. The formal algebra verifies parts of the charge calculation. [Exact proof and explicit widths](RECTANGLE_INTERLEAVING.md) · [Independent proof on the narrower $10^{-22}$ range](UNIFORM_LOCAL_RIGIDITY.md)

A second theorem covers defect *without* a small support. For cuts in the certified aspect interval with maximum row and column omissions as in (M), $q\le B_*-.1D_*^2$ with finite $O(1/n)$ uniformly. The two maximum-degree bounds hold eventually along every family with both maxima tending to zero, independently of how slowly they shrink or how small the total missing mass becomes. Thus all genuinely defective near-perfect configurations of this kind are strictly excluded at each fixed small positive edit. [Proof](MAXIMUM_MISSING_DEGREE.md)

**PROVED — ANALYTICAL.** Every sequence violating a universal quadratic local bound can be tested on the marked-core decomposition in (M3). In particular any sequence with $D_{*,j}\downarrow0$ and $q_j\ge B_*$ must satisfy, in the notation of that decomposition,
$$
 r_j>0,\qquad (d_{C,j}^2+(a_{C,j}-\alpha_*)^2)/r_j\to0,
 \qquad \overline L_j\to0 .
$$
Indeed a subsequence violating one of these conditions has a signed quadratic deficit by the quantitative alternatives of (M3); in the first case use (M) directly. This is a restriction on an arbitrary near-biclique prefix, including nonbipartite ones. The canonical marked set is defined from its actual cut and missing degrees. [Quantifiers, finite errors and proof](MULTISCALE_DEFECT.md)

**OPEN.** For an unrestricted prefix define the normalized relative gain
$$
 Z=q(H)-(1-r)^4q(C)-4B_*r(1-r)^3 .
$$
Here $q(C)$ is the core optimum in core units. Exactly,
$$
 B_*-q(H)=(1-r)^4[B_*-q(C)]
           + B_*(6r^2-8r^3+3r^4)-Z .
$$
A remaining sufficient inequality on the displayed residual sequences is a uniform upper on $Z$ by the first two terms on the right minus $cD_*^2$, with $c>0$ (or minus a positive modulus of $D_*$ for qualitative exclusion). The centered theorem gives only $Z\le-r(1-r)^3\overline L+o(r)$. Core reoptimization on the *imperfect* core and original internal edges both enter that error. Evaluating the exact-core Hessian and appending an uncontrolled $o(r)$ does not close this inequality. An affirmative result here together with the compact macroscopic separation would settle unrestricted rigidity; the present upper on $C_*$ is recorded separately. [Obstructions](OPEN_OBSTRUCTIONS.md) · [Global bound](GLOBAL_EXCLUSION_BRIDGE.md)

**Uniform single-rectangle corollary.** On the entire four-class family, including either choice of the narrow side, wrong split and nearly isolated exceptional vertices, there exists $D_0>0$ such that $q\le B_*-D_*^2/20$ whenever $0<D_*\le D_0$. The finite inequality adds $2/n$ for $D_n\le D_0/2$ and sufficiently large $n$. The threshold in this family-wide assertion is existential; the anchor and fixed-width results give explicit ranges and exact values. The proof handles larger-side original degree tending to zero by charging the root's original reward before its first opposite contact against foregone contact-event rewards. [All single rectangles and discrete rounding](LOW_DEGREE_TRANSITION.md)

**Minimum total degree.** For every $\delta>0$, all triangle-free prefixes of original minimum degree at least $\delta n$ satisfy the uniform local bound $Q^*(H)/n^4\le B_*-D_*^2/100+4/n$. The required smallness radius depends on $\delta$. This permits arbitrary concentrated defects and internal originals on either side of the initial cut. For a hypothetical residual with $q\ge B_*$, every fixed low-degree threshold below $\alpha_*/2$ must capture much more than $D_*^2$ vertex mass. [Reassignment, signed internal comparison and proof](MINIMUM_TOTAL_DEGREE.md)
