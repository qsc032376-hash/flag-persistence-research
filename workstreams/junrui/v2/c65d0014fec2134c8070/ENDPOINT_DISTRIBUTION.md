# Endpoint distributions retain chronology information lost by energy

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Observed working HEAD: 005c2342c94454b02023f76037fdb560d0bb1fd5.

## Theorem J: exact covariance support (PROVED)

Let H be a simple graph on n>=2 vertices, 0<h=|H|/n^2,
M=1-1/n-2h>0. Put f=deg_H/n, X=f-2h, V=E X^2. On every
unordered nonedge e=uv put x_e=(X(u)+X(v))/2 and define the finite
measure nu=(2/n^2) sum_e delta_(x_e). Its mass is M and its first
moment is -V. Here delta_(x) denotes a point mass, not a clock increment.
Let H=J_0 subset ... subset J_k=K_n be snapshots of one completion.
Let delta_j=2|J_j minus J_(j-1)|/n^2 and a_j be the centered
insertion costs of Theorem I. Set S_j=sum_(l<=j) delta_l.

Define the lower partial integral L(t), 0<=t<=M, by taking mass t
from nu in increasing order of x, splitting its last atom if needed.
For all real r,

    L(t) >= r*t - integral (r-x)_+ dnu(x),
    L(t) = max_r [r*t - integral (r-x)_+ dnu(x)].       (J1)

Every completion satisfies simultaneously

    sum_(l<=j) a_l >= L(S_j).                         (J2)

For any b_1>=...>=b_k (in particular the cumulative beta weights in
Theorems E/F/G), its exact support over completions with these block
sizes is

    -sum b_j*a_j <= b_k*V
                - sum_(j<k) (b_j-b_(j+1))*L(S_j).     (J3)

Equality is attainable by inserting all nonedges in nondecreasing x_e
order and taking snapshots at the prescribed block boundaries. This
assertion requires the delta_j to be actual integer edge-block sizes;
for arbitrary real block sizes it describes fractional allocation only.
It is a covariance support theorem, not an exact live-score optimum.
Empty blocks, V=0, tied x_e, t=0 and t=M are included.

Proof. Each nonedge in a block contributes mass 2/n^2 and first moment
x_e*2/n^2=Y_e/n^2=a_e. Thus a partial completion selects a submeasure
of nu of its prescribed mass. For any selection eta<=nu with mass t,

    integral x deta = r*t - integral (r-x) deta
                   >= r*t - integral (r-x)_+ dnu.

Selecting the smallest x values attains this bound when r is a boundary
value; at t=0 choose r at or below the support, and at M choose it at or
above the support. This proves J1 and J2. Summation by parts gives

    sum b_j*a_j = b_k*(-V)
               + sum_(j<k) (b_j-b_(j+1))*sum_(l<=j) a_l.

All differences are nonnegative. Apply J2, and observe that the same
sorted order attains every lower tail simultaneously. This proves J3.
No triangle-free or external static-comparison hypothesis enters J.

## Rational histogram and score interface

Keep beta, D, mu and A0=2h*sum beta_i*mu_i-V*sum beta_i from H,
with b_j=sum_(i=j)^(k-1) beta_i and b_k=0. Define

    U_dist = A0 + b_k*V
             - sum_(j<k)(b_j-b_(j+1))*L(S_j).

Then sum beta_i*C_i<=U_dist. For triangle-free designated originals,
the valid caps and omission bounds in F, or the transported weights
in G, give the explicit certificate

    q <= h^2/2 + h/(2n^2) + D + U_dist.               (J4)

The prefix and live-cap arguments are exactly F/G; only the covariance
support bound has changed. It is valid to use the minimum of this upper
bound and the previous pair-energy dual. For exact nu, J3 is the exact
support and hence cannot exceed any valid energy-relaxation support.
It does not assert that the live caps are attained by the sorted order.

Full knowledge of every atom is unnecessary for a rational certificate.
For each j choose rational r_j and certify an upper P_j on
integral (r_j-x)_+ dnu. Substitute L(S_j)>=r_j*S_j-P_j in J4.
For a partition of nu into bins [l_v,u_v] of known rational masses m_v,

    P_j = sum_v m_v*(r_j-l_v)_+

is safe: the integrand decreases with x. Nonnegative upper mass bounds
also give a safe P_j if each atom is assigned once to a covering bin.
Do not count overlapping bins as a partition without an assignment.
In uncertain parameter cells, enclose the entire resulting expression
outward; do not substitute unrelated moment endpoints as if correlated.
A limiting certificate follows for fixed thresholds and convergent
bounded endpoint measures, since (r-x)_+ is continuous on their compact
support. Finite diagonal corrections disappear only in that limit.

This gives an exact finite path from endpoint histogram bounds to a score
gap. To exclude an entire residual cell, all possible endpoint measures
and all omission/clock parameters must be covered, and the upper in J4
must be <=B_lo-epsilon with common epsilon>0. No such cover is supplied.
The histogram is additional structural information; h and V alone do
not specify it. An exact histogram for one template is not a cover of
the assigned annulus.

## Strict loss of information in the pair-energy relaxation

Take the genuine triangle-free graph H=K(2,3), n=5, h=6/25, V=6/625.
Its four nonedges have x values (-2/25,-2/25,-2/25,3/25), each of mass
2/25. For b=(3,2,1,0), J3 has exact support 24/625.
The scalar candidate block means

    (-27/200,-13/200,1/200,3/40)

have first moment -V and satisfy the box [-2h,M]=[-12/25,8/25].
Their energy is 281/125000, strictly below R_pair=42/15625.
Here Q_H=0 because original edge sums are constant. Thus even retaining
Q_H in Theorem I does not reject this candidate. But its support is
53/1250, exceeding the exact support by 1/250. Already its first block
violates J2. This is a COUNTEREXAMPLE to sufficiency of the pair-energy,
box and total-cost constraints for realizing a fixed graph's covariance
trajectory. It is not a realizable completion, not a graph-conjecture
counterexample, and not an annular example: this graph has sigma=0.

## Actual review, verification and scope

Read prior proofs and logs, including previous-folder FINITE_SNAPSHOT.md
and finite_snapshot.log, and current PAIR_ENERGY.md and pair_energy.log.
Read successful production.log, verify_interface.py and interface.log;
these were preserved and the completed production replay was not repeated.

Actual command (exit 0):

    python -BS workstreams/junrui/v2/c65d0014fec2134c8070/endpoint_distribution.py

endpoint_distribution.log records 70 graphs, 1,389 orders, 4,788 prefix
checks and 1,389 support checks. It checks exact threshold identities,
outward histogram bins, simultaneous attainment and the strict scalar
obstruction using Fraction arithmetic. All simple nonempty noncomplete
graphs on 2..4 vertices and C5,K(2,3) at n=5 are included; repeated
numeric endpoint permutations are deliberately retained. These are finite
regressions, not formalization or coverage of the residual annulus.

Relevant proofs inspected via git show at the actual commits:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7, HIGH.md:
  receives J4 and the rational histogram-threshold interface. Paired
  live caps still require complete omission-bin coverage and their
  stated static dependency when used in the static integration scheme.
* Junqi 0c788e7e369cdb475ad8b028ff87815ef468a3a8, ANNULI.md:
  the pinned strip is sigma<=s^2/9; our earlier 5s^2/44 extension and
  its rank/curvature dependencies are unchanged. J introduces no new
  prescribed-edit cutoff and does not assume that annular theorem.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  BETTI_LOCAL_ENTRY.md: any eventual designated-lifetime gap needs the
  full-free-graph transfer; an arbitrary initial prefix is insufficient.

J and J4 are PROVED analytically; finite regressions COMPUTATIONALLY
CERTIFIED. The residual 5s^2/44<sigma<40899/1000000 under assigned h,V
restrictions is OPEN. Next: bound nonedge endpoint histograms uniformly
in residual structural cells, then combine J4 with certified paired caps.
No node closure, scheduler, ACK, ledger, commit, network or PR work.
