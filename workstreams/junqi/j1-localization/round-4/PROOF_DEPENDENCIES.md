# Audit order and exact inputs

Base [PR 23](https://github.com/qsc032376-hash/flag-persistence-research/pull/23)
at 4eff95a538657131b919920a68b2f43a04f400ff, Round III tree
36dbf6525e831d9a6663a5b3cd422d9116c35c45. For earlier trees use
[the inherited pins](../round-3/PROOF_DEPENDENCIES.md), including
[PR 22](https://github.com/qsc032376-hash/flag-persistence-research/pull/22)
at b3634cc. At the comparison check main was 71036c7, Sicheng's
J1 and midscale were 994566d and f00e226, Junrui's joint branch
7088737 and Youyang's adaptive branch 8062aba. Their interfaces
are unchanged from the pins. This work changes only Round IV.

## Read in this order

1. **Object and attainment.** [Marked representation, Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
   gives closure of the laws, compact attainment, conditional
   independence and finite realizations. The external inputs
   are dissociated exchangeable-array representation and graphon
   convergence and sampling. For a supremum over orders on a
   fixed prefix use a common pullback retaining all test colors.
   [Theorem 2 audited here](ZERO_DEFECT_THEOREM.md) supplies the
   support penalty and a deterministic binary maximizer reduction
   when needed. The support penalty is unnecessary for H21.
   [Prescribed edit continuity](../LOCALIZATION.md) is used for
   the annulus and target projections.
2. **Split.** [The biclique profile](../../BIPARTITE_OPTIMUM.md)
   gives the ordered reference and monotonicity. The
   [rational series](../../effective-local-radius/SPLIT_CURVATURE.md)
   and its [certificate](../../effective-local-radius/curvature_certificate.json)
   give the enclosures on $\alpha_*,B_*$ and the .2116 split bound
   where used in H17. The new profile receipts evaluate $F$ at the
   three distinct left endpoints and on the normalized core.
3. **Clock estimates.** Read [CONTACT §1](../contacts/CONTACT.md)
   for disjoint inversion and split costs, then
   [H14](../refinement/THREE_CLOCK.md) and
   [H19](../round-3/CONSISTENT_CLOCKS.md) for selected and active
   strips. Check the H19 $k<c<2k$ interpolation on the normalized
   active set and the full signed upper in [H17](../round-3/FOCUS2_CLOSURE.md).
   The plateau and descending parts of each inversion are disjoint.
   [M14](BILATERAL_CONCENTRATION.md) and [M15](SEVEN_REGION_CLOCKS.md)
   justify the new cell operations. The DP checks a directed
   supersolution on closed cells. The continuous interpolation
   and marked transfer require these proofs. The [.10 theorem](../refinement/asymmetric_caps.md)
   is needed for M11 and inherited subtests, independently of
   the main H21 path bound.
4. **Attachment.** [H16](../round-3/JOINT_ATTACHMENT.md)
   and [the retained count](../round-3/ATTACHMENT_DECOMPOSITION.md)
   use the induced history and the one-root star bound. M12–13
   replace individual projected paths by pairs, with unit capacity
   checked separately on each lost core comparison. The independent
   [four-label argument](FOUR_LABEL.md) is an alternative estimate.
   Do not subtract it again from H21. [M05](../round-3/CORE_HOLE_BRIDGE.md)
   gives mass .953 and relative degree .278 on the Focus intervals.
   Its proof uses the [peeling template](../refinement/CORE_OPTIMIZATION.md)
   and Jin's strict theorem at $k=9$ as quoted
   [here](https://arxiv.org/abs/1001.2070). It gives no small cap.
5. **Charts and history.** [The domain](../../e6-final/domain/README.md)
   and [source ledger](../../e6-chain/ledger.csv) retain all pivot
   constraints. The first eight Focus tests have the
   [Round III sources](../round-3/focus2_remaining.csv), including
   [intrinsic localization](../refinement/FOCUS_INTRINSIC.md) and
   [the residual test](../refinement/FOCUS_TILT.md).
   [Edge allocation](../../e6-chain/EDGE_PRICE.md),
   [reciprocal moments](../../e6-chain/MOMENT.md) and
   [Levels](../../e6-chain/levels/README.md) are the inputs to
   [M20's price](DEGREE_HISTORY.md) and [its Focus application](FOCUSED_HISTORY.md).
   The former strengthens the late price. The latter combines it with
   an ordinary-row coefficient on disjoint rank bins. No structural
   impossibility follows from either score estimate.
6. **Outer cover.** The [original 710 oversets](../refinement/JOINT_MOMENT_EDIT.md)
   are conditioned on the earlier localization, including
   [the positive entry floor](../continuation/ENTRY.md),
   [pivot cover](../continuation/COVER.md), variance and strata
   tests listed there. Use [Round III M10](../round-3/GLOBAL_RECERTIFICATION.md)
   and the [parent ledger](../round-3/remaining_boxes_v2.csv) before
   [M19](EDIT_EQUALITY_CLASSIFICATION.md) and [M20](GLOBAL_ROUND4.md).
   Check the large retained-side case separately at the exact
   critical density. Check [TILT](../refinement/TILT.md) at zero
   multiplier for ID 355. The 13 IDs in [the supplement](GLOBAL_CANDIDATES.md)
   use a first variation only for global attainment, after applying
   all earlier exclusions. No subbox count is added to E6 counts.
7. **Variations.** For bounded vertex reweighting the old comparisons
   survive in sampled orders. Use [the prefix polynomial](GLOBAL_VARIATIONAL_RIGIDITY.md)
   and [the matrix test](ROOT_STATIONARITY.md). Global-only
   contradictions compare with $C\ge B_*$. A global necessary
   inequality cannot be imposed on arbitrary fixed orders.

## Replays and review boundary

The full Round III replay with its six parent replays was run against
the pinned checkout. The final nine lines agreed with the parent
transcript. [The Round IV driver](replay.py) recomputes all new
transcripts, including imported arithmetic and Light checks. Additional
cross-checks included a separate reading of the layer, signed clock,
deletion, support, reciprocal-price, edit equality and box arguments.
The numerical programs certify the stated inequalities on their exact
inputs. They do not check arbitrary measurable functions or formalize
the proofs in Lean. See [the corrections and open assumptions](PROOF_GAPS.md).
