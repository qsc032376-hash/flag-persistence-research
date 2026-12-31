# Reusable results through Round X

This is a dependency guide. Follow the links for the precise
quantifiers and endpoints. The first two entries refer to the
pre-numbered contacts work and the refinement. The conventions
for the limit and the two different envelopes are in
[the representation audit](../round-6/PROOF_DEPENDENCIES.md).

Use unordered pair mass, a triangle-free designated graphon $W$,
degree $f$, $h=\int f/2$, $\sigma=h-\int f^2$ and prescribed
edit $s=D_*$. A history has score $q$, the fixed-prefix
envelope is $V_W$, the unrestricted supremum is $C$. The
[complete split](../../BIPARTITE_OPTIMUM.md) at smaller mass
$a$ gives $F(a)$ with unique maximum $B_*$ and
[certified lower](../../e6-final/BENCHMARK.md)
$B_-=.04372729422144104836$. Use all-order bounds directly
against $B_*$, and necessary conditions at global attainment
only against $C$. No argument below assumes their equality.

## Structural inputs

1. **Contacts.** [The activation inversion and pool splitting identity](../contacts/CONTACT.md)
   prices a single two-sided order against $F$. With $a$ in
   $[.42,.5]$ and both relative caps at most .05 it yields
   $q\le F(a)-D^2/2-D^3/(6a^2)$ for missing cross mass $D$.
   H50 uses the inversion and splitting parts on a comparator
   with the exterior first. The separate [codegree capacity](../contacts/RANK.md)
   feeds [peeling](../contacts/CORE.md), with the strict
   minimum-degree input specified there.
2. **Refinement.** [Caps](../refinement/asymmetric_caps.md)
   extend the same contact conclusion to .10. [Concentration](../refinement/NONUNIFORM_CONTACT.md)
   gives a centered-moment alternative under its own cut
   conditions. [Staged removal](../refinement/CORE_OPTIMIZATION.md)
   and [anchored extension](../refinement/EXTENSION.md) give
   respectively $>.55433$ and $\ge.6175$ retained mass for
   competing sequences, with different degree guarantees.
   The structural cuts do not automatically meet the contact caps.
   The [edit barrier](../refinement/PIVOT.md) and [small defect test](../refinement/STRATA25.md)
   remove, in particular, $s\ge.147588$ and
   $0< s,\ \sigma\le s^2/4$, using the inherited low-density bound.
3. **Concentration and projections.** For $h\ge.24007$ the
   [dense extension](../round-3/CORE_HOLE_BRIDGE.md) improves
   retained mass to .953 but guarantees only relative minimum
   degree .278. [Gram residuals](../round-3/GRAM_RESIDUAL.md)
   price several means against one variance. [The edit envelope](../round-3/GLOBAL_RECERTIFICATION.md)
   has a density threshold and [R4 equality classification](../round-4/EDIT_EQUALITY_CLASSIFICATION.md).
   [Trim bounds](../round-3/CONSISTENT_CLOCKS.md) depend on
   actual internal radii and outstanding holes. H50 rederives
   the particular bound it uses.

## From histories to prices

4. **Layers and positive perturbations.** [R4 layers](../round-4/BILATERAL_CONCENTRATION.md)
   combine thresholds on both sides at a single selection.
   [The signed clock](../round-4/SEVEN_REGION_CLOCKS.md) then
   integrates rates on one path, excluding the original five-class
   example. [Four labels](../round-4/FOUR_LABEL.md) give at most
   two successes per unordered four-set. This feeds H53 cut balls.
   [Deletion at an extremum](../round-4/GLOBAL_VARIATIONAL_RIGIDITY.md)
   gives a different, global-only comparison.
5. **Two kinds of optimization.** [Positive deletion](../round-5/UNIFORM_DELETION.md)
   permits an arbitrary initial score and one common density tilt
   of the deleted population. It controls $C-q$ and feeds R7–R10
   deletion tests. [Population stopping](../round-5/MULTIROOT_ATTACHMENT.md)
   instead controls $q$ itself in specified core and exterior bands.
   [The ranked stability comparison](../round-5/ZERO_DEFECT.md)
   is restricted to endpoint activation. Its gap cannot be
   applied to [an arbitrary optimum](../round-5/COUNTEREXAMPLES.md).

6. **Full comparison.** The [death-rank theorem](../round-6/DEATH_RANK_DUAL.md)
   assigns a uniform rank to originals and a price to each suffix
   pair. Feasibility retains almost every triple inequality.
   At a fixed rank the two-leg demands conflict on the same
   slots. The [singular clock](../round-6/SINGULAR_CLOCK.md)
   treats the whole death measure. [Ranked stability](../round-6/SHARP_RANKED.md)
   controls the endpoint part only. [Limits of reconstruction](../round-6/COUNTEREXAMPLES.md)
   preclude a universal reduction to clean histories.
7. **Capacity and terminal color.** [R7 routing](../round-7/CAPACITY7.md)
   allows shared event capacity. [The terminal cut](../round-7/ODD7.md)
   colors the last .0328 of original deaths at global attainment
   when $h\ge .24007$. The late pentagon there excludes using that
   conclusion on every suffix. [The contact cells](../round-7/FOCUS7_CLOCK.md)
   enforce both internal counts and one actual fill process.
   [Tail deletion](../round-7/FOCUS7.md) combines them with R5.
8. **Boundary cases.** [Exact omission profiles](../round-8/HOLES8.md)
   and [a connected obstruction](../round-8/HOLES8_BOUNDARY.md)
   distinguish loss from the full proper completion and shortened
   Hall targets. [Common demotion](../round-8/DOUBLE8.md)
   need not remove [compulsory double witnesses](../round-8/DOUBLE8_EXAMPLE.md).
   Use [odd-edge routing](../round-8/ODD8.md) on the R7 terminal
   coloring at attainment. [Marked contact grids](../round-8/CORRELATED8.md)
   support large caps for proper inputs or after demotion,
   and [the strict-tail conditions](../round-8/TAIL8.md) apply
   only to the specified global candidates.

9. **Full completion loss and common prices.** [Proper comparison](../round-9/HALL9.md)
   retains $F(a)-Q^+_r$. [The alternate cut](../round-9/COMPLETION9.md)
   handles a complete near-optimal core with $0<e\le10^{-9}$
   and a linear bound on exterior incidence. [The absolute clock](../round-9/TAIL9.md)
   and [nine-band selection](../round-9/JOINT9.md) serve different
   scopes. The latter tolerates an unrestricted row tail at
   a .045 column cap under its mean and aspect conditions.
   [Early routing](../round-9/ODD9.md) and [joint root exchange](../round-9/SWAP9.md)
   hold on one chronology.
10. **Combining the tools.** [H49](BILATERAL10.md) combines R5
    reweighting with R9 signed clocks on a retained cut. [H50](COMPLETION10.md)
    combines activation, trim, fill and R9 alternate completion.
    [H51](MATCH10.md) links R6 slot duality to R9 odd routing,
    with [all-order applications](MATCH10_BOXES.md).
    [H52](EXCHANGE10.md) uses the same matching and constructs
    a deviation, then uses root stationarity. [H53](FOCUS10_CLOCK.md)
    combines R4 degree layers and R9 clocks with H51 protection.
    H53 has a second all-order proof without the matching step.

## Reuse rules

* The role of a cut is part of the hypothesis. A proper cut, an
  arbitrary diagnostic cut, a maximum-degree neighborhood and a
  late coloring need not coincide. A normalized retained aspect
  is taken **after** deletion. Relative tail fractions and whole
  masses differ by a side length.
* Share the clocks as well as total mass. Take a maximum of valid
  lower charges on the same resource unless there is a proof for
  their sum. The terminal price move and the score bound may use
  different weights. The former changes the vertex measure.
* [The residual problem](J1_FRONTIER_ROUND10.md) is global
  rigidity. The [Betti bridge](../../BETTI_BRIDGE.md) uses a
  full free graph or a uniform theorem. Its double star blocks
  a general inference from a chosen smaller designation.
