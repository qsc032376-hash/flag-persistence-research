# Local quadratic rigidity without a minimum-degree hypothesis

**PROVED — ANALYTICAL.** Put $a_*=\alpha_*$, let $B_*=F(a_*)$, and use unordered edge edits per $n^2$ and designated-original lifetime per $n^4$. There is a universal $D_0>0$ such that all asymptotic triangle-free designated-prefix configurations with actual target-size edit $0<D_*\le D_0$ obey
$$
                         q(H)\le B_*-D_*^2/100 .                        \tag{U}
$$
The cut defining $D_*$ must have smaller mass $a_*$; the optimizing suffix is unrestricted. The coefficient is explicit and the radius is existential. There is an $n_0$ such that all finite triangle-free prefixes on $n\ge n_0$ with target $\lfloor a_*n\rfloor$ and $0<D_n\le D_0/2$ obey
$$
                         Q^*(H)/n^4\le B_*-D_n^2/100+3/n .             \tag{UF}
$$
The proof uses the complete-biclique formula and one-root equality case from earlier branches. Its new ingredient is a root-by-root bound using the realized ordinary fill times and unavailable ordinary originals at the same cuts. No lower degree assumption or bipartite assumption on $H$ appears in either statement.

## 1. A fixed decomposition at the minimizing cut

Work towards a contradiction on a sequence with $D_*\downarrow0$ violating (U). For each prefix take a marked chronology on an atomless common representation (or a sequence tending to its supremum); the original graph and its cut pull back together. Compactness below concerns these optimizing marked orders and does not require continuity of the optimized score in edit distance. [Ordered representation and sampling](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)

Use an optimal-size cut of error $D_*$, or a cut of error $D_*+o(D_*^2)$ if working with an infimum. Let $\tau=10^{-54}$. Remove all vertices with original missing degree across this cut exceeding $\tau$, in absolute whole-graph vertex units. Their total mass is at most $2(D_*+o(D_*^2))/\tau=o(1)$. On each retained side, any two vertices have intersecting original neighborhoods on the opposite retained side because that entire side had positive limiting mass and the sum of their missing degrees is at most $2\tau$. Thus no same-side original survives within this core.

Assign a removed vertex to the side opposite a retained part if it misses at most $\tau$ of that retained part in whole-graph units. Add all vertices that qualify to the core simultaneously. A vertex cannot qualify for both: the cross rectangle of its two old retained neighborhoods would be absent by triangle-freeness while the core has $o(1)$ missing mass. Two vertices assigned to the same side, or one assigned vertex and any old vertex on that side, have an original common neighbor on the old opposite part. This ensures bipartiteness of the enlarged induced core. On it the maximum missing degree is at most $\tau$ plus the whole mass added. The latter tends to zero, so eventually both core-unit caps are less than $10^{-52}$. Its proportions tend to $(a_*,1-a_*)$. Each vertex still outside misses at least $\tau$ of each old part; enlarging the core cannot remove those absent pairs. In core units its two degrees therefore satisfy
$$
              d_A\le a-\tau,\qquad d_B\le b-\tau .                     \tag{2}
$$
Let $t$ be the remaining exceptional mass divided by core mass, $D$ the enlarged core cross-omission mass in its own units, and $p_0=a/(1+t)$ the smaller-side proportion when all exceptions are placed on the fast, larger side. All three of $D,t,|p_0-a_*|$ tend to zero. They need not be comparable. Defects, including original internal edges, remain in the actual chronology: the construction so far only labels vertices. For $t=0$, the maximum-degree theorem gives the upper $F(a)-D^2/2$ directly. [Core comparison](../second-order-rigidity/MAXIMUM_MISSING_DEGREE.md) · [Alternative signed removal of non-flat roots](PEELING.md)

## 2. The signed comparison on the enlarged core

Take orders arbitrarily approaching the supremum (on the countersequence one may choose the error $o(D_*^2)$). In core units let $P_0+tJ+t^2P_2+O(t^3)$ be their actual reward. Write $m=a-\mathbb E d_A\ge\tau$ and
$$
                    N=D+t m .
$$
For every order competing to within $O((D+t)^2)$ of $(1+t)^4F(p_0)$ from below, we have
$$
 (1+t)^4 q\le (1+t)^4F(p_0)-N^2/2+o((D+t)^2).                       \tag{3}
$$
Equivalently this is an upper bound for all orders with a sequence-uniform positive-part remainder. Here and in the comparison to a single order $q$ denotes its normalized score. We detail the use of the per-root receipt since an absolute $o(t)$ would be insufficient.

Sort core originals first. Write $R=F(a)-D^2/2-P_0$, $I_+$ for positive path inversions, and $X_D=\int(x_f+y_f)df$ for the delayed ordinary fill moment. The competitor lower and the bounded coefficients force $P_0\to B_*$. The strengthened core estimate gives $R\ge I_++I_-/2+.004X_D$. At any fixed $0<p<1$, a single root has upper
$$
 J_z\le J_f(Y)-(a-d_A-4.3pa)D+o(D)+o(\sqrt R)+O_{p,\tau}(I+X_D).
                                                                         \tag{4}
$$
It was proved first under $d_B\to0$. It holds **uniformly from above** for the roots satisfying (2). In fact any sequence of offenders must have $\liminf J_z\ge4B_*$ since the displayed terms other than $J_f(Y)$ tend to zero. Rerank the core and the distinguished root's event times together. The limiting core is complete and optimal. Its star is one-sided because $d_A d_B\le D$ before taking the limit. By the strict one-root bound its larger-side degree cannot have a limit in $(0,b_*-\tau]$ at this score. After subselection $d_B\to0$, where the proved estimate (4) applies. This argument also explains why estimates requiring a fixed positive minimum degree may not be applied with a changing degree floor. [Core receipts and uniform individual estimate (8)](UNIFORM_TRIMMED_CLOCK.md) · [One-root loss and equality classification](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

Average (4), using the common realized $R$ once. Each root's rectangle only upper-bounds the same unavailable mass; the normalized root average never charges a positive unit for every possible witness. The radial inequality is $J_f(Y)\le J_f(Y_*)+\sqrt{2I_f(a)I_+}$. Since $X_D+I=O(R)$, completing a coarse square and using the assumed lower bound first gives $R=O((D+t)^2)$. In detail $R\le Ct\sqrt R+O(tR+(D+t)^2)$ and the $O(tR)$ term is absorbed for small $t$. Then both $t\,o(\sqrt R)$ and $O(tR)$ are $o((D+t)^2)$. The sharp square using all of $I_+$ now leaves at most $t^2 I_f(a)/2$, by $-I_++t\sqrt{2I_f(a)I_+}\le t^2I_f(a)/2$.

If $D/t$ stays bounded, any competing sequence has $J\to4B_*$ by the first-order comparison to the augmented biclique and $R\ge0$. Rerank by a fixed positive mixture of event types before extracting a marked limit, so the clocks of the rare types are retained. The uniform degree restrictions pass to the limit by the moments of the conditional degrees, which are sampled star densities. Almost every limiting root attains its one-root upper. Its larger-side degree is zero by (2) and the strict classification, and its smaller-side degree stays below full by $\tau$. Consequently $\mathbb E d_B=o(1)$. On this joint face
$$
 P_2\le a/2-m^2/2+o(1).
$$
Indeed per unit pair-normalization the ordinary original on a two-root event earns at most $ab/2$. Root-to-$A$ originals earn on the other root's $A$ events at most $(\mathbb E d_A)^2/2+(\mathbb E d_A)(a-\mathbb E d_A)$. The factor $1/2$ for two originals follows by exchangeability and ordering; the two edges use distinct sampled vertices. All partial roots' $B$ contacts occur at activation, and they have contacted all $A$ at core clock zero. Thus a root-to-$A$ original cannot earn on another root's positive-time $B$ event, and two-root originals have a common $A$ witness before positive core-internal time. The old ordinary prefix precedes all two-root originals. The projected $B$ activation distribution is continuous, so its mass at zero vanishes. The reference clock resolves event ties in the initial $A$ bursts. These are upper limits of the marked credit tests; passing to a joint-face upper does not assume that compatible ranks can be attained. If $D/t\to\infty$, the bounded $P_2$ term is already $o((D+t)^2)$ and no statement about average degree is needed. Extracting subsequences covers all ratios. [Two-root coefficient and marked-law convention](../second-order-rigidity/CLONE_STOP_CLOCKS.md) · [Independent audit of the partial-root comparison](PARTIAL_ROOT_AUDIT.md)

Subtract the complete-core expansion
$$
 (1+t)^4F(p_0)=F(a)+tJ_f(Y_*)+t^2[a/2+I_f(a)/2]+O(t^3).
$$
The terms left from ordinary holes, mixed contacts and direct two-root credits are $-D^2/2-tmD-t^2m^2/2+4.3patD+o((D+t)^2)$. Taking the limsup at each fixed $p$, then $p\downarrow0$, proves (3). The $O_{p,\tau}$ constants were fixed before that limsup. [Augmented-biclique identity (7)](../second-order-rigidity/CORE_ORDER_STABILITY.md)

## 3. Actual edit, aspect and finite rounding

On a sequence violating (U) one has $D_*\le |p_0-a_*|+O(D+t)$ by the candidate cut, with unrestricted root incidences costing at most their mass. Local split curvature gives $B_*-F(p_0)\ge(p_0-a_*)^2/5$. Thus an order with $q\ge B_*-D_*^2/100-o(D_*^2)$ does compete within $O((D+t)^2)$ of $F(p_0)$: use $D_*^2\le2|p_0-a_*|^2+C(D+t)^2$, absorb the first term by curvature and use $(1+t)^4=1+o(1)$. This justifies the competition test in §2 even when the aspect error dominates both edge scales.

In the cut with all exceptions on the larger side the true discrepancies in whole units are at most
$$
 \frac{D+t m+t\,\mathbb E d_B+t^2/2}{(1+t)^2}.
$$
For bounded $D/t$ on the competing sequence the third and fourth terms are $o(D+t)$. For $D/t\to\infty$ their sum is still $o(D+t)$ without any limit on the degrees. Because $N\ge\min(\tau,1)(D+t)$, all errors in (3) and the squared edit estimate are now relative to $N^2$. Put $N'=N/(1+t)^2$. Adjusting the cut to smaller-side mass $a_*$ costs at most $|p_0-a_*|$ unordered pair mass. Eventually
$$
 D_*\le |p_0-a_*|+2N',\qquad
 B_*-q\ge (p_0-a_*)^2/5+(N')^2/4 .
$$
The second inequality implies $B_*-q\ge D_*^2/32$ by $(x+2y)^2\le 2x^2+8y^2$. This contradicts the putative violation even with the indicated approximation of the supremum. If $D+t=0$, the configuration is a complete biclique and the same conclusion follows just by curvature. Therefore a single $D_0>0$ works in (U).

For (UF), take the equal independent blow-up law of a finite graph. The lifted order retains all credits on four distinct original labels. At most $2n^3$ old credits involve repeated labels (at an event count original pairs meeting one of its two endpoints), so $Q^*/n^4\le q_{\rm blow}+2/n$. To compare edit, a cut in the blow-up gives inclusion fractions $p_i$ of the $n$ equal vertex blocks, with $\sum p_i=a_* n$. For fixed total mass its discrepancy equals the sum of original and target pair densities minus twice the number of original cross pairs, in mass units. The latter is $n^{-2}\sum_{ij\in E}(p_i+p_j-2p_i p_j)$. Holding $p_i+p_j$ fixed and varying these two fractions, this quantity is convex (linear when $ij$ is absent). One endpoint of the allowed interval preserves or increases it. Repeating leaves at most one nonintegral fraction. Removing that last fraction changes cut discrepancy by at most $1/n$ since only pairs touching the moved mass can change. Conversely an integral finite target cut can be enlarged by at most $1/n$ to reach $a_*$. Hence $|D_{\rm blow}-D_n|\le1/n$. This also shows that fractional minimizers do not artificially defeat the finite comparison. For $D_n\le D_0/2$ and $n$ sufficiently large, (U) applies or the blow-up is the target biclique. The squared-distance error costs at most $1/n$ in (UF) with its stated coefficient. These arguments apply to finite deterministic prefixes and their arbitrary orders, including orders whose repeated-label correction exceeds the signed loss.

Intrinsic local degree-one homological equality for a prescribed prefix is not needed. Transfer relates the unrestricted leading extremal constants over each coefficient field. The separate compact macroscopic exclusion for the persistence conjecture remains open. [Transfer theorem](../TRANSFER.md) · [Macroscopic reduction](../second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md)
