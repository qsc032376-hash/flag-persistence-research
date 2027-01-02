"""Exact H77 interval and logical-scope controls."""
from fractions import Fraction as Q
from itertools import product
N=0; strict=0
for H,qB1,sE,e,dc in product(
    [Q(i,8) for i in range(-2,5)],
    [Q(i,8) for i in range(3)],
    [Q(i,8) for i in range(3)],
    [Q(i,8) for i in range(5)],
    [Q(i,8) for i in range(1,4)]):
    a=H-2*e-sE; b=H+qB1-e; c=H+qB1-2*e
    assert b-a==qB1+e+sE>=0 and b-c==e>=0
    target=(H-2*dc-sE)/2
    phi=2*dc-H+2*e+sE
    assert (phi<=0)==(e<=target)
    if e<=target:
        assert b>=H/2+dc+qB1+sE/2>=2*dc
        strict+=1
    N+=1
print("signed/directional exact arithmetic",N,"threshold-compatible",strict)
# Rational interval classification relative to actual gap, threshold, and price cap.
N=0; empty=0; contradiction=0
for H,q,s,dc,lo,hi,L in product(
    [Q(-1,8),Q(1,8),Q(3,8)],
    [Q(0),Q(1,8)],
    [Q(0),Q(1,8)],
    [Q(1,16),Q(1,8)],
    [Q(0),Q(1,8),Q(1,4)],
    [Q(0),Q(1,8),Q(1,4)],
    [Q(0),Q(1,8),Q(1,4)]):
    if lo>hi: continue
    a=max(Q(0),lo,H+q-L); t=(H-2*dc-s)/2
    p=min(hi,t)
    assert (a<=p)==(a<=hi and a<=t)
    if a>hi: contradiction+=1
    elif a>p: empty+=1
    N+=1
print("interval cases",N,"price-inconsistent",contradiction,"benchmark-only-empty",empty)
# Root test on a strict protected sublaw vs actual sorted law:
# Extra ties may cancel color, and full recovery may reach L even if strict G0<L.
L=Q(1,40); U=Q(1,50); s=Q(1,100); G=L; chi=Q(0); k=Q(1)
assert L>=U+k*s*s
assert L-G==0 and s!=chi
assert L-G < k*s*s  # strict sublaw pressure cannot be charged to full sorted law
print("strict-vs-full control",L,U,s,G,chi)
# Actual price upper below protected root-threshold defeats global stationarity.
U=Q(1,100); s=Q(1,20); Lcap=Q(11,1000); k=Q(1)
assert U<Lcap<U+k*s*s
print("synthetic global upper violation",U+k*s*s-Lcap)
