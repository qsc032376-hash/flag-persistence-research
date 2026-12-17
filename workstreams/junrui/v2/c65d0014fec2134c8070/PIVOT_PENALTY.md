# Rational interface for Junqi's retained pivot penalty

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: 340eb501884bd968615dabc649e1484bb710a311.

This independently audits equations (10) and (11) in Junqi's
`j1-localization/residual/moments/README.md` at
306a1405df5cddce43242954eb6a9088c5011d6f and supplies rational
certificates for their use on closed parameter cells. It does not
repeat the production integral or claim a new annular cutoff.

## Theorem N: finite pivot identities and rational lower certificates

Let H be any simple triangle-free graph on n>=2 vertices, with uniform
vertex measure. Set f=deg(H)/n, h=|E(H)|/n^2, K its normalized adjacency
operator, i=h-Kf, D=f(1-f)-Kf, sigma=E i, X=i-sigma,
Y=D-2sigma, Z=(f-1/2)^2, z=Z-E Z, W=sigma(h-sigma).
For any rational C>1/2 put

    lambda=(2C+1)/(4C), A=1/2+2C lambda^2, k=2C-1,
    R1=E[i(h-i)], Rlambda=E[(Y-lambda X)^2],
    P=A R1+2C Rlambda, T=E X^2, U=E z^2.

All masses use unordered edge and triple normalization. Then

    0<=i<=h, 0<=D<=f, E D=2sigma, z=X-Y,
    R1=W-T,
    P=A W-3T/2+2C U-k E(Xz).                         (N1)

If 0<=T<=Tbar<=W and U<=Ubar, then for every rational b>0,

    P >= A W-(3/2+b)Tbar
             + min(0,2C-k^2/(4b))*Ubar.              (N2)

Also P>=A(W-Tbar). For h>0, every rational r>0 gives

    P >= (lambda W+2sigma^2)^2 / D_r,
    D_r=[h+lambda^2 W+lambda(r h+W/r)]/A+W/(2C). (N3)

Take the maximum of these lower bounds and zero, never their sum.
For h=0 all graph quantities vanish and use P>=0 instead of N3.
There is no division by W, Tbar or Ubar; equality and zero-variance
faces are retained. No restrictions on completion or edit are needed.

### Proof and audit of the source formulas

N(v) is independent. Thus Kf(v) is precisely the mass of edges
crossing N(v), at most h. For uv in H, f(u)+f(v)<=1. Hence
D(v)=n^{-1} sum_(u~v)(1-f(u)-f(v)) lies in [0,f(v)].
Counting gives E i=h-E f^2=sigma and E D=2sigma, including finite
diagonal terms. The centered identity z=X-Y follows from D-i=f(1-f)-h.
Expansion yields N1; in particular the coefficient of T is -3/2,
not +1/2. The R3/2 debit used in the weaker comparison is unavailable
here, exactly as Junqi warns.

Young's inequality k E(Xz)<=b T+k^2 U/(4b), substituted in N1,
proves N2 using the sign of each coefficient. The bound
P>=A(W-Tbar) follows directly from its nonnegative-square definition.
Optimizing the exact covariance relaxation instead gives
v=min(sqrt(Ubar),k sqrt(Tbar)/(4C)) at T=Tbar, and
A W-3Tbar/2+2C v^2-k sqrt(Tbar)v. This verifies source (10),
including degenerate sides. N2 avoids square roots in a certificate.

For N3, 0<=Ki<=hf and self-adjointness give E(f Ki)=E(i Kf)=R1.
Since i,D,f are nonnegative and D<=f,

    (E iD)^2 <= (E if)^2 = (E Ki)^2 <= E(Ki)^2 <= h R1.

Moreover E iD >= 2sigma^2+lambda T-sqrt(T Rlambda).
Use T=W-R1 and 0<=R1,T<=W to obtain

    lambda W+2sigma^2
      <= (sqrt(h)+lambda sqrt(W))*sqrt(R1)+sqrt(W Rlambda).

Weighted Cauchy gives source (11). Finally
2sqrt(hW)<=r h+W/r bounds its denominator above by D_r.
The denominator is positive for h>0. This proves N3 without a
floating-point square root. These arguments are analytic proofs,
not deductions from the finite regression.

### Cell interface and score use

For uncertain cells, use certified bounds Wlo<=W<=Whi,
sigma>=sigmalo>=0, h<=hhi, T<=Tbar and U<=Ubar. N2 uses Wlo
in its positive term, Tbar in its negative term, and Ubar with the
displayed nonpositive coefficient. A(W-Tbar) uses Wlo as well.
N3 uses (lambda Wlo+2sigmalo^2)^2 in the numerator and
[hhi+lambda^2 Whi+lambda(r hhi+Whi/r)]/A+Whi/(2C)
in the denominator, provided Wlo>=0 and that denominator is positive.
Maximize with zero. No independent favorable endpoint choices are used.
The finite exact choice Tbar=W, Ubar=Var(f) is always valid:
the map f -> (f-1/2)^2 is 1-Lipschitz on [0,1]. Tighter caps from
Junqi may be supplied after outward enclosure.

For C=833/200 these certificates replace only P_J in Junqi's (9).
All other terms, including the imbalance credit and post-insertion
finite error h/(2n^2), must remain in that same comparison. If its
resulting limiting loss lower bound is eta>0 throughout a closed
cell, that cell has q<=B_*-eta. This is a sufficient interface;
no complete residual-cell cover or positive new eta is supplied.
Endpoint-price score uppers are separate bounds: take their minimum,
do not subtract N2/N3 from Sicheng's production upper.

## Verification and team handoff

Run `python -BS workstreams/junrui/v2/c65d0014fec2134c8070/pivot_penalty.py`.
The script uses Fraction arithmetic, exhausts triangle-free graphs
through five vertices, checks N1, the operator inequality, both rational
certificates and conservative uncertain-cell versions, and includes
the .48/.50/.02 isolate example from the source. Actual output is in
pivot_penalty.log. No Lean proof or full residual replay is claimed.

Reviewed via git show: Junqi's above moments note and residual index at
306a1405df5cddce43242954eb6a9088c5011d6f; Sicheng HIGH.md at
994566d1b464eaa609271013f488902e7e8933c7; Youyang BETTI_LOCAL_ENTRY.md
at 8062abac0d911696285a2959bd60bb2aff13e2d5.
Junqi receives independent confirmation of (10)/(11) and rational
cell formulas; his full chronological comparison (9) is still an
upstream dependency, not independently proved here. Sicheng receives
a separate sufficient score test for integration, with no double
counting against paired prices. Youyang requires full-free-graph
transfer for Betti use. General residual separation remains OPEN.
The newer s^2/5, .040875 and variance cutoffs remain conditional here
on Junqi's other analytical inputs and unreplayed certificates.

Read and preserved the previous finite snapshot proof/log and successful
production/interface evidence. All new writes stay in the assigned
output folder; ledger and publication remain controller-owned.
