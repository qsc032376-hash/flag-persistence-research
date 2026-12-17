# A certified limit of the coupled pivot strategy

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: 75c797ab9b597bbf83728370e87b2db464c14a31.
This continues Theorem R by testing what its optimization can achieve.
It neither repeats the production replay nor claims a new exclusion.

## S1: exact scalar reduction (PROVED)

Use C=833/200, lambda=(2C+1)/(4C), A=1/2+2C lambda^2.
For h>0 and 0<sigma<h set W=sigma(h-sigma), a=lambda W+2sigma^2.
Consider ONLY the relaxation

    0<=R<=W, L>=0,
    a<=lambda R+sqrt(hR)+sqrt((W-R)L),
    objective P=A R+2C L.

Its exact infimum is min over 0<=R<=W of psi(R), where

    psi(R)=A R+2C (a-lambda R-sqrt(hR))_+^2/(W-R), R<W.

At R=W define psi(W)=AW if 2sigma^2<=sqrt(hW), and +infinity
otherwise. For fixed R<W the constraint is equivalent to L being
at least the displayed positive-part quotient. At R=W its L term
vanishes, giving exactly the stated feasibility test. A minimizer
exists: R=0 gives a finite feasible objective, and intersecting with
that objective sublevel gives a nonempty closed bounded subset of
the original (R,L) plane. This also proves the endpoint convention.
No graph realization is asserted for a feasible scalar pair.

For rational t with 0<h t^2<W and
d=lambda(W-h t^2)+2sigma^2-h t>=0, the rational point

    R=h t^2, L=d^2/(W-R)

is feasible with equality. It supplies an UPPER bound on the best
penalty deducible from this relaxation. Theorem R supplies a LOWER
bound. These have opposite purposes and must not be interchanged.

## S2: narrow exact obstruction to further dual tuning (PROVED)

At h=6/25, sigma=3/625, use t=2817/10^6. The exact primal value is

    Pupper=3950468745240044943/665275805725000000000000 < 6/10^6.

Theorem R with u=178,v=50 gives

    Plower=41140404880413/7032439839218750000.

Thus Plower<=inf P<=Pupper and Pupper-Plower<1/10^7.
In particular no optimization of R's dual choices, or any other valid
lower certificate using ONLY S1's constraints, can yield P>=6/10^6
at these moments. This is a scalar-relaxation COUNTEREXAMPLE to that
proposed strengthening, not a graph counterexample. The actual
.48/.50/.02 biclique-isolate template has P=2254719/664062500,
more than 500 times Pupper. The scalar constraint loses substantial
structural information. Its feasible primal is not claimed realizable.

## S3: even exact uniform-pivot statistics do not suffice here

Take the triangle-free weighted complete biclique of masses 12/25,1/2
and isolates 1/50. It is realized by uniform blow-ups of K(24,25)
plus one isolate. Direct degree counting gives h=6/25,
sigma=V=3/625, P_J=2254719/664062500, and
I=E[D|1-2f|]=2sigma^2/h. These are exact unordered normalizations.

Assume the source bracket .432584<=alpha_*<=.432585 and the
definitions of m in Junqi's comparison (9). A prescribed target side
of size alpha_* placed inside the .48 side retains crossing original
mass alpha_*/2. Its edit is h+alpha_*(1-alpha_*)-alpha_*
=h-alpha_*^2<.053. Density discrepancy gives
s>=alpha_*(1-alpha_*)-h>0. Consequently this template satisfies
the raw updated scalar restrictions h>.1945, V>5e-9,
s^2/5<sigma<.040875. It is ALREADY excluded by Junqi's separate
biclique-with-isolates theorem; it is not a witness in the final
residual after all exclusions.

Here mu=1/4-h-sigma=.0052. Both sqrt(mu) and
gamma=1/2-alpha_* lie in [0,.1]. Also
(s-3sigma)_+<=.053-.0144<g(.1), where g(x)=x(1-x).
Both terms defining m are therefore <=.1, including the increasing
inverse branch of g. Substituting the EXACT P_J and I into (9), its
entire limiting right side is at most

    (529/2500)(.1)^2-c1(h)sigma+c2 sigma^2+P_J+1.27 I
      =-670631/39062500 < -17/1000,

where c1,c2 are those in IMBALANCE.md. Thus the sufficient positivity
test from this uniform-pivot comparison fails here even without any
penalty or imbalance enclosure loss. This is a FAILED APPROACH for
excluding this family via (9) alone. It does not disprove (9), and a
negative lower bound on B_*-q says nothing about a competitive score.
It proves that refining N--R's numerical lower certificates alone
cannot make that particular sufficient test universally successful.
Junqi's residual README already exhibits failure of exact uniform-pivot
comparisons on a different two-patch kernel. S3 is an independently
checked specialization to R's test template, not a new general discovery
of that failure. The new quantitative evidence is S2's primal ceiling
and its less-than-1e-7 bracket for the coupled relaxation.

## Verification and precise handoff

Run from the repository root:

    python -BS workstreams/junrui/v2/c65d0014fec2134c8070/relaxation_barrier.py

Actual output is in relaxation_barrier.log. All computations use
Fraction: primal feasibility is certified by exact square identities,
the dual is rational, and actual template moments are recomputed.
No grid search, floating root, Lean proof, or full residual cover is
used. The existence/reduction proof is analytical. The alpha bracket
and interpretation of (9) remain explicit upstream inputs.

Reviewed via git show at the actual commits:

* Junqi 306a1405df5cddce43242954eb6a9088c5011d6f,
  workstreams/junqi/j1-localization/residual/moments/README.md,
  especially (9)--(11) and the exact template regression. Receives
  a certified ceiling on R's scalar improvement and an obstruction
  even with exact uniform-pivot moments. Use the separate single-pivot
  or family exclusion; do not spend further dual refinement on this
  already excluded example. S3 does not invalidate his comparison.
* Sicheng 994566d1b464eaa609271013f488902e7e8933c7,
  workstreams/sicheng/lxxvi-j1/HIGH.md. Paired endpoint score bounds
  remain independent tests combined by minimum of score uppers.
  Neither the feasible scalar Pupper nor S3 is an additional debit.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  workstreams/youyang/adaptive-defect-structure/BETTI_LOCAL_ENTRY.md.
  This is not a Betti counterexample or general local-entry theorem.
  Full-free-graph transfer is still required for any score application.

Read the previous-folder finite snapshot proof/log, current R/Q and
related proofs/logs, successful pinned production.log, interface.log
and verify_interface.py. Preserved all successful evidence without
rerunning production. General residual annular separation remains OPEN.
Next: remove already excluded families before attempting a joint cover;
on remaining cells compare single-pivot/rank and paired chronological
tests, preserving their separate budgets. Additional structural or
chronological information is needed where the exact (9) test fails.

Controller owns ledger, ACK, commits, PRs and scheduling. No publication
or ledger mutation is performed; no node is closed. This working HEAD
is provenance, not a new result commit.
