# Induced-subset capacities in the incidence dual

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: 1cd8c50315b23b632c9daae166fc60e8b353e970.

## Theorem M (PROVED analytically)

Use Theorem L's notation for a simple triangle-free original graph on
n>=2 vertices and disjoint degree bins. For any collection of bin-index
subsets S, let m_S be the number of vertices in their union and put

    M_S = 2 floor(m_S^2/4)/n^2.

Then sum_(a,b in S) t_ab <= M_S. Consequently, for arbitrary real y_a,
symmetric z_ab>=0 and gamma_S>=0 satisfying on positive-capacity pairs

    y_a+y_b-z_ab-sum_(S containing a,b) gamma_S <= c_ab,

the original-edge hinge E_r is at least

    2 sum_a y_a d_a - sum_ab z_ab C_ab - sum_S gamma_S M_S.  (M1)

Take the maximum of this expression, zero, and L's Jensen term to
replace Eminus in L2. There is no restriction on r. Overlapping subsets
are allowed: their multipliers charge separate valid inequalities,
not separate budgets assumed disjoint. gamma=0 recovers L exactly.

Proof of the subset bound. In the induced graph on m vertices with e
edges, degrees of the endpoints of every edge sum to at most m because
their neighborhoods are disjoint. Summing gives sum deg^2<=me. For m>0,
Cauchy--Schwarz gives 4e^2/m<=sum deg^2, hence e<=m^2/4 when e>0.
The empty cases are immediate; integrality gives the floor. Multiplying
the displayed dual constraints by ordered t_ab and summing gives M1
using row sums d_a, capacities C_ab and the subset bounds. This proof
is self-contained and uses no external extremal theorem or LP solver.

A structural rejection independent of hinge thresholds follows. Write
d_S=sum_(a in S)d_a. Row sums and symmetry imply

    t_SS - t_(S^c S^c) = 2d_S-2h,
    2d_S-2h <= M_S <= p_S^2/2.                     (M2)

Thus a cell with d_S>=dlo, h<=hhi and p_S<=pplus is impossible whenever
2dlo-2hhi>pplus^2/2. All masses are nonnegative. Equality is retained.
This test applies even when bin masses are uncertain; it bounds the
whole subset mass rather than selecting independent favorable endpoints.
For M1 use an upper bound on each M_S and L's outward choices for signed
degree terms and c_ab. For limits M_S may always be relaxed to p_S^2/2.
For finitely many subsets and bounded dual parameters the finite floor
correction vanishes. No assertion of graph realizability follows from
passing any of these necessary tests.

## Counterexample to sufficiency of the previous incidence constraints

Take 90 vertices of degree 48 and 10 isolates. A simple graph realizing
this histogram joins each vertex in Z/90 to cyclic offsets +/-1,...,+/-24.
Its only positive bin has p=9/10, f=12/25, d=54/125 and t_HH=d.
It passes L's pair capacity t_HH<=p^2-p/100 and the triangle-free endpoint
test 2f<=1. All other bin incidences vanish. Nevertheless M_S=81/200,
so t_HH-M_S=27/1000>0: no triangle-free graph has this histogram.
The cyclic realization has triangles and is NOT an admissible original.

The histogram gives h=27/125, V=324/15625 and the moment proxy
h-E f^2=27/3125. These meet the density, variance and upper-sigma scalar
windows of the updated residual, but the proxy is not its actual
one-edge triple mass: that identity requires triangle-freeness. No
prescribed edit s or residual-annulus membership is asserted.
This is a COUNTEREXAMPLE only to sufficiency of L's incidence constraints.

The exclusion persists on the entire outward cell

    d_S>=431/1000, h<=217/1000, p_S<=901/1000:
    2d_S-2h-p_S^2/2 >= 44199/2000000 > 0.

This is a structural exclusion of an infeasible histogram cell, not a
score gap for any realizable graph. It does not close a residual ledger.

## Score interface, verification and team review

Substitute M1 into L2 and then K3/J4 with valid paired live caps. With
the same thresholds and nonincreasing b_j, hinge improvements Delta_j
lower the score upper by sum_(j<k)(b_j-b_(j+1))*Delta_j. M2 may instead
discard an impossible structural cell before chronology optimization.
To prove a positive annular gap still requires complete coverage and
an outward score upper below B_lo by a uniform positive margin.

Actual command, exit 0:

    python -BS workstreams/junrui/v2/c65d0014fec2134c8070/subset_caps.py

The exact Fraction replay checks 438 triangle-free graphs through five
vertices, 13,136 subset capacities and 13,136 duals with signed y,
positive subset multiplier and nonnegative capacity multipliers. It
constructs the cyclic counterexample and checks the robust cell margin.
These regressions are COMPUTATIONALLY CERTIFIED, not a complete residual
cover or Lean formalization. See subset_caps.log for actual output.

Relevant text inspected via git show at these actual commits:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7, HIGH.md:
  receives M1 as a degree-incidence correction to combine with paired
  live caps, and M2 as a prefilter. His snapshot/omission coverage and
  the static integration interface are still needed for score use.
* Junqi 306a1405df5cddce43242954eb6a9088c5011d6f,
  j1-localization/residual/README.md: the updated candidate region has
  h>.1945, V>5e-9, s^2/5<sigma<.040875, outside further exclusions,
  conditional here on his analytical inputs and unreplayed certificates.
  M adds induced-original subset inequalities to our histogram dual;
  it does not replace his current-neighborhood constraints or claim a
  new global extremal theorem. Separate score losses must not be added.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  BETTI_LOCAL_ENTRY.md: Betti applications require the full free graph
  and transfer. M is a designated-original constraint only.

Read prior finite snapshot proof/log, L/K proofs, successful production.log,
verify_interface.py and interface.log. Preserved production evidence
without repeating it. No ledger or publication changes. Remaining gaps:
complete feasible degree/chronology cover and positive score margin on
the residual annulus. Next: select subset cuts on those cells and
optimize feasible rational duals jointly with the paired live caps.
