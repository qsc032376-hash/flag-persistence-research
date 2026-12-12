# PR #9 review checklist for the signed square

Reference text [0491f1a](https://github.com/qsc032376-hash/flag-persistence-research/commit/0491f1a04ab70ba404ad2b637ecfb120c36e7103). Equation numbers refer to [the signed estimate](EFFECTIVE_SIGNED_SQUARE.md). This is a reading guide by the author. The [independent audit from c9b0831](../PR9_AUDIT.md) records the analytical checks, repairs and verification boundary. The [Betti bridge](../BETTI_BRIDGE.md) takes the local result as input.

## Inputs and quantifiers

- Work on one marked chronology. Raise conservative death tags through the end of the triangle-free prefix, then sort ordinary originals first. This is an upper comparison. Keep reference order inside projected clock bursts. [Model](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
- Start from actual prescribed-size edit $s\le10^{-1000000}$. Mark and reabsorb on both sides of a cut costing at most $2s$. In ordinary mass units the sides are $a,b=1-a$, ordinary holes have mass $D$, each row and column misses at most $2\tau$, and every remaining root misses at least $\tau$ on **each** side. Check $t,D,|a-\alpha_*|\le U$ for residual mass $t$, $\tau=10^{-54}$ and $U=10^{-500000}$. [Edit (1)–(4)](EFFECTIVE_EDIT.md)
- $\nu$ is the conditional root **probability** law, $m=a-\int d_A\,d\nu\ge\tau$, $N=D+tm$, $N'=N/(1+t)^2$. Write $V=(1+t)^4q$, $G=(1+t)^4F(a/(1+t))$. The independent four labels give $V=P_0+tJ+t^2P_2+t^3P_3+t^4P_4$. The actual $P_0$ keeps the effects of exceptional witnesses. A projected ideal star is used only to bound one actual star at a time.
- With $t=0$ use the [capped-core theorem](../second-order-rigidity/MAXIMUM_MISSING_DEGREE.md) directly. With $t>0$, both $D=0$ and a zero ordinary deficit $R$ are allowed. No division by $D$, $R$ or $N$ is necessary.

## Check in dependency order

| Step | What must already hold | What to verify before proceeding |
|---|---|---|
| (2) | Coarse actual edit $s\le h+5N'/2$, $h=\lvert a/(1+t)-\alpha_*\rvert$, and split penalty $Ah^2$ | An order with $q\ge B_*-cs^2$ passes $V\ge G-8N^2$. Maximize the concave quadratic in $h$ using the **coarse** edit estimate. The factor $25Ac/[4(A-c)]=25B/(4C^2)<8$ uses $c=AB/(B+AC^2)$. The sharpened edit bound comes later. [Whole-graph (5)–(7)](EFFECTIVE_LOCAL_RIGIDITY.md) |
| (3) | Same aspect $a$ for the reference path and the actual core | $J_0=4F-aF'$ and the second-order coefficient is $a/2+I_f/2$. The cubic remainder is nonnegative and is subtracted from the actual score. [Tangent (5)–(7)](../second-order-rigidity/CORE_ORDER_STABILITY.md) · [Taylor (2)](SPLIT_CURVATURE.md) |
| (4) | (2), (3), $P_0\le F(a)-D^2/2$ and the [matching bounds](HIGHER_ORDER.md) | $0\le R=F(a)-D^2/2-P_0<2U$ before any clock or star estimate. Prefix and fills earn at most $(ab-D)^2/2+(ab-D)D=(ab)^2/2-D^2/2$. The capped-core result pays for any excess on internal slots. |
| (5) | (4), live mass $\ell\le(a-x)(b-y)+3\sqrt D$, nonnegative pooling loss | First $I\le R+\sqrt D<10^{-8}$ gives both radial corridors. Then check the common degree trims, the bill at **each** fill and the early $x$ fee paid from negative rows. Keep all of $I_+$ and at least $I_-/2$, plus $.004X$ and the averaged witnessed area. [Ordinary receipt §1](../low-degree-attachment-rigidity/UNIFORM_TRIMMED_CLOCK.md) · [Witness allocation §1](SHARED_WITNESSES.md) |
| (6) | $D+R\le H=10^{-480000}$, $I\le2R$ and the residual margin | For almost every root check the heavy-rank comparison, delay across all repeated switches, and survival of retained originals. The missing-degree assertion at a heavy endpoint applies to **live** ordinary originals. Compare at the same internal mass time. Apply the ideal modulus only to $J_z\ge J_0-10^{-3000}$. Take left and right limits at bursts, with cutoff $w/2$ on the ideal smaller-side test. [Projection §§1–3](EFFECTIVE_ROOT_CLOCK.md) · [Ideal modulus](IDEAL_ROOT_MODULUS.md) · [First-advance argument](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md) |
| (7) | $D\le Mt$, $t>0$, (2)–(4), and the individual upper in (6) | Markov's inequality is on the **actual** reward shortfall. At one common reference cut $y=w=10^{-150}$ use the good mass, $\sigma\le w^2$ and $D\le w^2$. A surviving exceptional original has disjoint present smaller-side neighborhoods. A live root-to-$A$ mass times its present $B$ mass is at most the unfilled ordinary area. These are joint constraints. [Two-root (1)–(3)](EFFECTIVE_TWO_ROOT.md) |
| (8) | Individual (6) for good roots, $D<10^{-3000}$ for bad roots, (5) | This step applies in **both** regimes. On early $A$ contacts retain the constant upper $ab-D$ with weight $1-p$. A root can recover at most $(d_A+d_B)D$ on ordinary fills. Combine fees to get $-(a-d_A)D+(5p+10\delta)D$. Check the signed payments for live root originals, radial Cauchy–Schwarz and both terminal inversion rectangles. A bad root's own shortfall already pays its term. [One-root §§2–3](EFFECTIVE_ONE_ROOT_RECEIPT.md) |
| (9) | (5), (8), $I_f\le1$, $C_R t\le1/2$ | Integrate with $\nu$ before optimizing. Add the two square-root gains before completing one square against a single $-R$. The contribution $t^2 I_f/2$ then cancels its counterpart in (3). [Shared multiplicities](SHARED_WITNESSES.md) |
| (10) | (3), (7) where applicable, (8), (9) | For $D\le Mt$ charge $8w t^2$ to $t^2m^2$. For $D>Mt$ charge at most $3t^2/4$ to $D^2$ by $t<D/M$. In both cases retain $-tmD$ from (8). Check the three relative allowances and the exact normalization. |

The symbols $A,B,C$ in step (2) are the aspect coefficient, structural coefficient and edit multiplier of the whole-graph theorem. The parameters $p=10^{-80}$ and $\delta=10^{-500}$ are the early contact weight and clock tolerance. For the basic proof $M=10^{15}$. The optional $10^{96}$ transition has its own Markov numerator and edit allowance. In particular the $10^{32}t$ simplification in (7) is only for the basic proof.

## Two checks that can catch false reductions

1. At an ordinary pair with normalized witness multiplicity $z\in[0,1]$ the request is $z$, and an originally present pair has union debit $\mathbf1_{z>0}$. Their difference is at least $z(1-z)$. Identical neighborhoods may give zero additional reserve. Common activation slack has multiplicity one. All linear costs paid from the same fill moment must be added before using $X\le250R$. The average mixed loss is $-tD\int(a-d_A)\,d\nu=-tmD$.
2. The quadratic terms before the error allowances read
   $$
   -D^2/2-tmD-t^2m^2/2.
   $$
   In the large-ratio case one can always write $P_2=(a-m^2)/2+[P_2-(a-m^2)/2]$ and upper bound the bracket by $3/4$. A small unconditional bracket would be false even when $D=R=0$. [Delayed-root example](EFFECTIVE_TWO_ROOT.md#3-why-core-deficit-alone-cannot-give-such-a-modulus)

Finally check the sharpened comparison $s\le h+CN'$ on orders passing (2), the exact weighted two-square identity and the finite fractional-cut rounding. [Final assembly](EFFECTIVE_LOCAL_RIGIDITY.md)

**Verification boundary.** The 119 rational comparisons cover scalar implications. The star, joint-cut and incidence replays exercise finite cases. The common trim, measurable projections, first-advance comparison, full chronological inequalities and Betti transfer remain mathematical arguments. The earlier Lean kernel run concerns the listed scalar declarations only. [Replay index](RESULTS.md) · [Scope of the Lean checks](../low-degree-attachment-rigidity/CERTIFICATES.md)
