# Review summary

**J1 is open.** The exact signed correction is now a static
optimization over conflicting slots at fixed death ranks. Global
extremality imposes additional joint capacity and root constraints.
We do not have a uniform upper for this correction at positive edit.
The [window theorem](SINGULAR_CLOCK.md) adds a necessary single-leg
witness condition on the entire death measure, including singular times.
See [theorems](MAIN_THEOREMS.md), [open lemma](J1_FRONTIER_ROUND6.md)
and [the 25 task records](TASK_LEDGER.csv).

## What closed

* E6 global IDs **55, 59, 62** have the all-order upper .043726,
  strict margin greater than .00000129422144104836. ID 5 is
  inherited. [Continuous proof](GLOBAL_RECERTIFICATION.md).
* The Round V bilateral H0L construction and an explicit continuous
  region, including independent variation of five parameters by
  .00005 at the stated split and total omission, have all-order
  upper .043723562578726. The benchmark margin exceeds .00000373.
  [Domain and proof](FOCUS2.md#3-a-uniform-bilateral-exclusion-in-h0l).
* Focus 2 signatures L0S and L1S are excluded for arbitrary suffixes.
  H0S and H1S are additionally excluded for global attainment.
  [Eight signatures](FOCUS2_SIGNATURES.csv). Each old signature
  has a binary witness, and the twelve exhibited old candidates
  are all excluded by the new tests. Realizability of the new
  residual domains remains undecided.
* Two [subdomains of 66](ROW66_ROUND6.md) have upper .043702.
  Focus 1 and 3 gain the low-tail and applicable low-pivot tests
  in [the common proof](FOCUS2.md).

## Counts by original ID and scope

| Cover | Round V | Round VI | Requested ceiling |
|---|---:|---:|---:|
| E6 rows, arbitrary suffix | 51 | 48 | 40 |
| E6 rows, global attainment | 39 | 36 | 25 |
| Edit boxes, arbitrary suffix | 416 | 394 | 300 |
| Edit boxes, global attainment | 403 | 377 | 250 |
| Open Focus rows | 3 | 3 | 2 |

Every requested count ceiling remains unmet. The covers overlap and
the global population is nested inside the all-order population.
One cannot add the reductions. [E6](certificates/e6_round6.csv)
retains $10^{-3704}$. The first density and defect pass removes
11 source boxes in both scopes, leaving 405 and 392 in
[v5](remaining_boxes_v5.csv). The nine [endpoint tests](ENDPOINT_DUAL.md)
on 42 closed density slabs then remove another 11 and 15 respectively.
[Final IDs, intervals and decisions](boxes_final.csv) preserve the
first-pass columns. Use final_all and final_global for counting.
The four supplementary global-only closures record dual feasibility
slack. This quantity does not measure distance below $B_*$.

## Proof and computation

The all-order upper on $C$ is now .044831038869781378.
The [ranked coefficient](SHARP_RANKED.md) is sharp locally through
.004. Its global fallback .0033 improves the parent .000008.
These ranked constants cannot be applied directly to $V_W$.
[Strict separation](COUNTEREXAMPLES.md) includes every incomplete
proper bipartite designation of positive density.

The [integer cross-check](certificates/dual6.log) matches 399
finite prefix optima by an independent chronological recurrence.
Across 20,604 rankings, 5,316 have a strict difference from a
separate-slice relaxation. The continuous obstruction is proved
analytically in [§7](DEATH_RANK_DUAL.md). The same reader checks
[the reserve price](RESERVE.md) against all subpromotions on its
test masks. [Clock controls](certificates/time6.log) include the
disconnected and connected old counterexamples. The terminal and
three-set calculations are reported in [the terminal receipt](certificates/variation6_terminal.log)
and [the variation receipt](certificates/variation6.log).

These are designated results. The [audit](PROOF_DEPENDENCIES.md)
separates the optimized full-free-graph transfer from the invalid
arbitrary-prefix Betti inference. No Lean verification is claimed.
