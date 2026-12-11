# A uniform exclusion at arbitrarily small exceptional mass

**PROVED — RESTRICTED CLASS.** Consider complete bipartite cores. The side masses in core units are $a\le b$, and $e$ is the fraction of exceptional vertices in the whole graph. Original neighborhoods into the core, exceptional edges, and suffix orders are arbitrary subject to triangle-freeness. An exceptional vertex will contribute to the strict bound if its original neighbors are on the initially growing, larger side $B$ and its degree there, in core units, belongs to $[1/5,2/5]$. Suppose these vertices constitute a fraction at least $\gamma>0$ of the exceptional population. This hypothesis concerns the actual original neighborhoods, independent of any maximum or minimum-edit cut.

For $a$ sufficiently close to $\alpha_*$ and every sufficiently small $e>0$, uniformly over all these prefixes, the graph-limit envelope satisfies
$$
 \Delta_E\le (4B_*-\gamma/2800)e+O(e^2),\qquad
 B_*-q(H)\ \ge\ \tfrac1{10}(a-\alpha_*)^2+\gamma e/5600.        \tag{1}
$$
The smallness neighborhoods can depend on $\gamma$. The loss coefficients are explicit; the compactness proof does not give an effective radius. For finite graphs an additional $O(1/n)$ is allowed in the comparisons with asymptotic envelopes. In particular a fixed small *positive* defect in this class incurs a strict leading-order loss.

**Proof.** At $\alpha_*$ the continuous loss function $\lambda(B,d)$ from the [one-root theorem](FIRST_VARIATION.md) exceeds $1/1400$ on the whole indicated interval. The cubic $g$ is concave so use its endpoint values. For the other branch use $(.567-.4)^3/6>1/1400$. The remaining rows have nonnegative loss, including empty and near-clone rows. The marked-law comparison gives
$$
 V(t)\le F(a)+t(4B_*-\gamma/2800)
$$
on a neighborhood of $(a,t)=(\alpha_*,0)$ in this class: a violating sequence has a core-optimal cluster law and the upper tangent bound $4B_*-\gamma/1400$. The conditional row-degree distributions converge by their star moments, so a fraction at least $\gamma$ retains the closed interval condition. This proves the first assertion after the change $t=e/(1-e)$. For the second, use $(1-e)^4+4e(1-e)^3\le1$ and take $e$ sufficiently small that $(1-e)^4,(1-e)^3\ge1/2$. The restricted theorem and its [curvature check](CONSTANT_CERTIFICATE.md) give $B_*-F(a)\ge .22555(a-\alpha_*)^2$ near $\alpha_*$. Multiplication by the two factors proves (1).

Let $D_{\alpha_*}$ be the (unordered) edit cost divided by $n^2$ to a spanning biclique of smaller side $\lfloor\alpha_* n\rfloor$. Initially assign all exceptional vertices to the larger side. Correcting that comparison cut costs at most $e$ on incident pairs, and moving vertices to the prescribed split costs at most $|(1-e)a-\alpha_*|+1/n$. Thus
$$
 D_{\alpha_*}\le |a-\alpha_*|+2e+1/n.
$$
Squaring, and using $e^2\le e$, (1) gives the requested local form on this class, for example
$$
 q(H)\le B_*-(\gamma/44800)D_{\alpha_*}(H)^2+O(1/n).           \tag{2}
$$
No information about the optimizer's choice of cut is used. When $a$ stays outside a neighborhood of $\alpha_*$, deleting the exceptional vertices costs $O(e)$ in the leading score by counting quartets. The resulting core has a strict gap by uniqueness of $F$'s maximum. More generally every closed subinterval of $(0,1-\alpha_*)$ in place of the displayed degree interval gives its own explicit positive tangent constant, the minimum of the two losses there.

At the optimal core split the same argument gives a qualitative uniform gap on **any compact class of typed prefix laws disjoint from the exact zero-loss class**. Indeed $\int\lambda\,d\nu$ is continuous by convergence of typed star moments, including at the common endpoint of the two degree axes. Its minimum on such a class is strictly positive, by the classification and joint construction (J). Half of that minimum works for all sufficiently small positive masses, by compactness of the decorated laws. There is a separate uniform *nonadditivity* gap on a compact family of independent binary profiles if every member fails the compatibility criterion. The optimal $J$ on the core-maximizing face is upper semicontinuous in the underlying profile: a converging sequence of attaining decorations has a subsequential limit on the new maximizing face. Subtracting this upper semicontinuous function from the continuous integrated one-root upper gives a positive lower semicontinuous gap with positive minimum. Compactness here includes every limit of the profiles in the stated family. [Shared-rank construction](JOINT_PROFILES.md) · [Compatibility proof](COMPATIBLE_PROFILES.md)

## Where this leaves the local problem

The analogous uniform result for all bipartite graphons whose positive support is a full biclique follows by support completion: with unordered missing mass $D$ and actual split $p$, the upper is $F(p)-D^2/2$. Since $D_{\alpha_*}\le D+|p-\alpha_*|$ in the limit, this gives a signed quadratic estimate, even when holes concentrate on exceptional rows. A **binary** graphon with a positive-area absent rectangle has smaller support. Applying the support-completion estimate to its nominal partition would assume a false comparison principle. [Full-support analysis and the binary distinction](SECOND_ORDER_RIGIDITY.md)

For an imperfect core the correct centering is its own score, with minority-side error controlled by the core's omissions. A signed upper on the core can be combined with the relative tangent theorem even when core holes and exceptional vertices have different scales. [High-degree comparison](HIGH_DEGREE_EXCEPTIONS.md) The exact joint tangent for high-degree partial neighbors on $B$ depends on how their holes overlap. Shared activation ranks can give a strict additional loss over adding one-root optima. [Joint theorem](JOINT_PROFILES.md)

For orientation, the previous finite hierarchy tests a fixed positive one-edge-triple defect $\sigma$. On compact marked laws a strict gap on $\sigma\ge s>0$ is equivalent to a finite certificate at that threshold. The edit distance to an unconstrained biclique and $\sigma$ differ by universal multiplicative constants in the limit, by the rooted-cut inequality. Equation (1) handles a limit of shrinking defects without a separate computation at each $s$. A failure sequence with an almost-optimal complete core and score $B_*-o(e)$ has vanishing conditional mass in **every compact interval** of partial degrees on $B$. It can still have a positive fraction of partial degrees on $A$. On that axis the optimized first variation is exactly flat. Consequently the fixed-defect hierarchy and (1) together leave a genuine small-defect case; explicit quadratic control for unrestricted binary fast-side defects is missing. [Fixed-defect hierarchy](../global-structural-theory/UNRESTRICTED_PROOF_ARCHITECTURE.md) · [Second-order criterion](SECOND_ORDER_ENVELOPE.md)
