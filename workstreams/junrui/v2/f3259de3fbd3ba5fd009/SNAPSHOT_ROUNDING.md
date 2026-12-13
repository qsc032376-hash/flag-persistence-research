# J1 snapshot rejection: rounding, thinning and integer ranges

Task J1-20261213-14-R; node LXXVI-J1; status PARTIAL.
Observed HEAD: b49f0326d89326d8d42ee404da23d99c88223a27.
This continues PRICE_ROUNDING.md without repeating its endpoint theorem.

## Sound rejection theorem (PROVED, conditional graph interface)

Assume the snapshot inequalities in Sicheng's HIGH.md at
994566d1b464eaa609271013f488902e7e8933c7. Use normalized units in this
section. Let h lie in [h0,h1], actual variance be at most v, and actual
mean omission be at most M<=1/2. Let L<=h1 be a trial live mass.
All assertions of rejection concern a snapshot with actual live mass
at least L: thin its live edges uniformly to mass L first.

The cover inequality L<=2h m+sqrt(V m(1-m)) implies that every omission
m is at least the smaller root of

    (4h1^2+v) z^2 - (4h1 L+v) z + L^2 = 0.

For the minimum omission it suffices to consider m<=1/2; the relaxed
cover expression increases on that interval. The root lies in [0,1/2]
because L<=h1. Replacing its square root by a ceiling, then rounding
the resulting root down and clamping at zero, gives a valid lower
bound z. This remains true at v=0, L=0 and a zero discriminant.
For negative integer numerators, truncation toward zero followed by
clamping agrees with flooring followed by clamping.

Let a be any upper rounding of 2h1 M, b an upper rounding of M(1-M),
R a lower rounding of L+2z max(0,h0-L), and let t be a lower rounding
of z max(0,1-M-2h1). Set B=b-R-t and d=max(0,R-a).
Then every feasible snapshot satisfies

    B>=0,                 d^2<=v B.                       (S)

Proof: E(fm)>=E(gm)+z E(f-g)>=L+2z(h-L)>=R, since h>=L
for the thinned graph. Also E(1-m-f)=1-mu-2h>=0, so
E[m(1-m-f)]>=z max(0,1-M-2h1)>=t. Hence
Var(m)<=mu(1-mu)-R-t<=B. Cov(f,m)>=R-2h mu>=R-a.
Cauchy--Schwarz and Var(f)<=v prove (S). In particular replacing the
inserted-degree factor by its positive part is justified by its actual
nonnegativity; it is not an unrestricted manipulation of a signed term.

In high.cpp, v is rounded UP: lo-4*lo*lo/S-sig equals the ceiling of
the unrounded variance bound in scale S. The density parabola decreases
for h>=.1945. The source's a,b round up, while R and t round down.
Thus its covariance rejection has the direction required by (S).
The previously proved paired-table bounds give the other rejection
test, with an upper fee and upper interval endpoint for positive prices.

## Bisection does not require a monotone rounded predicate

A rejected trial L excludes every larger actual live mass by thinning.
When the initial top=min(h1,e) rejects, high.cpp retains a rejecting
upper endpoint U at every update; a passing midpoint changes only the
lower endpoint. On termination, actual live mass is below U. A passing
initial top instead uses the unconditional cap h1. Since e is a lower
bound on the static envelope throughout the time interval, the credited
loss e-U is valid. Feasibility of a passing lower endpoint is never
needed. This also explains why the comparison loop may start from the
lower endpoint inherited from the paired loop. A rounded predicate can
fail monotonicity without invalidating this upper-endpoint argument.

This proves correctness of these algorithmic implications, NOT that the
computed production loss has any particular value.

## Machine-range audit (PROVED integer bounds; no sanitizer run)

The accompanying script checks conservative upper bounds against 2^63
and 2^127. They cover the accepted CLI ranges in the inspected high.cpp:
38000000<=sig<=41200000, 500<=dh<=50000, 500<=n<=20000,
with the fixed S=10^9, step=10^5 and the 30 source dual parameters.
This is not an audit of check_pairs.cpp or of a different parameter grid.

Every evaluated density has lo<S/4, hi<=H=S/4+50000, and
0<=V<=S/16+1. Trial l<=hi; the root bound gives 0<=z<=S/2.
Consequently the rounded R<=max(l,lo)<=H. Centers satisfy c<=3S/8;
abs(2h-c)<=3S/8 over the evaluated density cells. Thus fees are less
than 3S. Table values are nonnegative and capped at 10S.
All A calls have 0<=x-z+price<=S and cap=S-x>=.3S.

The script explicitly bounds the root radicand and numerator, endpoint
price calculations, fee numerator, time-point polynomials, signed-square
tests, dual products, and accumulated losses. Source inspection confirms
the large products are widened BEFORE multiplication. Unwidened products
include 2*z*max(0,lo-l), diff*diff, V*bracket, l*table[j], and the dual
right side; their printed bounds are strictly below signed 64-bit range.
The largest printed 64-bit bound is 2859375011000000000. Negative
bracket products are also bounded in absolute value, although the source
short-circuits on a negative bracket.

Time-point arithmetic uses widened u,v, with u<=40000 and v<=20000.
The scaled numerator is at most 25*20000^4*S, within 128 bits. Widths
sum to at most S/2; even allowing an individual downward rounding to
-1, the total absolute width is at most S/2+2n. The loss accumulator
bound printed by the script includes this allowance. The root routine
corrects the floating initial estimate using exact squared comparisons;
its corrected roots and neighboring integers fit signed 64 bits.
As usual this assumes a conforming finite sqrt initial estimate and
the stated signed integer widths, not faulty hardware or a changed build.

## Replay, interfaces and remaining dependency

Run `python -BS workstreams/junrui/v2/f3259de3fbd3ba5fd009/snapshot_audit.py`.
Actual stdout is in snapshot_audit.log. The exact regression exhausts
2,380 small-scale roots, including 611 zero-variance cases, checking the
cover polynomial and its vertex with Fraction. These finite tests are
regressions of the universal root argument, not a proof by sampling.
The separate range checks use arbitrary-precision integers.

Re-read via git show: Sicheng HIGH.md/high.cpp at
994566d1b464eaa609271013f488902e7e8933c7; Junqi ANNULI.md at
fb073b762606464a43855d2b7b28f51df7330990; Youyang BETTI_LOCAL_ENTRY.md
at 8062abac0d911696285a2959bd60bb2aff13e2d5.

Sicheng receives an audit of rejection rounding, upper-endpoint bisection
and high.cpp integer ranges. His static comparison and graph snapshot
lemmas remain upstream assumptions. The numerical uniform loss
1649793714680991/10^18 has NOT been independently replayed here.
Junqi's existing N=44/5 annular certificate is unchanged. Youyang must
retain the full-free-graph transfer for any Betti consequence; this note
only addresses designated lifetimes. No new exclusion constant, graph
counterexample, full-annulus proof, or Lean verification is claimed.
The residual sigma>5s^2/44 remains OPEN. Next: production full-loop replay
in a supported compiler environment and a joint chronological inequality
for the remaining high-variance domain. No compiler named c++, g++, or
clang++ was found on PATH in this execution.
