# Quantitative repair of the zero-pivot boundary

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: 1f21c6fd73d29c4eae237c66bad3b79a2d2db9ad.
This extends Theorem T rather than repeating its boundary classification.

## Theorem U (PROVED): an explicit repair bound

Let H be a finite simple triangle-free graph with uniform vertex weights,
or a finite triangle-free template with nonnegative vertex weights summing
to one. Let h>0 be unordered edge mass. Use f, K, i=h-Kf,
R=E[i(h-i)], and labeled induced densities t4,t22 from MOTIF_BOUNDARY.md.
Let delta be the minimum unordered pair-edit mass from H to a complete
biclique plus isolates on the same weighted vertex set. The two part
sizes are unrestricted; empty parts are allowed. This delta is NOT the
prescribed-size spanning-biclique distance s=D_*.

For each positive-weight ordered original edge uv set

    A=N(v), B=N(u), C=V(H) minus (A union B),

and let e(u,v) be the pair-edit cost to the complete biclique on A,B,
with C isolated. If e_min is the least of these costs, then exactly

    sum_(ordered uv in H) w_u w_v e(u,v) = 3t4+t22/2.       (U1)

Consequently

    delta <= e_min <= (3t4+t22/2)/(2h)
                    <= 3(t4+t22/2)/(2h)
                    <= (3/2) sqrt(R/h).                    (U2)

In particular R>=4h delta^2/9. For C0=833/200,
lambda=(2C0+1)/(4C0) and A0=1/2+2C0 lambda^2, the existing
pivot penalty satisfies

    P_J >= (4A0/9) h delta^2.                              (U3)

These statements include zero-weight labels and R=0. For h=0 the
graph has zero positive-weight edges, delta=0 and P_J>=0; no division
by h is used. The constants are explicit and are not claimed optimal.

### Proof of the new identity

Triangle-freeness makes A and B disjoint independent sets. Therefore
the repair consists exactly of filling missing A-B pairs and deleting
edges with at least one endpoint in C. No internal A or B edge needs
deletion. Integrate each of these three types over ordered anchor uv:

* A-B holes: ordered x in A, y in B have induced path x-v-u-y.
  Their contribution is t4.
* A-C edges: x in A, y in C have induced path u-v-x-y. Their
  contribution is t4. B-C edges contribute another t4 by symmetry.
* C-C edges: with unordered endpoints x,y, the induced graph on
  u,v,x,y is exactly 2K2. Their contribution is t22/2.

All stated nonedges follow either from membership in C or from
triangle-freeness. Repeated labels cannot contribute to these induced
patterns: each repetition contradicts a required edge or nonedge.
The counting is thus exact also for a finite graph, with no diagonal
error. Product weights are unchanged under the displayed relabelings.
This proves U1. The ordered anchor mass is 2h; averaging proves the
first two inequalities in U2. The third uses t22>=0, and the last is
Theorem T's (t4+t22/2)^2<=hR. Since P_J>=A0 R by the nonnegative
square decomposition in Theorem N, U3 follows.

This gives a constructive quantitative strengthening of the finite
support classification: if R<=r, an original edge produces a repair
cost at most (3/2)sqrt(r/h). No induced-removal theorem is required.
The theorem here is stated for finite graphs/templates. No additional
general graphon stability or cut-to-edit transfer is asserted.

## Precise score and team interfaces

On a closed cell where h>=h0>0 and distance to the ENTIRE unrestricted
biclique-isolate family is certified delta>=d0>=0, U3 supplies the
rational penalty floor 4A0*h0*d0^2/9. Take its maximum with other
certified lower bounds on P_J. Substitute that one penalty into the
complete Junqi comparison (9), retaining every signed term and the
finite correction h/(2n^2). Only a strictly positive resulting lower
bound eta for B_*-q+h/(2n^2) yields a score exclusion. For fixed
eta>0 this gives a limiting gap eta. U3 alone does not do so.

Conversely a certified upper bound on R forces entry into a quantitative
neighborhood of the family, where a separate chronological perturbation
theorem could be used. Small R by itself does not give a score estimate.
There is no lower bound on delta from s>=rho alone: an unbalanced complete
biclique can have delta=0 and s>0. This elementary distinction is a
limitation, not a new counterexample to the extremal conjecture.

Actual team commits inspected via git show this execution:

* Junqi 306a1405df5cddce43242954eb6a9088c5011d6f,
  workstreams/junqi/j1-localization/residual/moments/README.md.
  Receives the explicit structural penalty floor U3 and small-R repair
  radius U2. The score application is CONDITIONAL on the complete (9).
* Sicheng 994566d1b464eaa609271013f488902e7e8933c7,
  workstreams/sicheng/lxxvi-j1/HIGH.md.
  Endpoint-price score uppers and U3-based score uppers remain separate;
  combine by minimum, without adding their debits.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  workstreams/youyang/adaptive-defect-structure/BETTI_LOCAL_ENTRY.md.
  The repair has unrestricted part sizes and allows isolates. It is
  not entry to the local prescribed-size theorem. Betti application
  continues to require the full-free-graph transfer and a score gap.

## Exact replay and remaining work

Command from the repository root (exit 0):

    python -BS workstreams/junrui/v2/c65d0014fec2134c8070/edge_repair.py

edge_repair.log records all 6,227 labeled triangle-free graphs on 2--6
vertices, with two additional unequal/zero-weight assignments for every
graph through five vertices. Across 7,103 weighted cases the verifier
checks 33,279 positive-weight unordered anchors. It independently counts
induced motifs, constructs the target edge set and its symmetric
difference, checks U1, the minimum-anchor bound, and
R>=4h*e_min^2/9 using integers only. There are 131 zero-edge-mass cases.
The weighted general proof above is not inferred from these regressions.
The checks are COMPUTATIONALLY CERTIFIED; no Lean verification was run.

Read the previous-folder README, FINITE_SNAPSHOT.md and finite_snapshot.log,
current MOTIF_BOUNDARY.md and its verifier, PIVOT_PENALTY.md,
verify_interface.py, interface.log and the successful production.log.
Preserved all prior results and successful production evidence without
rerunning production. No ledger or publication changes were made.

The quantitative finite repair gap left by T is now supplied by U2.
Remaining: derive simultaneous structural-distance constraints or a
sufficiently strong chronological estimate throughout neighborhoods of
the unrestricted biclique-isolate family, then certify positive final
score margins on every residual cell. The full annular exclusion is
OPEN. No new sigma cutoff, global equality or node closure is claimed.
