# A rational score interface for the shared chronological budget

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD inspected: e607f9448342f1205941739e3443c3afb9ddcfce.
This extends CHRONOLOGICAL_BUDGET.md rather than replaying its results.

## Theorem E: eliminate the shared covariance variables (PROVED)

Let H be a simple triangle-free graph on n>=2 vertices, h=|H|/n^2>0,
f=deg_H/n, V=Var(f). Choose nested snapshots of one completion
H=J_0 subset ... subset J_k=K_n. Repetitions are permitted.
Write m_i=1-deg_(J_i)/n, mu_i=E m_i, C_i=E(f m_i),
delta_j=mu_(j-1)-mu_j, and M=sum delta_j=1-1/n-2h.
Assume M>0; if M=0 there is no suffix to bound.
For arbitrary nonnegative weights beta_0,...,beta_(k-1), set

    W = sum_i beta_i,
    b_j = sum_(i=j)^(k-1) beta_i       (1<=j<=k; b_k=0),
    bbar = sum_j delta_j*b_j/M,
    E = V - V^2/(2h) - V^2/M,
    B = sum_j delta_j*(b_j-bbar)^2,
    A = 2h*sum_i beta_i*mu_i - V*W + V*bbar.

Then E>=0, B>=0 and

    sum_i beta_i*C_i <= A + sqrt(E*B)
                      <= A + (t*E+B/t)/2                 (E)

for every t>0. In particular rational input data and rational t give a
rational upper certificate without numerical square roots. Zero delta_j
terms vanish; no division by an individual delta_j is required in (E).
V=0, B=0 and zero weights are included.

Proof. Put a_j=E[(f-2h)(m_(j-1)-m_j)]. The previously proved full-suffix
identity gives sum a_j=-V and sum a_j^2/delta_j<=R=V-V^2/(2h), with
zero numerators on zero masses. Set e_j=a_j+V*delta_j/M. Direct expansion
gives sum e_j=0 and sum e_j^2/delta_j<=R-V^2/M=E, proving E>=0.
Also C_0=2h*mu_0-V and
C_i=2h*mu_i-V-sum_(j<=i) a_j. Summing with beta_i gives

    sum beta_i*C_i = A - sum_j (b_j-bbar)*e_j.

Weighted Cauchy--Schwarz proves the first bound; the nonnegative square
(sqrt(t*E)-sqrt(B/t))^2 proves the second. These are consequences of the
finite graph partition proof, not additional distributional assumptions.
The square-root bound is the support value of the relaxed energy ball:
when E*B>0, take e_j=-sqrt(E/B)*delta_j*(b_j-bbar). This equality
statement concerns the energy relaxation, not existence of a graph.

## Theorem F: combine paired caps and chronological costs (PROVED)

Let T_i=|J_i|/n^2, d_i=T_(i+1)-T_i=delta_(i+1)/2 for 0<=i<k,
and L_i be the actual live original mass at J_i. Supply any certified
upper caps U_i>=L_i, lower omission bounds 0<=z_i<=min m_i with z_i<1/2,
and arbitrary mixing numbers 0<=theta_i<=1. Define

    beta_i = d_i*theta_i/(1-2z_i),
    D = sum_i d_i*((1-theta_i)*U_i - 2h*z_i*theta_i/(1-2z_i)).

Compute A,E,B from Theorem E using these beta_i. For the post-insertion
designated score q (sum of live original counts over all insertion states,
divided by n^4),

    q <= h^2/2 + h/(2n^2) + D + A + sqrt(E*B)
      <= h^2/2 + h/(2n^2) + D + A + (t*E+B/t)/2.        (F)

Proof. The finite snapshot theorem gives
C_i>=L_i+2z_i(h-L_i), since L_i<=h. Thus
L_i<=(C_i-2z_i*h)/(1-2z_i). Combine this with U_i using theta_i.
Live mass is nonincreasing during the suffix. Each of the n^2*d_i
insertions in that interval has post-insertion live mass at most L_i.
The triangle-free prefix contributes exactly |H|(|H|+1)/(2n^4).
Sum the resulting upper bounds and apply (E). Repeated snapshots have
d_i=0 and contribute nothing. Empty H has score zero separately.

For Sicheng's paired bound, an admissible cap is
U_i=[mu_i-z+p*r_i+lambda*(V+(2h-c)^2)]/K when K>0 and the actual
omission minimum r_i and the certified paired price K satisfy HIGH.md.
An interval enclosure must use an upper bound for this entire quotient;
positive p uses the upper endpoint of the r_i bin. Also U_i=h is always
available. The z_i in (F) can be a separate certified lower bound, and
can always be zero. Never divide by 1-2z_i at z_i=1/2.

This gives an explicit sufficient score-gap certificate. On a fully
covered parameter/trajectory cell, if the rational right side of (F)
is at most a certified benchmark lower bound B_lo minus eta, eta>0,
then q<=B_*-eta throughout that cell. In the limit omit h/(2n^2),
replace M by 1-2h, and pass along convergent scalar subsequences for
fixed k with h,M positive. A uniform margin on a complete covering of
an annulus gives its uniform gap. A certificate for one tuple does not.
Optimization may choose theta and t separately on different covered cells.

## A failed simplification, with exact evidence

The chronological budget alone does not make this score upper bound cross
the benchmark. Set h=1/5, V=1/1000, sigma=39/1000, and use the limiting
M=3/5 with k=1000 equal clock intervals. Take z_i=0, theta_i=1.
The center A in (E) already satisfies h^2/2+A>11/200=.055,
above the certified benchmark upper .0437272942214411. Since sqrt(E*B)
is nonnegative, no choice of t can fix this particular relaxation.
This is a FAILED APPROACH to certify this scalar tuple by (F) without
the snapshot caps, not a graph counterexample or annular coverage result.
It justifies retaining the paired/static caps and optimizing their mixture.
No graph edit distance is assigned to these scalar data.

## Evidence, interfaces and limitations

Run `python -BS workstreams/junrui/v2/c65d0014fec2134c8070/weighted_score.py`.
Actual output is in weighted_score.log. It uses Fraction arithmetic to
check all suffix orders of labeled triangle-free originals on 2..4 vertices,
three different cap/chronology mixtures, the support inequality without
square roots, and the finite score including the prefix correction.
It also checks the failed simplification above. This is regression evidence,
not a proof assistant formalization or a full-annulus certificate.

Relevant texts re-read via git show at their actual commits:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7, HIGH.md:
  supplies the paired snapshot caps; receives (F) as a rational integrated
  interface retaining one shared variance budget. Need complete parameter
  and chronology coverage before claiming a new exclusion.
* Junqi 0c788e7e369cdb475ad8b028ff87815ef468a3a8, ANNULI.md:
  rank/curvature inputs and existing sigma<=5s^2/44 interface unchanged.
  This proof does not rely on that strip or add a new cutoff.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  BETTI_LOCAL_ENTRY.md: any eventual score gap still needs the full-free-graph
  transfer for Betti persistence. That transfer was not independently proved.

Prior proofs and successful production/interface logs were read and preserved.
No expensive replay repeated. Theorems E/F PROVED analytically; finite
regressions COMPUTATIONALLY CERTIFIED. Uniform separation on
5s^2/44<sigma<40899/1000000 remains OPEN with the assigned h,V restrictions.
Next: optimize rational mixtures with paired caps and certify whole cells.
Controller owns ledger, ACK, Git and PR actions. No node closure.
