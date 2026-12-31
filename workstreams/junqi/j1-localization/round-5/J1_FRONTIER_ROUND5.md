# The residual mathematical question

**Current status.** No proof of $C=B_*$ or of the zero-defect
implication is claimed. The following sufficient question is about
time labels. It contains no unknown comparison with an optimal score
on a retained subproblem.

Take a globally maximizing binary triangle-free designation with an
attaining deterministic order on an atomless extension. Suffix
births $b$ use unordered mass, zero on originals. For an original
pair define its horizon
$$
 D_{xy}=\operatorname{ess\,inf}_z\max(b_{xz},b_{yz}),\qquad
 T_x=\operatorname{ess\,sup}_{y:\,W_{xy}=1}D_{xy}
$$
with zero on an empty fiber. By [H28 (8)](ZERO_DEFECT.md) every
suffix pair satisfies $b_{xy}\le\max(T_x,T_y)$ almost everywhere.

**A sufficient missing lemma.** Does every globally maximizing
binary prefix admit an attaining presentation in which
$b_{xy}\ge\max(T_x,T_y)$ almost everywhere on the suffix?

The ranked theorem would apply immediately. The same statement
without global maximality is [false](COUNTEREXAMPLES.md). A weaker
route would compare two measurable quantities on an attaining
presentation. Order vertices by $T$, using private uniform ties.
For a suffix event, advancing it ahead of its endpoint horizons
earns the difference between the two survival levels. Against
this count the original mass with both endpoints later in the
vertex ranking which is already dead by that horizon. Integrate
the two quantities over the *same* suffix events. Their exact
difference is the signed correction at the end of H28 §6.
At a positive-edit maximizer it must be at least
$\min(.000002,G(D_*))$ by §7. A strict upper below this quantity
on some attaining presentation for each such prefix would suffice.
No assumption that the two events are independent is warranted.

An alternative split of the work is to rule out high premature
incidence at a nonbipartite maximizer, and separately prove that
internal advance in an incomplete bipartite maximizer cannot pay
[H28 (11)](ZERO_DEFECT.md). The additional hole-position term
there survives even when the total deficit is small. The
[pair diagonal](PAIR_BOUND.md), simultaneous stationarity and
[per-cut reconstruction](ZERO_DEFECT.md) can all be tested on the
same history. No one of them currently supplies the comparison.

For parameter-specific work the [Focus complement](FOCUS2_CLOSURE.md),
[E6 ledger](certificates/e6_round5.csv) and [outer cover](remaining_boxes_v4.csv)
are separate projections. Unsupported parts of one projection cannot
be counted as exclusions in another. See [M30](PROOF_DEPENDENCIES.md)
for the exact route from the missing lemma to the annular gap.
