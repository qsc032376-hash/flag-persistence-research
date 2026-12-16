# Retaining the imbalance credit in the pivot comparison

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: 0845f11102ab7c93c43728dcc60d5de41cb7ca54.

## Theorem O (PROVED): exact edge decomposition

Let H be a simple triangle-free graph on n>=2 vertices. Use vertex
mass 1/n and unordered edge mass 1/n^2. Write f=deg(H)/n,
h=|E(H)|/n^2, d_uv=1-f(u)-f(v) on edges,
sigma=integral_edges d, D(v)=integral_(u adjacent v) d_uv,
and I=E[D|1-2f|]. These agree with Theorem N and Junqi's (9).
When h>0 define Q=integral_edges (d-sigma/h)^2 and
R=integral_edges d*(max(f(u),f(v))-1/2)_+. Then exactly

    I = 2sigma^2/h + 2Q + 4R.                         (O1)

All terms are finite, with no missing diagonal or limiting error.
At h=0 define the right side to be zero. The assertion also holds
for finite weighted triangle-free templates and their blow-up limits.

Proof. Triangle-freeness implies f(u)+f(v)<=1 on every edge,
so d>=0 and at most one endpoint has degree above 1/2. Directly,

    |1-2f(u)|+|1-2f(v)|
      =2d+4(max(f(u),f(v))-1/2)_+.

Summing D over vertices counts each unordered edge with the two
displayed endpoint factors. Multiply by d and integrate. Expanding
the centered square gives integral_edges d^2=sigma^2/h+Q.
This proves O1. In particular equality in I>=2sigma^2/h holds
precisely when d is constant almost everywhere on edges and
d*(max(f(u),f(v))-1/2)_+=0 almost everywhere. This includes
zero-defect edges at high-degree endpoints.

## Rational bins, including empty bins and closed cells

Partition original edges into finitely many measurable bins E_j.
Let H_j be their masses and S_j=integral_(E_j) d. Supply a certified
constant a_j>=0 with (max(f(u),f(v))-1/2)_+>=a_j in the bin.
Then

    I >= sum_j [2 S_j^2/H_j + 4 a_j S_j],             (O2)

where a zero-mass bin has S_j=0 and contributes zero. This follows
from Cauchy--Schwarz on each bin and the preceding edge identity.
The sum is at least 2sigma^2/h, by a second Cauchy--Schwarz.

For arbitrary rational t_j>=0, the division-free certificate is

    I >= sum_j [4(t_j+a_j)S_j - 2t_j^2 H_j].          (O3)

Indeed 2d^2>=4t_j d-2t_j^2 pointwise. If only bounds
S_j>=Slo_j>=0 and H_j<=Hhi_j are supplied, replace S_j by Slo_j
and H_j by Hhi_j in O3 and maximize the result with zero.
No sign changes or division at empty-bin faces occur. Closed degree
bins may overlap only on boundaries that are allocated once; lower
endpoint bounds for a_j remain valid on either allocation.
These are necessary graph constraints, not a realization assertion.

## Explicit score interface (CONDITIONAL)

Keep the notation of Theorem N, with C=833/200,
lambda=(2C+1)/(4C), A=1/2+2C lambda^2, and let Plo be any
certified lower bound for its pivot penalty. Put

    c1(h)=2C+1/2-(4C+5/2-2C lambda^2)h,
    c2=2C(2-lambda)^2.

Under Junqi's full chronological comparison (9), for every completion,

    B_*-q+h/(2n^2)
      >= (529/2500)m^2-c1(h)sigma+c2 sigma^2+Plo+(127/100)Ilo, (O4)

where Ilo may be the maximum of the coarse bound and O3, and m
is the same prescribed-edit/split quantity as in that comparison.
For a closed parameter cell h in [hl,hu], sigma in [sl,su], sl>=0,
with c1(hl)>=0, m>=ml>=0 and uniform Plo,Ilo, a sufficient rational
margin is

    eta=(529/2500)ml^2-c1(hl)su+c2 sl^2+Plo+(127/100)Ilo.

The coefficient subtracted from c1 is positive, so c1 decreases;
the endpoint choices therefore give a valid lower bound. If eta>0,
the cell has q<=B_*-eta+h/(2n^2), including its faces. In a limiting
cell omit the finite error. Fixed-annulus coverage requires every
feasible cell to satisfy a positive test, with a uniform minimum.
This note supplies no such full cover or new annular cutoff.

O1 adds the credit (127/100)(2Q+4R) relative to the coarse
imbalance substitution in the SAME comparison. It does not add
losses from separate comparisons. Sicheng's paired endpoint upper
must still be combined by taking the minimum of score uppers.

## Strictness example and limitations

The complete biclique with masses 27/100 and 72/100 and isolated
mass 1/100 has h=243/1250 and constant edge deficit 1/100.
Thus Q=0 but R=h*(1/100)*(22/100)>0. It disproves sharpness
of the coarse imbalance bound for that fixed template; it is NOT
a counterexample to the extremal conjecture. The exact added score
credit is recorded in imbalance.log. This family is already covered
by upstream exclusions; no new excluded family is claimed.

## Replay and handoff

Run from the repository root:

    python -BS workstreams/junrui/v2/c65d0014fec2134c8070/imbalance.py

The Fraction-only checker exhausts triangle-free graphs through five
vertices and checks O1, coarse dominance, three-bin O2 and outward O3,
including empty bins and degree boundaries. It separately checks the
weighted example. Actual output and exit status are in imbalance.log.
These regressions are COMPUTATIONALLY CERTIFIED, not a proof of O4's
upstream chronology or a complete residual cover. No Lean run.

Reviewed via git show in this continuation:

* Junqi 306a1405df5cddce43242954eb6a9088c5011d6f: residual index and
  moments/README.md. Receives O1--O3 to retain the imbalance term in
  (9), jointly with N's penalty. His rank/curvature comparison remains
  an explicit dependency of O4; newer residual cutoffs not replayed.
* Sicheng 994566d1b464eaa609271013f488902e7e8933c7: HIGH.md. Receives
  a separate pivot score certificate, not an extra endpoint-price debit.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5:
  BETTI_LOCAL_ENTRY.md. Betti use still needs full-free-graph transfer;
  arbitrary initial triangle-free segments are not sufficient.

Resumed prior finite snapshot and pivot proofs and their logs; read
verify_interface.py, interface.log and successful pinned production
records without rerunning or changing them. General residual separation
is OPEN. Next: choose feasible edge-moment bins and certify O4 jointly
with N on the updated residual. Controller retains scheduling, ledger,
ACK, Git commits and PR publication. No node closure.
