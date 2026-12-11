# The contribution from changing the core order

**PROVED — RESTRICTED CLASS.** Use a complete core of mass one, $a=\alpha_*$, $b=1-a$. An added population has mass $t$ in core units. Its conditional probability measure has mass one. Let $P_0,J,P_2,P_3,P_4$ be the five disjoint-four-vertex coefficients of a single ordered law, in
$$
 P(t)=P_0+tJ+t^2P_2+t^3P_3+t^4P_4 .
$$
Their feasible set is independent of $t>0$ after reranking the clock. Put $\delta=B_*-P_0$. We count both original rewards and insertion-event rewards and retain the triangle constraints imposed by exceptional witnesses. Multiplication by $(1+t)^{-4}$ returns whole-graph units.

## The sharp gain for genuinely partial smaller-side neighbors

Suppose the original core neighbors lie on the smaller side $A$ and all degrees are at most $a-\rho$ for some fixed $\rho>0$. Define the pooled smaller-side priority $G_a$ and the optimal fast-side activation boundary $Y_*$ as in the chronology note. Put
$$
 k_f=\frac12\int_0^a\frac{(b-Y_*(x))^2}{2Y_*(x)-b}\,dx
    =6B_*+\frac{a^2}2 F''(a)-\frac a2 .
$$
The exact rational certificate gives $.002115519068041\le k_f\le.002115519068043$. For the arbitrary-contact schedules in this class the sharp stability upper is
$$
 J-4B_*\le 2\sqrt{k_f\,\delta}+o(\sqrt\delta).
$$
In particular, for any $\epsilon>0$, the requested estimate holds with $A=2\sqrt{k_f}+\epsilon$ and $B=0$ for all sufficiently small deficits, uniformly at fixed $\rho$. The radius from compactness is ineffective. On the radial contact functional the bound holds without the little-oh and for all paths. The proof decomposes the deficit into saturation loss, loss from missing core credits including witnesses, pooled-block interruption, and weighted inversions. It estimates the extra reward from early or delayed root contact by those nonnegative terms. The path varying the fast-side ranks by $Y_t(x)=(b-t+\sqrt{(b+t)^2-4G_a(x)})/2$ attains the leading square-root gain. [Core and contact proofs](CORE_CHRONOLOGY_STABILITY.md) · [Sharp paths and integral](CORE_ORDER_STABILITY.md) · [Rational bounds](../exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md)

For precision, for a jointly maximizing law $p$ with $P_0=B_*$ and $J=4B_*$, let $K(p)$ be the upper limiting value of $(J(q)-4B_*)_+^2/(4\delta(q))$ for nearby $q$ with $\delta(q)>0$, and zero if no such laws occur. Thus $K(p)\le k_f$. With $m=a-\bar d$ the population's mean missing degree on $A$, the exact optimized-face bound is $P_2(p)\le a/2-m^2/2$. Consequently,
$$
 \max_p\{P_2(p)+K(p)\}\le 6B_*+a^2 F''(a)/2-m^2/2<6B_* .       \tag{R}
$$
The strict fixed-core inequality includes the split cost of putting all the extra mass on $B$. The term $m^2/2$ is the additional defect penalty. To pass from the stability bound to (R), complete the square in $-\delta+t(J-4B_*)$ and use the exact upper quadratic coefficient theorem of PR #7. No assumption about existence of a Hessian is involved. [Upper quadratic envelope](../exceptional-vertex-rigidity/SECOND_ORDER_ENVELOPE.md) · [Direct quadratic credits](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

For independent exceptional populations a completion-first schedule gives the reverse inequality in (R). Fill all $tm$ missing cross mass, then activate the new fast vertices first in the optimal augmented biclique. Before internal growth the loss is $t^2m^2/2$. At later internal events the additional loss is at most $tm\,t^2/2$, because those missing originals would all be dead by the end of the first fast block. Hence
$$
 V(t)=(1+t)^4F(a/(1+t))-t^2m^2/2+o(t^2).
$$
In particular some joint maximizing law attains both $K=k_f$ and the face bound on $P_2$, since the upper semicontinuous sum attains its maximum. Thus $\max K=k_f$ for every fixed independent partial binary type with $0<d<a$, even though its missed-neighbor mass varies. This recovers the strictly positive reoptimization contribution from PR #7 and bounds it from above. For dependent exceptional populations the upper survives. For fixed independent mixtures with degrees arbitrarily close to $a$, the same **value expansion** follows by truncation and by absorbing genuine full clones into the fast side, as proved in the root-clock note. A sharp pointwise $K$ bound at a law with delayed full-clone clocks does not follow from absorbing those clones.

If the common support of the missing neighbors on $A$ has mass $s\le1/8$, (T) supplies the full value for sufficiently small fast width. For one common missing subset of core mass $m\le1/8$ the correction to the completed score in core units is exactly $-t^2m^2/2-mt^3/6$. More generally replace $m$ in the cubic coefficient by $3\int_0^1 r^2 m^\downarrow(r)dr$ for the conditional decreasing degrees. This statement applies to binary original neighborhoods and all suffixes. [Nonperturbative patch formula](UNIFORM_LOCAL_RIGIDITY.md)

## A direct finite-deficit bound for complete-clone directions

Allow full clones on both parts, with the designated originals forming the complete augmented biclique. Let $\theta$ be the fraction of extra mass on the smaller side. The optimized value is exactly $(1+t)^4F((a+\theta t)/(1+t))$. For any single feasible law its nonnegative higher coefficients imply $P_0+tJ\le (1+t)^4B_*$. For $0<t\le1$ this gives $J-4B_*\le\delta/t+11B_*t$. Choosing $t=\sqrt{\delta/(11B_*)}$ proves
$$
                       J-4B_*\le2\sqrt{11 B_*\delta}
$$
throughout $0\le\delta\le B_*$ (use a limit at zero). This is an explicit, global-in-deficit bound even with delayed clone clocks. The optimized second coefficient equals $6B_*+F''(a)(\theta-a)^2/2$, by Taylor expansion. The squared signed change of aspect produces mixed terms across compatible types; a per-root additive second-order rule for the value fails. If $\theta=a$ the completed split is constant and the normalized score is exactly $B_*$.

**OPEN.** Different profiles can have different first-order optimizing faces, including incompatible larger-side activation rankings. No general comparison orders their $K$ values. The arbitrary-profile sharp coefficient is also open for a diagonal population with a growing fraction of increasingly perfect partial vertices when its missing neighborhoods spread outside the patch and available signed diffuse estimates fail. [Regimes and obstructions](REGIME_COVERAGE.md)

## Delayed perfect clones and arbitrary degree distributions

The same upper **on the sum** in (R) holds when the degree margin is removed. The proof tracks the stopping law $H(x)$ of the $A$ radius at the first positive $B$ contact of a root on the limiting face. Write $w=2Y_*-b$, $v_*=b-Y_*$. The additional terms in the upper on $K$ are $\int(v_*H+wH^2/2)dx$; the direct coefficient loses at least that same quantity. This gives the preceding value upper with a uniform absolute $o(t^2)$ for every varying $A$-neighbor law at core splits tending to $\alpha_*$. It covers arbitrary admissible exceptional originals for the upper and independent populations for the matching construction. Full larger-side-neighbor roots can be absorbed first. At mean deficiency tending to zero this remainder can exceed the putative edit penalty; (T) and (M) control many of these cases directly. For original neighbors on $B$ whose degree tends to zero, a separate pre-contact estimate gives the limiting empty-root bound. [Stopping-time cancellation](CLONE_STOP_CLOCKS.md) · [Low-degree transition](LOW_DEGREE_TRANSITION.md)
