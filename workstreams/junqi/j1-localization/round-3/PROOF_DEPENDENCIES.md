# Review order and assumptions

The parent is [PR 22, b3634cc](https://github.com/qsc032376-hash/flag-persistence-research/tree/b3634cc0da86890dc4104a84860565f9553e7a5d/workstreams/junqi).
The following are Git tree identifiers for the six input directories.

| Directory relative to Junqi | Frozen tree |
|---|---|
| j1-localization/refinement | 56a3c2a9a69b3182319c85ce0f325fa09a31c533 |
| j1-localization/contacts | 45530775528a7b9602de1ad0a5f930f4ee90955d |
| j1-localization/continuation | b0adcc5f062f7f96230eafe2a9dfdf4c694953d1 |
| j1-localization/residual | 51d662a7992f14e2a3b744877428a0294aef8784 |
| e6-chain | 4584323e10d021d91cbb47b1c71eb971eb563603 |
| e6-final | d365a6c4f658bdc60e31007848d896922bb00042 |

At the remote check main was 71036c764f99aa60d2a8d06b163fe7d43e3fb553.
Other contributors' work was used for comparison. In particular:

* [Sicheng 994566d](https://github.com/qsc032376-hash/flag-persistence-research/tree/994566d1b464eaa609271013f488902e7e8933c7/workstreams/sicheng/lxxvi-j1)
  uses a different $s$ in the joint estimate. [Midscale f00e226](https://github.com/qsc032376-hash/flag-persistence-research/tree/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1)
  includes oriented contact, support and restart results. The
  last kind of test can require proximity to the true supremum.
  We do not use this as an arbitrary-order benchmark estimate.
* [Junrui 7088737](https://github.com/qsc032376-hash/flag-persistence-research/tree/7088737fd5345fe6c5832e25c30c0a2b9af93290/phases/persistence_phase73/junrui-def)
  retains labelled finite graphs and checks shared states. H16
  projects to root paths after pricing each common lost comparison.
  H19 retains a monotone majorant of the original high-tail volumes.
* [Youyang 8062aba](https://github.com/qsc032376-hash/flag-persistence-research/tree/8062abac0d911696285a2959bd60bb2aff13e2d5/workstreams/youyang/adaptive-defect-structure)
  treats overlapping defects and path losses. The present core moment
  and contact estimates have their own restrictions. They neither
  add unrelated order losses nor require any reported tree examples.

## Inputs to check before using the results

1. [Marked laws, Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
   supplies compactness, the fixed-prefix envelope and realizing
   samples. It uses dissociated exchangeable-array representation
   and graphon sampling. Theorem 2 is needed only for the last
   binary maximizer reduction. [Prescribed edit](../LOCALIZATION.md)
   uses fractional cuts and common pullbacks. [Profile optimization](../../BIPARTITE_OPTIMUM.md)
   and [the split bounds](../../effective-local-radius/SPLIT_CURVATURE.md)
   give the enclosed constants and $\ge.2116$ quadratic loss on
   $[.42,.5]$. The numerical receipt in L16 checks only the
   indicated evaluations, with the curvature proof upstream.
2. [H16 decomposition](ATTACHMENT_DECOMPOSITION.md) and
   [slot capacities](FIRST_DEATH_CHARGING.md) are finite counts.
   The order-free form uses [star counts](../residual/heavy/README.md).
   Check [H16 §3](JOINT_ATTACHMENT.md) with both positive and
   negative deviations around the edge-biased mean. The
   [10% cap theorem](../refinement/asymmetric_caps.md) is an
   **analytical input** to this application, H18, M06 and the
   low-contact part of H17. Its scalar receipts do not prove its
   continuous inequalities. [Tail integration](TAIL_CONTACT.md)
   only needs the induced cap after deleting both high tails.
3. H19 and H17 use [the clock identity](../contacts/CONTACT.md),
   [the active strip prices](../refinement/asymmetric_caps.md),
   [H14 rounding](../refinement/THREE_CLOCK.md) and
   [the trim argument](../../e6-chain/tail/README.md).
   Check (3)–(5) of [the layer argument](CONSISTENT_CLOCKS.md),
   then the signed rates and interpolation of
   [the potential](MOMENT_POTENTIAL.md). H17 imports only scalar
   primitives of the H19 program, with a different fill partition.
   The identity concerns post-insertion designated lifetime. Finite
   cap bounds use the $h/(2n^2)$ self correction on integral cuts.
   Sampled overlaps vanish in limiting conclusions.
4. M05 and M10 use [the template bound](../refinement/CORE_OPTIMIZATION.md)
   and Jin's strict theorem at $k=9$ as given in
   [Theorem A](https://arxiv.org/abs/1001.2070).
   [H20](MULTI_PROJECTION.md) instead uses Mantel and a single
   square. In [M10](GLOBAL_RECERTIFICATION.md) verify the separate
   maximum-degree argument for $q_{\rm side}\ge.61$ **before**
   applying the rational slab calculation, including the exact
   threshold $h_c$. The contradiction for $h<h_c$ is to the
   universal edit inequality alone. [M09](FINITE_TYPE_REDUCTION.md)
   gives an explicit error and cannot replace strict faces by
   unexpanded sampled ones.
5. The [710 source boxes](../refinement/JOINT_MOMENT_EDIT.md)
   are supersets under that note's assumptions. In particular
   [the earlier cover](../continuation/COVER.md) depends on
   [the small entry threshold](../continuation/ENTRY.md)
   and the analytical reductions listed in [the upstream map](../refinement/PROOF_DEPENDENCIES.md).
   The structural eliminations inside each box stand separately.
   [The E6 chart](../../e6-final/domain/README.md) and
   [its ledger](../../e6-chain/ledger.csv) retain all constraints
   and their own exact floor. The original G23 and small-$R$
   tests in the combined Focus 2 table use the prior
   [degree extraction](../refinement/FOCUS_INTRINSIC.md) and
   [tilt argument](../refinement/FOCUS_TILT.md).
6. [L20](FRONTIER.md) extends the
   [root test](../../asymptotic-rigidity/STRUCTURAL_LEMMAS.md).
   Only globally maximizing laws obey the proposed reweighting
   necessities by this proof. The assertion about zero triple
   mass is open. The [Betti bridge](../../BETTI_BRIDGE.md) is
   background. No fixed-prefix Betti conclusion or new field
   comparison is used.

The branch supplies analytical arguments for review and exact
computational receipts. It presupposes the cited results with
their hypotheses. No script independently proves the analytical
inputs, and no Lean kernel checks are asserted.
