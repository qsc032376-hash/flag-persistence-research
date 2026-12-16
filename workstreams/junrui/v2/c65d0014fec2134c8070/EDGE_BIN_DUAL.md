# Degree-bin incidence dual for endpoint tails

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Observed HEAD: 7127342f9c3b235a076ce00216e5168080e939b3.

## Theorem L (PROVED)

Let H be a simple graph on n>=2 vertices. Write h=|H|/n^2,
f=deg_H/n, X=f-2h, V=E X^2. Partition vertices into disjoint bins
a, with masses p_a and f in [l_a,u_a]. Let

    d_a = E[f 1_a],
    C_ab = p_a p_b - 1_(a=b) p_a/n,
    c_ab = (r+2h-(u_a+u_b)/2)_+.

Here r is any real threshold. If H is triangle-free, one may replace
C_ab by zero whenever l_a+l_b>1. Do not use this replacement for
general graphs or discard the equality case. Suppose rational numbers
y_a and symmetric z_ab>=0 satisfy

    y_a+y_b-z_ab <= c_ab                         (L1)

for every bin pair with C_ab>0. Define

    Eminus = max(0, (2hr-V)_+,
                 2 sum_a y_a d_a - sum_ab z_ab C_ab).

Then the nonedge hinge P(r) of Theorem K satisfies

    P(r) <= Q(r)-D(r)/n-Eminus.                  (L2)

The minimum with K's incidence bound I(r) is also valid. A finite list
of feasible duals may be maximized in Eminus. Empty bins, empty graphs,
zero variance, and complete graphs cause no division by zero.

Proof. Let t_ab count ordered original edges from bin a to bin b,
divided by n^2. Then t is symmetric, nonnegative, has row sums d_a,
and t_ab<=C_ab, including the diagonal correction. If H is triangle-free,
the neighborhoods of the endpoints of each original edge are disjoint,
so f(u)+f(v)<=1. Thus the indicated strict bin test forces t_ab=0.
The edge hinge E_r from K is at least sum_ab c_ab t_ab. Multiplying
L1 by t_ab and summing gives

    E_r >= 2 sum_a y_a d_a - sum_ab z_ab t_ab
        >= 2 sum_a y_a d_a - sum_ab z_ab C_ab.

Combine with E_r>=0 and K's Jensen lower bound, then use the exact
pair-partition identity P=Q-D/n-E_r. This is weak duality only: no
optimization solver or unproved claim of graph realizability is used.

For exact degree bins, optimizing these certificates cannot lose K's
Jensen correction: y_a=(r-X_a)/2, z=0 gives 2hr-V, and y=z=0 gives
zero. The displayed maximum retains that correction even for coarse bins.

## Rational uncertain-cell certificate

For h in [hlo,hhi], V<=Vhi and fixed bin endpoints for f, use
c_ab=(r+2hlo-(u_a+u_b)/2)_+ in L1. If d_a is only known in
[dlo_a,dhi_a], use dlo_a for y_a>=0 and dhi_a for y_a<0 in the
positive dual expression. Upper bounds Cplus_ab may replace capacities
because z_ab>=0. The Jensen term uses
(2r*hlo-Vhi)_+ for r>=0 and (2r*hhi-Vhi)_+ for r<0.
For exact masses p_a, a complete upper bound on P is obtained by

    Qplus = sum_ab p_a p_b (r+2hhi-(l_a+l_b)/2)_+,
    Dminus = sum_a p_a (r+2hlo-u_a)_+,
    Pplus = Qplus-Dminus/n-Eminus.

Use these outward choices consistently for the same cell. Unknown p_a
require an outward bound on the whole expression, including capacities;
independently choosing favorable mass endpoints is not justified.
With bounded dual parameters and fixed bins the diagonal corrections
vanish in limits. A strict forbidden-bin test needs to hold throughout
the cell; an equality face is retained. These statements require no
smoothness of the degree distribution.

## Strict improvement, including a blow-up family

Take H=K2 disjoint union K(1,3), n=6. There are five degree-one vertices
and one degree-three vertex. Thus h=1/9, f_L=1/6, f_H=1/2,
X_L=-1/18, X_H=5/18, and V=5/324. At r=0 set

    y_L=1/36, y_H=-1/36, z=0.

L1 holds on LL, LH and HH: its left values are 1/18, 0, -1/18,
and the hinges are 1/18, 0, 0. The dual value is 1/324. Every graph
with this degree histogram must therefore pay that much original-edge
hinge. This graph attains it, whereas Jensen gives zero. Explicitly

    Q=25/648, D/n=5/648, E_r=1/324,
    P=1/36 < Q-D/n=5/162.

The improvement is 1/324. This is a COUNTEREXAMPLE to the assertion
that K's original-edge Jensen subtraction is always sharp at fixed
degree histogram, not a counterexample to the persistence conjecture.

Replace every vertex by k independent twins and every original edge
by its complete bipartite blow-up. For every integer k>=1, n=6k,
the same h,V,degree histogram and dual value hold. Now

    P=23/648-5/(648k),
    (Q-D/n)-P=1/324.

Thus this improvement persists in the limit; it is not a finite-diagonal
artifact. The family has h=1/9, outside the assigned residual h>.1945,
and supplies no new annular exclusion or prescribed-edit assertion.

## Score and team interface

Insert L2's Pplus into K3/J4. With the same nonincreasing b_j and
thresholds r_j, each improvement Delta_j in the old hinge upper lowers
the score certificate by sum_(j<k)(b_j-b_(j+1))*Delta_j. This follows
by direct subtraction; all coefficients are nonnegative. To conclude a
gap eta>0, every structural and chronological cell must satisfy the
resulting outward score upper <=B_lo-eta. No such cover is supplied.

Reviewed via git show at actual commits:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7, HIGH.md:
  receives L1/L2 as a degree-incidence correction for the J/K score
  interface, to combine with valid paired live caps. The dual does not
  replace omission-bin or trajectory coverage or the static comparison.
* Junqi 0c788e7e369cdb475ad8b028ff87815ef468a3a8, ANNULI.md:
  the pinned s^2/9 exclusion and prior separate 5s^2/44 certificate
  remain unchanged. L itself needs no rank or curvature input.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  BETTI_LOCAL_ENTRY.md: any score application still requires the
  full-free-graph transfer for Betti conclusions.

The current continuation also inspected Junqi's residual index and
heavy/high proof text at 306a1405df5cddce43242954eb6a9088c5011d6f.
It reports stronger cutoffs s^2/5, .040875 and V>5e-9 for the surviving
region. Those new certificates were not replayed here; see the README
for the conditional updated integration interface. The old strip below
describes our prior independently checked inputs, not the latest team claim.

Actual replay exited 0: 75 graphs, 580 thresholds, 1740 duals, 580
uncertain cells and eight blow-ups. Before replay, the uncertain-cell
checker was corrected to use its lower degree endpoints for forbidden
pair tests. No failed run is represented as a passing certificate.

Theorem L and its score substitution are PROVED analytically. The
finite checks in edge_bin_dual.log are COMPUTATIONALLY CERTIFIED
regressions, not a complete cell cover or Lean formalization. Prior
proofs and successful production/interface evidence were read and
preserved. The unresolved residual remains
5s^2/44<sigma<40899/1000000 under the assigned h,V restrictions.
Next: certify degree-mass cells and feasible rational duals jointly
with paired caps; require a uniform margin before claiming exclusion.
The controller retains ledger, scheduling and all publication work.
