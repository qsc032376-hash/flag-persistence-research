# Main statements for independent review

Normalize unordered pair mass by the square of the population.
An original earns credit at an insertion if it is already present
and in no triangle after the insertion, including its own insertion.
For $N$ vertices divide the number of successes by $N^4$. The finite
post-state score is $q_N$. In the limit write $q(W,\pi)$ for
the designated score on one admissible history over a triangle-free
prefix $W$, $V_W$ for its optimized envelope, and $C$ for the
unrestricted supremum. Write $h=\int W/2$, $f(x)=\int W(x,y)\,dy$,
$\sigma=h-\int f^2$, $V=\int f^2-4h^2$, and $s=D_*(W)$ for minimum
unordered edit to a spanning biclique of smaller size $\alpha_*$.
Use $B_*=\max F$ for the biclique benchmark, with
$.04372729422144104836<B_*<.04372729422144104837$.

## I. Five classes and a neighborhood

For **every** chronological extension of **every** realization with
the prescribed block degrees of [M11](FIVE_CLASS_CORE_BUDGET.md),
$$
 q(W,\pi)\le V_W\le .04362466731252869314 .
$$
For any triangle-free prefix within rectangle cut distance
$2\cdot10^{-8}$ of such a realization, $V_W\le .04372603$.
No assumption of bipartiteness on the perturbed prefix is necessary.
See [H21](FIVE_CLASS_THEOREM.md) and [the ball proof](FIVE_CLASS_NEIGHBORHOOD.md).

The main new inequality is (1)–(4) of [M14](BILATERAL_CONCENTRATION.md).
Large internal degree restricts a row to the opposite exceptional
columns. Above a second threshold at least one ordinary internal
neighbor also restricts the row. The smaller of these bounds can be
paid at each degree threshold on the same actual active set. Apply
[M15](SEVEN_REGION_CLOCKS.md) with both priority tails and signed
fill costs. No stationarity hypothesis is used in I.

## II. Additional arbitrary-order exclusions

* The entire density range $h\le.2001$ has $V_W\le.043726$ by
  [degree histories](DEGREE_HISTORY.md) with the previous low bound.
  [Nine closed variance strips](GLOBAL_ROUND4.md) admit $V_W\le.043727$.
* In the common Focus intervals of $h,\sigma$ one has the upper
  $.044925594230780495$ [without further assumptions](FOCUSED_HISTORY.md).
  It drops below $B_*$ on either of the [extended tail tests](FOCUS1_ROUND4.md),
  on the [projected residual case](FOCUS3_ROUND4.md) and under the
  explicit [Focus 2 deletion and orientation tests](FOCUS2_COMPLETE.md).
  The full intervals remain open.
* [The two-root recurrence](TWO_ROOT_RECURSION.md) is exact at fixed
  finite induced order. [Shared-slot prices](SHARED_WITNESS_DUAL.md)
  and agreement of the projected contact clocks give finite strict
  improvements. [The four-label discount](FOUR_LABEL.md) gives
  a separate positive saving on the five-class family in the limit.

## III. An exact equality classification

Let $a=\alpha_*$, $r=(1-a)/(2a)$, $h_c=r(1-r)$ and
$s_0=(1-4a)h+a(1-a)$. For $h\ge h_c$ equality $s=s_0$ holds
exactly for balanced bipartite kernels of constant degree $2h$,
plus at $h=h_c$ the complete biclique of masses $r,1-r$.
For $h\ge .226$ one has
$$
 s\le s_0-\min\{.0004,aV/h\}.
$$
See [M19](EDIT_EQUALITY_CLASSIFICATION.md). This theorem has no
chronological or extremality hypothesis.

## IV. Global optimizers

For the retained profiles and arbitrary perturbations specified
in [H23](GLOBAL_VARIATIONAL_RIGIDITY.md), including the larger cut
ball of radius $10^{-6}$, $V_W\le C-.000005$. This is a different
comparison from I. More generally, at global attainment a deletion
of mass $e$ leaving induced upper $U$, removing original mass $P$
of which $I$ is internal to the deleted set, must satisfy
$$
 (1-e)^4U\ge(1-4e)C+P^2/2+hI .
$$
The prefix polynomial counts two deleted labels on different edges
and on the same edge with their actual multiplicities. The inequality
already excludes [13 further candidate boxes](GLOBAL_CANDIDATES.md)
if the last two positive terms are dropped. The [joint root tests](ROOT_STATIONARITY.md)
give additional necessary conditions. The implication from attainment
to zero one-edge-triple mass is [open](ZERO_DEFECT_THEOREM.md).
