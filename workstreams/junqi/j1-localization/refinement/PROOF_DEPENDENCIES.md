# Review order and dependencies

## Frozen comparisons

The parent is [Junqi eed5398](https://github.com/qsc032376-hash/flag-persistence-research/tree/eed53981e4fb8db5e17996def0e1df360cc8ce0a/workstreams/junqi/j1-localization).
The two independent comparisons were read at
[Sicheng 994566d](https://github.com/qsc032376-hash/flag-persistence-research/tree/994566d1b464eaa609271013f488902e7e8933c7/workstreams/sicheng/lxxvi-j1)
and [midscale f00e226](https://github.com/qsc032376-hash/flag-persistence-research/tree/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1).
The first uses $s$ for a square root in §1. Here $s$ always
means prescribed edit in the moment-edit results. The second
already has three-clock, support and capped sharp-profile bounds.
In particular its round 3 Focus cut requires an aspect in
$[.495,.520]$ and a directional .96 incidence hypothesis. The
new three-clock lemma uses an extracted smaller side near .457
and a different pair of caps. The new .10 bound does not
supersede the sharper small-cap cubic under narrower assumptions.
The inherited 5% contact proof credits the original support
arguments. No comparison here imports a relative-to-global-optimum
constraint as a universal upper below $B_*$.

## Analytical inputs

1. [Graph-limit reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md),
   Theorem 1, supplies sampling, marked compactness, realization
   and the envelope at fixed prefix limit. Its Theorem 2 is used
   only for the optional reduction of a global maximizer to an
   indicator in the frontier. [Prescribed edit](../LOCALIZATION.md)
   supplies nesting, parity and the fractional convention.
2. [Biclique optimum](../../BIPARTITE_OPTIMUM.md) and
   [split curvature](../../effective-local-radius/SPLIT_CURVATURE.md)
   supply $F,B_*,\alpha_*$, endpoint slope, global loss and the
   rational enclosures. The corrected finite convention on
   integral cuts in the contact proofs subtracts $h/(2n^2)$.
3. [Levels](../../e6-chain/levels/README.md) gives low-density and
   high-defect ceilings including the small-density static comparison.
   [RANK](../contacts/RANK.md) gives the first-death integrals.
   [CORE](../contacts/CORE.md) supplies the fixed deletion analysis
   and the distinct application to full free graphs from Betti
   orders. H12 uses Jin's strict finite theorem for $k=3,9$
   (see [Theorem A](https://arxiv.org/abs/1001.2070)).
   Its staged and second-pass conclusions do not treat arbitrary
   Betti prefixes. See [Betti bridge](../../BETTI_BRIDGE.md) for
   the field-uniform interface.
4. [CONTACT §1](../contacts/CONTACT.md) and the
   [rank identity](../ranks/README.md) supply the chronology
   decomposition, finite interpolation and marked interpretation.
   The state inequalities use the [two trims](../../e6-chain/tail/README.md).
   [Four-label counting](../contacts/FOCUS.md) bounds exceptional
   comparisons. The new two-dimensional proof uses both split
   and inversion debits. The three-dimensional proof starts from
   the original identity again, with its own inversion debit.
   Their numerical margins cannot be added.
5. [Heavy deletion](../residual/heavy/README.md) equations (2)–(9),
   [its clock proof](../residual/heavy/CLOCKS.md), and
   [annular split loss](../ANNULI.md) are inputs to the quarter
   criterion. In the new proof the sorted degree inequality is
   aggregated before root grades are used. Each retained price
   is used once. One-root allowances are weighted by $c^3/n$.
   The [existing annular cover](../continuation/COVER.md) and
   [entry proof](../continuation/ENTRY.md), including its cited D
   inputs, are used to specify the residual domain. They are not
   assumptions of the new clipped pivot or quarter criterion.
6. [Canonical cuts](../../e6-final/domain/README.md),
   [lower edit](../slopes/README.md) and [low-S](../low-S/README.md)
   give the chart and Focus localization. The pivot in the
   clipped inequality need not be a maximum-degree pivot.
   Only the latter defines the original chart coordinates.

## Where to check the new arguments

| Question | Proof | Exact receipt |
|---|---|---|
| Does changing the cutoff invalidate the homomorphism input? | [Staged slabs and folds](CORE_OPTIMIZATION.md) | [Fixed quadratures and changes](core_optimization.log) |
| Does restoring a mixed label preserve the cut? | [Extension (2)–(3)](EXTENSION.md) | [Cauchy checks](extension.log) |
| Can weighted degree tails violate the bare moment test? | [Nonuniform contacts](NONUNIFORM_CONTACT.md) | [Examples](nonuniform_contact.log) |
| Is a fill debit reused? | [Active estimates and potential](asymmetric_caps.md), [mixed alternative](raised.md) | [Grid](asymmetric.log), [mixed prices](raised.log) |
| Are closed continuous cells covered including simultaneous clocks? | [Third clock](THREE_CLOCK.md) | [Two mean bands](three_clock.log) |
| Is the edit projection a true minimum? | [Projection proof](FOCUS_TILT.md) | [Target and witnesses](focus_tilt.log) |
| Are low-degree contacts counted on their actual star? | [Intrinsic strip](FOCUS_INTRINSIC.md) | [Endpoint proof and two examples](focus_intrinsic.log) |
| Which chart portions are left? | [Joint proof](FOCUS_JOINT.md) | [Chart checks](focus_joint.log) |
| Does the pentagon example optimize over fractional cuts? | [Sharpness](repair_constant.md), [cut ball](PENTAGON.md) | [Exact prices and assignments](pentagon.log) |
| Is the pivot calculation continuous in density and degree? | [Pivot](PIVOT.md) | [Rational bounds](pivot.log) |
| Does quarter-defect keep the signed price and the initial savings? | [Greedy proof](STRATA25.md) | [734 cells](strata25.log) |
| How is edit coupled to the initial deleted sets? | [Tilt](TILT.md), [intersection](JOINT_MOMENT_EDIT.md) | [Ten bands](tilt.log), [outer ledger](joint_moment_edit.log) |

The offline replay checks arithmetic, table integrity and inherited
regressions. Its transcript hashes are for comparison. It does
not verify the analytical proofs, imported literature, or all
older computations by itself. No Lean formalization is asserted.
