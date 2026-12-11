# Remaining obstructions

## 1. A binary missing rectangle with an arbitrary suffix

**OPEN.** Take the whole-graph split $x=\alpha_*$, $b=1-x$. Delete a rectangle $X\times Y$ with $|X|=s=1/8$ on the smaller side and $|Y|=e$ on the larger side. For every sufficiently small fixed $e>0$ its true normalized edit to an optimally proportioned biclique is $D=se$. Its exact completion-first score is
$$
 B_*-\frac{D^2}{2}-\frac{s e^3}{6}.
$$
All first-order tests permit value $B_*$ up to $o(e)$ here. The remaining question already for this template is whether the supremum over interleaved orders has a strictly positive loss in $D$. A signed theorem for every sufficiently small binary defect would have to answer it.

There is a finite target involving quantities that can be measured in one order. From a given suffix $\pi$ move all fills forward, preserving the internal order, to obtain $\pi^+$. At each internal insertion let $G_j$ count original edges surviving only with the delayed fills. At each actual fill let $T_f$ be the post-insertion live count and let $h$ be the original count. Put $R=Q_{\rm fill}^{\max}-Q(\pi^+)\ge0$. Exactly,
$$
 Q(\pi)-Q_{\rm fill}^{\max}=\sum_jG_j-\sum_f(h-T_f)-R.
$$
In the preceding rectangle example, a uniform leading upper of $(1/2-c)D^2+se^3/6$ on the right-hand side after division by $n^4$ would prove a quadratic loss $cD^2$ there. The exact identity by itself imposes no such sign. Known orders on other prefixes improve on completion first. [Identity](SECOND_ORDER_RIGIDITY.md) · [Actual nearest cut](COUNTEREXAMPLES.md) · [Prior late-fill witnesses](../asymptotic-rigidity/COUNTEREXAMPLES.md)

## 2. The change of optimal order at second order

**OPEN.** With aspect fixed at the optimal core value and with a fixed flat profile, denote the direct two-exception coefficient by $P_2$. The extra term $K$ in (S) measures how much the first-order reward can increase when the core score drops below $B_*$. A strict quadratic loss in exceptional mass follows if $\max(P_2+K)<6B_*$ on the joint maximizing face. Even at one independent partial smaller-side neighborhood, setting $K=0$ misses a positive term greater than $1/500$. The required upper on $K$, a rate uniform in the neighborhood profile, and existence of a second derivative off the restricted face are open. For a whole-graph optimal split maintained by adjusting the core, the same analysis must allow the aspect to move with $e$. [Exact upper quadratic coefficient](SECOND_ORDER_ENVELOPE.md)

The degeneracies determine the appropriate normalization. The fraction of optimal perfect clones can vary with zero loss when the completed split stays fixed. When holes occur only between exceptional classes, genuine edit can be $O(e^2)$ and an attainable loss is $O(e^4)$. A universal sign at order $e^2$ in that example is impossible. The stronger remaining problem is to control the score by the actual edit. [Clone Hessian](SECOND_ORDER_RIGIDITY.md) · [Quartic examples](COUNTEREXAMPLES.md)

## 3. Nonuniform approaching families

**OPEN.** On a complete optimally proportioned core the exact zero-loss class for the first derivative is known. For independent binary exceptional neighborhoods one can also decide when their individual upper bounds are simultaneously attainable. Outside the common-rank class the integrated upper is strict. Formula (J) computes the value for high-degree larger-side neighbors, including incompatible ones. An exact joint value for every fixed incompatible profile is open. [Compatibility criterion](COMPATIBLE_PROFILES.md) · [Shared-rank integral](JOINT_PROFILES.md)

A sequence approaching the zero-loss class may concentrate its larger-side degrees at $0$ or $b$, retain fixed partial smaller-side degree, or vary the joint incidences between exceptional types. The loss for a single almost-full larger-side neighborhood with fixed deficiency $m$ is $m^3/6$ per unit exceptional mass. The uniform $o(e)$ from the tangent theorem need not be smaller than $em^3$ on a diagonal with $m\to0$. Quantitative control of this transition is open. [Switch envelopes](EXCEPTIONAL_PROFILE_OPTIMIZATION.md) · [Finite hierarchy](CERTIFICATES.md)

**OPEN.** For incomplete cores, centering at the actual finite $Q^*(C)$ controls the gain even when there are only finitely many exceptions. An absolute loss still needs a signed bound on the core score. The diffuse missing-degree estimate works when the positive terms in its explicit inequality (4) are dominated. Cross holes concentrated on a few rows or columns need additional treatment. Original adjacencies between exceptional vertices can alter death times by providing witnesses. Counting only edge pairs having multiple exceptional endpoints does not control all such effects. [Centered comparison](HIGH_DEGREE_EXCEPTIONS.md)

## 4. From local sign to global extremality

**CONDITIONAL.** Vanishing edit to a biclique already implies an upper $B_*+o(1)$. It permits values on either side of the benchmark for a *fixed* small positive edit. A uniform modulus $q\le B_*-\omega(D_{\alpha_*})$ on $0<D_{\alpha_*}<s_0$ would exclude that entire local range. To deduce global rigidity from this route one must also exclude limiting prefixes with $D_{\alpha_*}\ge s_0$. In the compact ordered-law formulation, strict exclusion away from the zero-defect set supplies a uniform gap on compact sets; a biclique with a wrong split has a gap by the strict maximum of $F$. If only the value conjecture is sought, a non-strict upper $B_*$ everywhere suffices, without classification of equality. Neither global exclusion follows from the small-mass results here. [Fixed-defect criterion](../global-structural-theory/UNRESTRICTED_PROOF_ARCHITECTURE.md)

The certificate hierarchy has explicit sampling and box-width errors. Its penalized-core tangent bound converges for each fixed finite template, with no effective universal rate for approaching the exact core face. The six computed domains certify their displayed enclosures. They leave the rectangle inequality above and the macroscopic gap open. No source claim for exceptional Phases LXVII–LXVIII is used. [Exact hierarchy](CERTIFICATES.md) · [Source inventory](phase_source_inventory.log)
