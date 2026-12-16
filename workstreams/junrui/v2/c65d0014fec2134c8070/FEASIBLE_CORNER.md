# Variance-constrained corner certificate

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Actual working HEAD: 06b88d19b6e43df0d9cb87819436f8d2d4877ee7.
Resumes the previously untracked feasible_corner.py and Theorem P.

## Theorem Q (PROVED scalar statement)

Use C, lambda, b, c, zeta and Phi exactly as in CORNER.md:

    C=833/200, lambda=(2C+1)/(4C), zeta=127/100,
    b=4C+5/2-2C lambda^2, c=2C(2-lambda)^2,
    Phi(h,t)=-(2C+1/2-bh)t+(c+2zeta/h)t^2.

Let H0=389/2000, H1=1/4, S=409/10000 and g(h)=h-4h^2.
Take any closed rational box

    H0<=hl<=hu<=H1, 0<=sl<=su<=S, 0<=vl<=vu.

Its moment-feasible subset consists of (h,t) in the density/triple box
with vl<=g(h)-t<=vu. It is empty if and only if

    g(hu)>su+vu or g(hl)<sl+vl.                         (Q1)

Otherwise define h* to be hl if g(hl)<=su+vu, and otherwise the unique
root in [hl,hu] of g(h*)=su+vu. Put t*=min(su,g(h*)-vl).
Then the EXACT minimum of Phi on this subset is Phi(h*,t*).
Moment feasibility here does not assert graph realizability.

Proof. Since g'(h)=1-8h<0 on the entire density interval, its image is
[g(hu),g(hl)]. A feasible t exists exactly when g(h) belongs to
[sl+vl,su+vu]; interval intersection proves Q1. The smallest feasible
density is h*. For each feasible h the largest feasible triple mass
is t(h)=min(su,g(h)-vl). It is at least sl and at least g(h)-vu,
so it is feasible. Theorem P says Phi increases in h and decreases
strictly in t. As t(h) is nonincreasing, Phi(h,t(h)) is nondecreasing.
It therefore attains its minimum at h*. Compactness retains every
equality face, even when the feasible set is a single irrational point.

## Rational enclosure without discarding a root face

The checker uses exact bisection to produce lo<=h*<=hi. If h*=hl,
lo=hi=hl; otherwise maintain g(lo)>=su+vu>=g(hi). After k steps
the width is (hu-hl)/2^k. Define

    L=Phi(lo,min(su,g(lo)-vl)),
    U=Phi(hi,max(0,min(su,g(hi)-vl))).                 (Q2)

Then L<=Phi(h*,t*)<=U, and L>=Phi(hl,su). The lower argument
is in [sl,su], since lo<=h*. The upper argument is in [0,su]
and no larger than t*. The same two monotonicities prove both
inequalities, even if hi itself is infeasible. Both endpoints converge
to the true minimum by continuity. The script uses 64 steps. It asserts
U-L<10^-16 for its tested cells; this precision claim is a regression
result for those cells, not a universal bound for arbitrary input boxes.

This gives strict improvements when the old corner violates the
variance bounds. For the box [1/5,6/25] x [1/100,1/50] x [0,4/625],
h*=11/50 and t*=1/50. Its exact improvement over Phi(1/5,1/50) is
56418213/9163000000. For [6/25,1/4] x [0,1/50] x [1/1000,1/100],
h*=6/25 and t*=43/5000; the improvement is
55104084107/1190000000000. These are scalar examples, not graph witnesses.

## Score interface (CONDITIONAL)

For triangle-free designated originals and arbitrary completions use
unordered normalized masses, h=|E|/n^2, sigma=induced one-edge triples/n^3,
and V=Var(deg/n). The exact finite identity V=g(h)-sigma was proved
in the previous folder's FINITE_SNAPSHOT.md, including diagonal terms.
Thus Q applies to finite graphs as well as their limiting moments.

Assume the complete chronological comparison (9) at the Junqi pin below.
Use its definition of m and P_J, and I=E[D|1-2f|]. If throughout the
moment-feasible cell one has m>=ml>=0, P_J>=Plo and
I-2sigma^2/h>=Elo>=0, then

    B_*-q+h/(2n^2) >= eta,
    eta=(529/2500)ml^2+Plo+zeta*Elo+L.                (Q3)

A positive eta certifies a limiting cell gap; the finite gap is
eta-h/(2n^2). This simply substitutes Q2 into P's same comparison;
it does not add a second copy of the coarse imbalance credit.
Use the maximum of alternative lower bounds for P_J, not their sum.
An annular theorem requires coverage of all feasible statistics at
s=D_*>=rho and a positive common eta. Neither is supplied here.

## Actual evidence and team interface

Command: python -BS workstreams/junrui/v2/c65d0014fec2134c8070/feasible_corner.py
Exit 0; actual output is in feasible_corner.log. It checks 1,000 boxes,
829 empty boxes, 516 feasible rational point regressions, 45 root cells,
113 strict improvements, equality faces and an irrational singleton.
All calculations use Fraction. The continuum proof is above; sampled
points alone do not prove Q. No Lean verification or new production run.

Reviewed with git show at actual full revisions:

* Junqi 306a1405df5cddce43242954eb6a9088c5011d6f:
  workstreams/junqi/j1-localization/residual/moments/README.md, particularly
  comparison (9). Receives Q3 with the previous N pivot and O excess
  certificates. Rank, curvature and chronology inputs remain dependencies.
* Sicheng 994566d1b464eaa609271013f488902e7e8933c7:
  workstreams/sicheng/lxxvi-j1/HIGH.md. Receives exact moment-cell
  rejection Q1 and a separate score upper Q3. Combine with the paired
  endpoint upper by minimum; do not add the two losses. Successful
  production.log, verify_interface.py and interface.log were read and
  preserved. No repeated production replay was needed.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5:
  workstreams/youyang/adaptive-defect-structure/BETTI_LOCAL_ENTRY.md.
  Betti use still requires full-free-graph transfer. This scalar theorem
  does not establish general local entry or apply to an arbitrary prefix.

Q is PROVED; regression arithmetic is COMPUTATIONALLY CERTIFIED; Q3 is
CONDITIONAL. No conjecture counterexample or new annular cutoff is claimed.
The unresolved task is a uniform positive gap on the remaining residual
annulus. Next combine certified m, P_J and excess bounds with Q3 in an
actual residual cover and retain nonpositive cells as OPEN. Controller
retains ledger, scheduling and publication; no shared node is closed.
