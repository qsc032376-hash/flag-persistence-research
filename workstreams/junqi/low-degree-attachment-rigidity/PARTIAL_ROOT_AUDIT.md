# Partial roots, the signed square, and the absorption of both clone types

**PROVED — ANALYTICAL.** This note extends the trimmed-clock receipt to every residual root uniformly separated from either perfect clone, including roots with neighbors in both ordinary classes. The ratio between ordinary omissions and exceptional mass is unrestricted. It also checks the selection and limiting steps needed to absorb both clone types in an arbitrary nearly optimal-size cut. All estimates concern the unrestricted ordering objective of a triangle-free designated prefix.

## 1. A capped-core theorem for a varying mixture

Use a bipartite ordinary core of mass one and split $a\to\alpha_*$, $b=1-a$. Let its ordinary missing area be $D\to0$, maximum row omission at most $10^{-52}$, maximum column omission at most $1/8$. Add exceptional mass $t\to0$ and retain all its admissible originals. Fix $\rho>0$ and require
$$
              d_A(z)\le a-\rho,\qquad d_B(z)\le b-\rho
$$
for every typical exceptional root. These are upper bounds on original degrees to the two classes in ordinary units. The root distribution may change with every input. With $\bar d_A$ its mean original degree to $A$, in whole-graph units,
$$
 q(H)\le F(a/(1+t))-
    \frac{[D+t(a-\bar d_A)]^2}{2(1+t)^4}+o((D+t)^2).             \tag{A}
$$
The little-oh is an upper error along all the stated sequences with fixed $\rho$. The form with the denominator is useful for tracking the actual cross area. There is no restriction on overlap of exceptional neighborhoods.

Use $R=F(a)-D^2/2-P_0$ and $X_D=\int(x_f+y_f)df$. On any candidate exceeding (A) to its asserted scale, $P_0\to B_*$ since all coefficients beyond the ordinary term are bounded. Apply the [trimmed-clock receipt (2)](UNIFORM_TRIMMED_CLOCK.md):
$$
        R\ge I_++I_-/2+.004X_D+\int Z_z\,d\sigma .
$$
In particular $R\ge0$, $R\to0$, and $I_-+I_++X_D=O(R)$. $Z_z$ is available separately for each root; none of these inequalities sums its charge over additional unnormalized rooted multiplicities.

For every fixed $p>0$ sufficiently small the following one-root upper holds **uniformly over all roots with both displayed degree gaps**:
$$
 J_z\le J_f(Y)-[a-d_A(z)-4.3pa]D+o(D)+o(\sqrt R)+O_{p,\rho}(I+X_D).
                                                                    \tag{B}
$$
For precision, the estimates can be stated equivalently with $o(D+\sqrt R)$ by absorbing the displayed $O(I+X_D)$ when $R\to0$. To prove uniformity select an offending sequence of typical distinguished roots. All proposed corrections vanish, so $\liminf J_z\ge4B_*$. Take a subsequence of the two degrees and use rooted compactness: in the exact complete-core limit the product of the degrees is zero, since the rectangle between the two original neighborhoods had missing mass at least $d_A d_B$ before passage to the limit. If the limiting $B$ degree is $w>0$, it lies in $(0,b_*-\rho]$. The one-root upper has the strict loss
$$
 \min\{\alpha_*^2w-\alpha_*w^2/2-w^3/6,\ (b_*-w)^3/6\}>0
$$
there, contradicting the selected lower bound. Thus $d_B\to0$ on this specific sequence, and the uniformly partial estimate (8) of the trimmed-clock note applies to it directly. This argument gives (B) before averaging, even when the supremum of $d_B$ in the population stays positive. At $D=R=0$, compactness alone would not exclude an infinitesimal excess; the exact complete-core root comparison does, as $d_A d_B=0$ and the radial law is optimal. For a varying aspect with $D=R=0$ and a positive $B$ degree tending to zero, the trimmed-clock signed-delay proof itself covers the case with zero remainder: a putative offender must have $d_B\to0$, $W$ costs exactly zero and there are no outstanding fills. [Selective rooted compactness](../second-order-rigidity/CORE_CHRONOLOGY_STABILITY.md) · [Explicit one-root gap](../second-order-rigidity/MINIMUM_TOTAL_DEGREE.md) · [Partial-root receipt](UNIFORM_TRIMMED_CLOCK.md)

Average (B) and expand the score in ordinary units as $P_0+tJ+t^2P_2+O(t^3)$. The fast radial surplus is at most $\sqrt{2I_f(a)I_+}$; negative-row inversions need no allocation in this upper. Comparison at scale $(D+t)^2$ first gives $R=O((D+t)^2)$, since otherwise $-R$ dominates its $O(t\sqrt R)$ and $O((D+t)^2)$ corrections. Thus $t\,o(\sqrt R)+t\,o(D)=o((D+t)^2)$. Using $R\ge I_+$ and completing the square gives $-R+t\sqrt{2I_f(a)I_+}\le t^2 I_f(a)/2$. Fixed-constant $O_{p,\rho}(tR)$ is lower order here.

If $D/t$ is bounded, $P_0\le F(a)$ and the first-order score comparison force $J\ge4B_*-o(1)$. In a compact typed joint limit, the conditional root inequalities all have upper $4B_*$, giving equality almost everywhere. A positive limiting $B$ degree on any positive population would incur a strictly positive average loss by the displayed gap. Thus the limiting exceptional-to-$B$ original density is zero, and the limiting distribution consists entirely of partial smaller-side roots. One can identify the limiting degrees by sampling extra independent vertices incident to each selected root, which recovers all bounded joint degree moments. In particular $\bar d_B\to0$ and, on every further subsequence where $\bar d_A$ converges, the limit has that same mean. The joint maximizing face bound for these roots, with all admissible internal exceptional originals, now gives
$$
                  P_2\le a/2-(a-\bar d_A)^2/2+o(1).
$$
It uses a single joint two-root draw; arbitrary dependence of neighborhoods and original adjacencies is allowed. When $D/t\to\infty$, even $t^2P_2=O(t^2)=o((D+t)^2)$. These two subsequence alternatives cover all ratios. [Partial-root direct coefficient, §5 and the two-root face calculation](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

The reference $(1+t)^4F(a/(1+t))$ has linear coefficient $J_f(Y_*)$ and quadratic coefficient $(a+I_f(a))/2$. Subtract it, retain the ordinary term $-D^2/2$ and the mixed term from (B), and let $p\downarrow0$ *after* the normalized upper limit at each fixed $p$. This gives exactly (A). When $t=0$ the original capped-core upper gives the same bound directly. The theorem permits an arbitrarily small fixed degree gap. Its neighborhood of uniformity may depend upon that gap.

## 2. Constructing both degree gaps

Let a whole-graph cut $A_0,B_0$ of the prescribed limiting optimal proportions have unordered edit $e\to0$, including its cross omission area $d\le e$. Write $a_0,b_0$ for its masses. Fix $0<\lambda<10^{-54}$. Define an ordinary row to be any vertex originally adjacent to at least $b_0-\lambda$ mass of $B_0$, and an ordinary column to be any vertex originally adjacent to at least $a_0-\lambda$ mass of $A_0$. The original $A_0$ and $B_0$ neighbor masses of each vertex have product at most $d$. Thus these two definitions are mutually exclusive eventually. They are allowed to move vertices across the original cut. Every pair of ordinary rows shares positive original $B_0$ neighbor mass, and ordinary columns share a positive $A_0$ neighbor mass. Triangle-freeness therefore makes the induced ordinary graph bipartite, even in the presence of other vertices outside the ordinary core.

At most $2d/\lambda$ vertex mass misses more than $\lambda$ on its original opposite side; this bounds the entire exceptional population plus all vertices that switch side. In fact each moved vertex missed at least its original opposite-side mass minus $d/(\min(a_0,b_0)-\lambda)$ and so has mass $O(d)$ in aggregate. In particular both new ordinary classes differ from the original classes in $o(1)$ mass and the ordinary mass $U$ tends to one. Each ordinary row misses at most $\lambda+o(1)$ of the new opposite class, and each ordinary column likewise. In ordinary units these are eventually below both required caps. Any exceptional vertex originally missed strictly more than $\lambda$ on both original sides, so into either new ordinary class its missing mass is eventually at least $\lambda/2$. Indeed deletion and switching have total mass $o(1)$, with the fixed $\lambda$ kept throughout. After division by $U$ both degree gaps in (A) hold, say with $\rho=\lambda/3$. The new ordinary split tends to $\alpha_*,1-\alpha_*$, and its omission area tends to zero because the symmetric differences of the classes have vanishing mass. Thus (A) applies directly, with no further excision of slow-root types. This proof requires the clone threshold to be fixed before the local limit.

Let $T=D+t$, and put every exceptional vertex on the larger side to form the comparison cut. The absolute size displacement to the target is $k=|a/(1+t)-\alpha_*|$. Regardless of the exception correlations, internal and cross discrepancies touching them cost $O(t)$; the ordinary discrepancy costs at most $D$. Correcting the cut size costs at most $k$, so $D_*\le C(T+k)$. By the fixed root gap, $D+t(a-\bar d_A)\ge\min(1,\rho)T$. The local quadratic curvature of $F$ gives $B_*-F(a/(1+t))\ge k^2/5$. Absorb the little-oh in (A) into a fixed fraction of its squared negative term to obtain $B_*-q(H)\ge cD_*^2$ locally for some absolute $c>0$. The constants can be small because $\lambda$ is small. If $T=0$ the entire cut is complete and curvature alone applies. This establishes a local theorem only; no compactness argument in this note excludes graphs at edit bounded away from zero. In finite graphs continuum transfer may introduce $O(1/n)$ and cut rounding. It does not imply strictness for every finite one-edge defect.
