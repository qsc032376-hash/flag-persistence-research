# Coupled moment terms attain their worst value at one corner

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: fbde77ea5e0fb63ecc2f68437de6d8f7222dd75c.

This extends O4 without repeating the successful production replay or
claiming a new excluded annulus. It removes an avoidable interval loss
when the coarse imbalance credit is used jointly with the pivot penalty.

## Theorem P (PROVED scalar statement)

Set C=833/200, lambda=(2C+1)/(4C), zeta=127/100,
b=4C+5/2-2C lambda^2, c=2C(2-lambda)^2,
c1(h)=2C+1/2-bh, and

    Phi(h,sigma)=-c1(h)sigma+(c+2zeta/h)sigma^2.

On the entire closed rectangle

    389/2000 <= h <= 1/4, 0 <= sigma <= 409/10000,

Phi is nondecreasing in h and strictly decreasing in sigma.
Consequently its exact minimum on ANY closed subrectangle
[hl,hu] x [sl,su] is Phi(hl,su), including zero-width sides.
This statement concerns the scalar relaxation; the minimizing corner
need not satisfy sigma<=h-4h^2 or be realizable by a graph.

Proof. Put H0=389/2000, H1=1/4, S=409/10000. The exact rational
certificate corner.py checks the two fixed positive numbers

    b-2zeta*S/H0^2 > 0,
    c1(H1)-2(c+2zeta/H0)*S > 0.

The first bounds the factor in partial_h Phi
=sigma*(b-2zeta*sigma/h^2). The second bounds -partial_sigma Phi
=c1(h)-2(c+2zeta/h)sigma below, using b,c>0. These inequalities
prove the claim on the continuum, not just sampled points.
Equivalently the two exact differences checked in the script have
the asserted signs. At sigma=0 the density derivative vanishes.

## Score interface (CONDITIONAL on comparison (9))

For triangle-free designated originals, arbitrary completion and
unordered normalized masses, retain all definitions in N and O.
On a closed cell suppose m>=ml>=0, P_J>=Plo, and

    I-2sigma^2/h >= Elo >= 0.

The latter can use O1 with Elo=2Qlo+4Rlo. Zero is always valid.
Then Junqi's comparison (9) gives, throughout the cell,

    B_*-q+h/(2n^2) >= eta,
    eta=(529/2500)ml^2+Plo+zeta*Elo+Phi(hl,su).

Thus eta>0 supplies a closed-cell limiting gap, and a finite gap
eta-h/(2n^2). The scalar minimum is exact, but the complete margin
may be conservative because m, P_J and E share the same graph.
A lower bound on I alone must NOT be added as Elo: Elo bounds only
the excess above 2sigma^2/h. One safe conversion from I>=Ilo is
Elo=max(0,Ilo-2su^2/hl). Otherwise use O's direct excess decomposition.

Compared with bounding the three signed terms independently using
I>=2sl^2/hu, the improvement is exactly

    c(su^2-sl^2)+2zeta*(su^2/hl-sl^2/hu) >= 0.

This is a certificate improvement, not evidence that a feasible graph
has a new gap. A complete feasible cover and positive minimum eta
remain missing. Uniform annular separation is OPEN.

## Evidence and team interface

Actual command: python -BS workstreams/junrui/v2/c65d0014fec2134c8070/corner.py.
See corner.log for exact derivative margins, 800 closed rectangles,
7,200 point/identity checks and an explicit improvement. The analytic
proof uses the two global sign certificates; the points are regressions.
No graph enumeration, new production run or Lean verification is claimed.

Reviewed using git show at actual commits:

* Junqi 306a1405df5cddce43242954eb6a9088c5011d6f,
  j1-localization/residual/moments/README.md: supplies comparison (9),
  rank/curvature and the exact definition of m. Receives P as a rational
  cell test jointly usable with N and O. His other exclusion certificates
  were not independently replayed in this continuation.
* Sicheng 994566d1b464eaa609271013f488902e7e8933c7,
  lxxvi-j1/HIGH.md: receives a separate sufficient score test. Combine
  its upper with the endpoint-price upper by minimum, not by adding
  losses from different comparisons.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  adaptive-defect-structure/BETTI_LOCAL_ENTRY.md: Betti use still depends
  on full-free-graph transfer. P does not certify local entry.

Prior finite snapshot, N and O proofs/logs were resumed. Successful
production.log, interface.log and verify_interface.py were inspected
and preserved. No conjecture counterexample or new cutoff is claimed.
Next: certify simultaneous m, P_J and excess bounds on feasible residual
cells, apply this corner formula, and retain cells with eta<=0 as open.
Scheduling, ACK, ledger, commits and publication remain controller-owned.
