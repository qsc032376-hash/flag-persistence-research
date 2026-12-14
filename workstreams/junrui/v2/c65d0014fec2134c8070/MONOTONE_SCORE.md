# Monotone transport of the score weights

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: ef2d984776cb5925bbbcdc25c8d909797a4584b2.

## Theorem G (PROVED)

Use the finite graph, full completion snapshots, h,V,mu_i and k of
WEIGHTED_SCORE.md, with h>0 and M=1-1/n-2h>0. Write
d_i=(mu_i-mu_(i+1))/2 for 0<=i<k. Let w_i>=0 be arbitrary weights with

    sum w_i = sum d_i,
    R_j = sum_(i=0)^j (w_i-d_i) >= 0  (0<=j<k-1).

Supply valid live caps U_i, omission lower bounds 0<=z_i<1/2,
and 0<=theta_i<=1, exactly as in Theorem F. Replace d_i by w_i
in the definitions of beta_i and D in that theorem; leave delta_j,
mu_i and M unchanged in Theorem E. Then for every t>0,

    q <= h^2/2+h/(2n^2)+D+A+(t E+B/t)/2.             (G)

The square-root version with sqrt(E B) also holds. All quantities are
defined in Theorems E/F. The original theorem is recovered by w=d.
There is no requirement that a cap sequence U_i itself be decreasing.

Proof. Actual live mass L_i is nonincreasing: adding edges cannot remove
a common neighbor. Summation by parts, with total weight difference zero,
gives the exact identity

    sum_i (w_i-d_i)L_i = sum_(j=0)^(k-2) R_j(L_j-L_(j+1)) >= 0.

Thus the post-insertion suffix score is at most sum w_i L_i. Nonnegative
w_i allows the same convex mixture of the cap and covariance bound as
in Theorem F, now with beta_i=w_i theta_i/(1-2z_i). Theorem E applies
to these nonnegative beta_i with the original chronological increments.
Add the exact triangle-free prefix contribution. This proves (G).
Zero intervals, repeated snapshots, zero weights, zero variance and k=1
are included. Empty originals or an empty suffix are handled directly.

The admissible weights form a compact rational polytope: their common
total is M/2. For fixed rational t,z,theta and fixed moments, the right
side of (G) is a convex quadratic in w. Indeed A and D are linear, E
is constant, and B is the weighted sum of squares of the linear forms
b_j-bbar. Hence a search can optimize w together with cap selection,
but any rational admissible w already gives a valid upper certificate;
optimality of the numerical search is unnecessary. The zero vector is
not admissible when the suffix has positive mass.

## Exact optimality certificate for a proposed weight vector

Let g_i be the gradient of the quadratic right side at an admissible w.
If rational numbers lambda and u_i,v_j>=0 satisfy

    g_i = lambda + u_i + sum_(j=i)^(k-2) v_j,
    u_i*w_i=0,  v_j*R_j=0,

then w is a global minimizer on the weight polytope. For any admissible
y, the dot product g.(y-w) equals sum u_i*y_i plus
sum v_j*(sum_(i<=j)(y_i-d_i)), hence is nonnegative. Convexity proves
the claim. This is sufficient, not a claim that a certificate has been
found for an annular cell. Its sign conventions matter because R_j>=0.

For explicit gradient evaluation put c_i=theta_i/(1-2z_i),
S_i=sum_(j=1)^i delta_j (S_0=0), and b_j as in Theorem E. Then

    g_i = (1-theta_i)U_i-2h*z_i*c_i
          + c_i*(2h*mu_i-V+V*S_i/M
                   + sum_(j=1)^i delta_j*(b_j-bbar)/t).

This follows by differentiating B; the derivative of bbar cancels since
sum delta_j*(b_j-bbar)=0. No square root is needed.

## Scope, evidence and team interface

The new replay uses 144 complete orders of C5 and K(2,3), on five
vertices, with exact Fraction arithmetic and both fine and repeated
coarse snapshots. It checks the transport identity, mixed covariance
score bound and gradient formula. A small rational cap-only example
checks the optimality conditions and a strict improvement: d=(1/10,1/10),
U=(1/10,1/5) has independent cap cost 3/100; w=(1/5,0) has cost 1/50.
Here g=(1/10,1/5), lambda=1/10, u=(0,1/10), v=0 certifies optimality.
These are abstract admissible caps, not a graph counterexample or an
annular exclusion. The example shows why one should not discard an
earlier low cap when a later independently computed cap is looser.

Run python -BS workstreams/junrui/v2/c65d0014fec2134c8070/monotone_score.py.
Actual output is in monotone_score.log. No old production replay was
repeated. Existing production.log, verify_interface.py and interface.log
were read and preserved, as were the previous folder's finite proof/log.

Relevant proofs inspected with git show at their actual commits:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7, HIGH.md:
  paired endpoint caps supply U_i after full omission-bin coverage;
  transport cannot replace that coverage. Theorem G is an additional
  rational dual interface retaining the same common covariance budget.
* Junqi 0c788e7e369cdb475ad8b028ff87815ef468a3a8, ANNULI.md:
  the rank/curvature strip is unchanged; no dependency on that theorem
  enters G. The existing sigma<=5s^2/44 exclusion retains its inputs.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  BETTI_LOCAL_ENTRY.md: an eventual designated-score gap must still pass
  through the full-free-graph transfer. No Betti transfer is proved here.

For limits use fixed partitions and convergent bounded weights and data;
require h,M>0, t>0 and z_i<1/2 at the limit. A uniform gap on an annulus
still requires full parameter/trajectory coverage with a common positive
margin. No such covering certificate is supplied here. The residual
5s^2/44<sigma<40899/1000000 remains OPEN under the assigned h,V bounds.
No counterexample to the graph conjecture, Lean claim or node closure.
Controller retains ACK, ledger, Git publication and PR actions.
