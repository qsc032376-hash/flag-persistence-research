# Shared variance budget for chronological increments

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Resumed at ec7e441bf1679c7b1b0e16d1089b2ec3d9a41a7c.
This extends the finite snapshot audit with a necessary multi-time
constraint. It supplies no new annular exclusion or improved score constant.

## Theorem C (PROVED)

Let H be a simple triangle-free graph on n>=2 equally weighted vertices.
Let H subset J_0 subset ... subset J_k be snapshots of one arbitrary
completion, allowing repeated snapshots. Set f=deg_H/n, h=|H|/n^2,
V=Var(f)=h-4h^2-sigma, and m_i=1-deg_(J_i)/n, retaining the diagonal.
For i=1,...,k define

    d_i=m_(i-1)-m_i, delta_i=E d_i=2(|J_i|-|J_(i-1)|)/n^2,
    C_i=E(f m_i), w_i=C_(i-1)-C_i=E(f d_i),
    a_i=w_i-2h delta_i, Delta=sum delta_i.

The following simultaneous constraint holds exactly:

    V^2/(2h) + sum_i a_i^2/delta_i
      + (V+sum_i a_i)^2/(1-2h-Delta) <= V.              (C)

A zero denominator requires a zero numerator and contributes zero;
otherwise the expression is infeasible. All denominators are nonnegative.
In particular this convention covers h=0 and repeated snapshots.

Proof. Pointwise d_i>=0 and sum d_i=m_0-m_k<=m_0<=1-f.
The functions f,d_1,...,d_k,b=1-f-sum d_i form a nonnegative partition
of unity. Put X=f-2h. For each partition weight t, weighted
Cauchy--Schwarz gives (E Xt)^2/E t <= E(X^2 t).
If E t=0, t=0 almost surely and E Xt=0. Sum these inequalities.
E Xf=V, E Xd_i=a_i and E Xb=-V-sum a_i. The total right side is
E X^2=V, which proves (C). Triangle-freeness is used only to identify
V with h-4h^2-sigma; the partition inequality itself needs no graph theorem.

For a complete suffix partition, J_0=H and J_k=K_n, the identities sharpen to

    C_0=h+sigma, C_k=2h/n,
    sum w_i=h+sigma-2h/n,
    Delta=1-1/n-2h, sum a_i=-V,
    sum a_i^2/delta_i <= V-V^2/(2h).                  (D)

Indeed m_0=1-f, m_k=1/n and E f^2=h-sigma. The remainder weight b=1/n
is constant, so its centered moment is zero. These are finite identities,
including their diagonal corrections, not asymptotic approximations.
The same inequality passes to limits for every fixed finite partition:
each weighted-square-over-mass term is lower semicontinuous with the stated
zero convention. There is no need to assume each limiting delta is positive.

## Why separate increment tests do not suffice

Take the rational projected data h=1/5, V=1/1000, sigma=39/1000,
delta_1=delta_2=1/10 and a_1=a_2=7/1000, hence w_1=w_2=47/1000.
For either increment separately, (C) gives

    1/400000 + 49/100000 + 16/125000 = 1241/2000000 < V.

For the two together its left side is

    1/400000 + 98/100000 + 9/16000 = 309/200000 > V.

Thus the implication from the separate one-increment versions of (C)
to its joint version is false. Even the elementary monotonicity costs
w_i>=0 and w_1+w_2<h+sigma hold. This is a COUNTEREXAMPLE to a scalar
relaxation implication only. It is not a realizable graph, not a claim
that all HIGH.md snapshot tests pass, and not a counterexample to C*=B*.
The moments fall inside the assigned h and V restrictions and below the
high-tail sigma cutoff; this observation does not assign them a graph edit.

## Interface to live caps and the remaining gap

For actual (unthinned) live masses L_i, the prior finite snapshot proof gives

    C_i >= L_i+2r_i(h-L_i), r_i=min m_i,
    C_i <= 2h mu_i+sqrt(V Var(m_i)), mu_i=E m_i,
    0<=C_i<=h+sigma, C_(i-1)>=C_i.

Sicheng can introduce C_i as shared variables and impose (C) with the
existing omission-cover, paired-price and variance constraints at each time.
Eliminating the C_i independently forfeits (C). Any finite-cell exclusion
must prove that no common C_i satisfy all these constraints; numerical
infeasibility without a rational certificate is insufficient. An excluded
tuple alone gives no score gap: one must bound a chronological integral
or certify complete coverage of all candidate trajectories on the annulus.
The static integration audit remains available for sound loss credits.

Junqi's rank/curvature strip sigma<=5s^2/44 and its constants are unchanged.
The new constraint is valid beyond that strip, but no uniform improvement
there is claimed. Youyang may apply any eventual designated-score gap to
Betti persistence only through the full-free-graph transfer, not an arbitrary
triangle-free initial segment. That transfer is not independently audited here.

Reviewed via git show in this continuation:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7: HIGH.md.
* Junqi 0c788e7e369cdb475ad8b028ff87815ef468a3a8: ANNULI.md.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5: BETTI_LOCAL_ENTRY.md.

## Verification and limitations

Run `python -BS workstreams/junrui/v2/c65d0014fec2134c8070/chronological_budget.py`.
The accompanying chronological_budget.log records actual output. The checker
exhausts all triangle-free H and all nested H subset J_0 subset J_1 subset J_2
on n=2,...,4, including zero intervals; it also checks full-suffix identities
at every intermediate J_1 and the exact scalar obstruction above. No upstream
program is executed. These are regressions of the proof, not a formalization
or coverage certificate for the residual annulus. Successful production.log
and interface.log were read and preserved without rerunning production.

Theorem C and D: PROVED. Finite regressions: COMPUTATIONALLY CERTIFIED.
Residual 5s^2/44<sigma<40899/1000000: OPEN. Next: use shared C_i in a small
multi-time rational relaxation and test whether it forces an integrated loss.
No node closure, ledger modification, Git publication or PR action is made.
