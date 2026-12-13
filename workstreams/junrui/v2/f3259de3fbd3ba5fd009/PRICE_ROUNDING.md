# Universal endpoint rounding and paired-cell audit

Task J1-20261213-14-R, node LXXVI-J1. New analytical audit, not a new
high-defect cutoff. Working HEAD: 160b7983cab928ed66b492cf6109c0a2679fedaa.

Reviewed by git show: Sicheng's HIGH.md, high.cpp and check_pairs.cpp at
994566d1b464eaa609271013f488902e7e8933c7; Junqi's ANNULI.md at
fb073b762606464a43855d2b7b28f51df7330990; Youyang's BETTI_LOCAL_ENTRY.md
at 8062abac0d911696285a2959bd60bb2aff13e2d5. No upstream code executed.

## Exact scalar theorem (PROVED)

Let S,w be positive integers, c>=0 an integer, 0<=z<=x<S integers,
and p>=0 an integer. Put delta=x-z+p, B=w*c^2+100*S*delta,
v=S-x. Define y by:

* If w*v^2<=B, y=floor((B+w*v^2-2*w*c*v)/(100*v)).
* Otherwise, t=ceil(sqrt(w*B)) and
  y=max(0,floor((2*(t-1)-2*w*c)/100)).

Then y>=0 and for EVERY real d with 0<d<=v,

    w*(d-c)^2 + 100*S*delta >= 100*y*d.              (P)

This has no numerical restriction on S or w beyond those stated.
In normalized units, y/S is a lower bound for HIGH's A(x/S,p/S)
with z normalized by S, lambda=w/100 and center c/S.

Proof. Dividing the left side by d gives
H(d)=w*d+B/d-2*w*c. If w*v^2<=B, its derivative w-B/d^2
is nonpositive on (0,v], so H(v) is its minimum. Its numerator
is w*(v-c)^2+100*S*delta>=0. Taking the floor proves (P),
including the equality w*v^2=B.

In the other branch B may be zero. For B>0 the unrestricted minimum
is 2*sqrt(w*B)-2*w*c, by AM-GM; for B=0 its infimum is zero
(then c=delta=0). Since t-1<sqrt(w*B), the un-clamped integer
price is below this infimum. Also H(d)>=0 directly from its original
sum of nonnegative terms. Clamping the price up to zero is therefore
safe. This proves (P), including B=0 and perfect-square radicands.

The C++ implementation truncates signed division toward zero. In the
cap branch its numerator is nonnegative. In the interior branch a
negative numerator is followed by max(0,...); truncation and floor
therefore give the same final answer. The Python implementation's use
of floor division does not hide a signed-rounding difference. The C++
root routine's correction loops return ceil(sqrt(w*B)) provided its
integer arithmetic does not overflow. This theorem is about exact
integers; it is not a new machine-overflow certification.

## Paired-cell theorem (PROVED)

Fix real z in [0,1/2), lambda>0, c>=0 and price p>=0, and define
A(x,b)=inf_{0<d<=1-x}(x-z+b+lambda*(d-c)^2)/d for z<=x<1.
It is nonnegative, increasing in x, and increasing in b: increasing x
both restricts the domain and increases each remaining numerator.

For any partition z=x_0<...<x_m=1/2, obtain lower bounds a_i(b)
for A(x_i,b) and a'_i(b) for A(1-x_{i+1},b). Then

    K0=min_i min(a_i(p)+a'_i(0), a_i(0)+a'_i(p))

is a lower bound for HIGH's continuum K. For x in [x_i,x_{i+1}],
A(x,b)>=A(x_i,b) and A(1-x,b)>=A(1-x_{i+1},b).
This includes both endpoints and x=1/2; it does not assume a grid-point
minimum. Replacing K0 by min(K0,10) preserves validity.

For Sicheng's production table, S=10^9, step=10^5,
j=3000,...,4999 and z=j*step/S. The last cell ends exactly at 1/2;
every evaluation point is at least z and strictly below 1. Thus (P)
and the paired-cell theorem apply to ALL its endpoint prices, not
merely the subset sampled in high_audit.py. If y is the first integer
price and k is the integer table entry, max(0,k-y) is no larger than
the second price: k<=y+y' and y'>=0. This proves the residual-charge
test used by check_pairs.cpp whenever the table minimum is computed
as written. No division by K or positivity of K is required.

## Graph interface and limitations

Sicheng's graph inequality L*K<=mu-z+p*r+lambda*(V+(2h-c)^2)
is an upstream premise here. If r belongs to [z,z+Delta], p>=0
requires the UPPER endpoint p*(z+Delta) on the right. A positive-price
rejection excludes only that interval. A zero-price rejection applies
to every larger r with the same valid common lower bound z. This
explains why exchanging those endpoints or skipping the other positive-
price intervals is not justified. No such exchange occurs in the
inspected source.

The analytical theorem removes endpoint sampling as a limitation of
the price FORMULA and continuum cell coverage. It does not assert that
the published 120,060,000-interval executable ran here, certify machine
overflow bounds, or reproduce the density/time rejection computation.
The reported uniform loss 1649793714680991/10^18 remains an upstream
numerical dependency. The general residual sigma>5*s^2/44 is OPEN.

Junqi interface: the existing N=44/5 annular implication is unchanged;
no new curvature or rank premise is supplied. Sicheng interface: use
the two scalar proofs to audit all endpoint table cells; independently
replay the production uniform integral before treating its numeric loss
as independently verified. Youyang interface: this supplies only a
designated-lifetime certificate component, not a free-graph/Betti
transfer theorem. Retain the full-free-graph hypothesis.

## Verification

Run from the repository root:

    python -BS workstreams/junrui/v2/f3259de3fbd3ba5fd009/price_rounding.py

The checker exhausts several smaller integer parameter domains and
minimizes each cleared quadratic exactly on the whole real degree
interval using Fraction. It also constructs full paired tables at
three smaller scales and checks their residual charges. These are
regression tests of the proof, not a finite substitute for its universal
quantifiers or a replay of the production loss. Actual stdout is in
price_rounding.log. No Lean formalization or conjecture counterexample.
