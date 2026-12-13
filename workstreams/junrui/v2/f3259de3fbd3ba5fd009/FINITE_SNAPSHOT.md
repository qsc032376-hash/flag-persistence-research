# Finite snapshot premises, with diagonal terms

Node LXXVI-J1; task J1-20261213-14-R; status PARTIAL.
Observed HEAD: 1b88686ad859594f29a0fd327ac13d7a225141a5.
This supplies an independent finite proof of the graph snapshot premises
previously assumed in SNAPSHOT_ROUNDING.md. It does not replay the
production high-tail integral or extend the annular cutoff.

## Theorem (PROVED)

Let H be a simple triangle-free graph on n>=2 vertices, and J any simple
supergraph on the same vertices. Give each vertex mass 1/n. A live edge
is an edge uv of H with no common neighbor in J. Uniformly multiply all
live edge weights by theta in [0,1]. Define f=deg_H/n, m=1-deg_J/n,
g=theta*deg_live/n, h=|H|/n^2, L=theta*|live|/n^2, mu=E m and
sigma=(number of unordered induced one-edge triples of H)/n^3.
Expectations are uniform over vertices. Put V=Var(f) and r=min m.
Then, exactly, with no asymptotic error,

    V=h-4h^2-sigma,
    E(gm)>=L,
    E(fm)>=R:=L+2r(h-L),
    0<=Var(m)<=B:=mu(1-mu)-R-r(1-mu-2h),
    max(0,R-2h*mu)^2<=V*B.

Every complement C_v of an open J-neighborhood covers the live graph,
has mass m(v), and satisfies E[f 1_C_v]>=L. Consequently

    L<=2h*m(v)+sqrt(V*m(v)*(1-m(v))).

In addition, for any 0<=z<=r with z<1/2, lambda>0, c>=0 and p>=0,
define A and K exactly as in HIGH.md (A uses numerator
x-z+b+lambda*(d-c)^2, 0<d<=1-x). Then

    L*K<=mu-z+p*r+lambda*(V+(2h-c)^2).

This statement includes arbitrary completions: each of their snapshots
is a supergraph J. It also includes empty live sets, theta=0, V=0,
and complete J. No extremizing or near-extremizing assumption is needed.

## Proof

Write M=|H| and W=sum_v binom(deg_H(v),2). Triangle-freeness gives
sigma*n^3=M(n-2)-2W: counting a chosen edge with a third vertex
counts each two-edge triple twice and each one-edge triple once.
Also E f^2=(2M+2W)/n^3 and E f=2h. This proves the variance identity.
In particular discarding the diagonal correction 2M would be incorrect
in the finite statement.

For a live edge uv the two open J-neighborhoods are disjoint, so
m(u)+m(v)>=1. Summing over thinned unordered live edges proves
E(gm)>=L. Each C_v covers those edges: two endpoints outside C_v
would have v as a common neighbor. The complement includes v itself;
no exceptional endpoint or diagonal term is dropped. Summing original
degrees on C_v counts every live edge at least once and proves the
cover integral bound (also after thinning). Cauchy--Schwarz applied to
f-2h and 1_C_v-m(v) proves the displayed cover inequality.

Pointwise 0<=g<=f<=1-m. Therefore E[(f-g)m]>=r E(f-g)=2r(h-L),
giving E(fm)>=R. The inserted degree i=1-m-f is nonnegative, with
E i=1-mu-2h. The identity m^2=m-fm-mi and E(mi)>=r E i give
Var(m)<=B. Since Cov(f,m)=E(fm)-2h*mu>=R-2h*mu, covariance
Cauchy--Schwarz gives the squared positive-part bound, even when V=0.

For the paired statement choose a vertex attaining r and take its C_v
as C. The vertex cost m-z+p*1_C+lambda*(f-c)^2 is nonnegative.
When f>0 it is at least f*A(m,p*1_C), hence at least
g*A(m,p*1_C). When f=0, g=0 and the nonnegative cost can be discarded
without evaluating A at m=1. A is nonnegative and increasing in both
its arguments x and b. Sort each live edge so m(u)<=m(v), and put
x=min(m(u),1/2). Then m(u)>=x and m(v)>=1-x. At least one endpoint
is in C, so its summed A charges are at least K, including when both
are in C. Sum the thinned unordered edges. The total vertex cost is
mu-z+p*r+lambda*E(f-c)^2, as asserted. This proves the graph lemma
independently of the integer pricing implementation.

## Exact verification and boundaries

Run from the repository root:

    python -BS workstreams/junrui/v2/f3259de3fbd3ba5fd009/finite_snapshot.py

Exit 0. Actual stdout is in finite_snapshot.log. The standard-library
checker exhausts all 438 labeled triangle-free H on n=2,...,5 and
all 43,833 supergraphs J, checking 218,468 diagonal-inclusive covers
and 131,499 thinned snapshots (theta=0,1/2,1). There are 1,543
zero-variance snapshots. It uses integer masks and Fraction only.

The paired regression uses lambda=7/2, c=1/3, p=1/5 and
z=min(r,(n-1)/(2n)). It minimizes A over the finite possible positive
original degrees k/n, and K over x=j/(2n), max(1/n,z)<=x<=1/2,
with both price orientations. These bounds apply to the finite graphs:
the actual x=min(m(u),1/2) is on this grid, and actual f is in the
degree domain. This is NOT a numerical certification of the continuum
K or of the production dual table; the analytical proof above uses
the continuum definitions. The finite-domain bound can be stronger.

During development an empty finite degree domain at x<1/n caused a
ValueError. Restricting x>=1/n fixed the checker: every omission
includes the diagonal, so no actual edge needs the discarded x range.
This was a checker error, not a failed graph inequality or conjecture
counterexample. All final checks passed; no failed assertion is hidden.

## Interfaces, dependencies and remaining work

Inspected via git show at actual revisions in this execution:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7:
  HIGH.md and high.cpp. This proof discharges the finite snapshot-cover,
  covariance and paired-charge premises of the earlier rounding audit.
  The static comparison, its limiting integration interface, and the
  production uniform loss 1649793714680991/10^18 are still dependencies.
* Junqi fb073b762606464a43855d2b7b28f51df7330990: ANNULI.md.
  The previously certified sigma<=5s^2/44 strip and its rank/curvature
  inputs are unchanged. This note supplies no stronger deletion price.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5:
  BETTI_LOCAL_ENTRY.md. These are designated-lifetime graph inequalities;
  applying them to Betti persistence still requires the full-free-graph
  transfer. An arbitrary chosen initial prefix is not enough.

Classification: finite graph lemmas PROVED; exhaustive regressions
COMPUTATIONALLY CERTIFIED; global high-tail numerical exclusion remains
CONDITIONAL here; full residual annular separation OPEN. No new
counterexample, cutoff improvement, Lean verification, or node closure.
Next: independently replay the production high-tail integral; then seek
a joint chronological estimate for the remaining sigma>5s^2/44 domain.
The controller owns publication and ledger updates; neither is done here.
