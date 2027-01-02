"""Exact local coefficient, scale, denominator and diagonal controls."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
from random import Random
import re

HERE=Path(__file__).resolve().parent
# supplement/a3/paper-a/junqi
CURV=HERE.parents[2]/"exceptional-vertex-rigidity"/"verify_constants.log"
line=next(s for s in CURV.read_text().splitlines()
          if s.startswith("F'' on [0.4325840424700965"))
p=re.search(r"\[(-[0-9.]+), (-[0-9.]+)\]$",line)
assert p
lo,hi=-Q(p[2]),-Q(p[1])
assert (lo,hi)==(Q(469796085886,10**12),Q(469796085887,10**12))
c=lambda K:K/(2*(1+K))
left,right=c(lo),c(hi)
assert left==Q(234898042943,1469796085886)
assert right==Q(469796085887,2939592171774)
assert Q(".1598167563505")<left<right<Q(".1598167563508")
print("PASS exact curvature enclosure",left,right)
N=0
for K,h,y in product([lo,(lo+hi)/2,hi,Q(1,17),Q(3,2),Q(7)],
                      [Q(i,9) for i in range(10)],[Q(i,11) for i in range(12)]):
    lhs=K*h*h+y*y-2*c(K)*(h+y)**2
    assert lhs==(K*h-y)**2/(1+K)>=0
    assert (lhs==0)==(K*h==y)
    if h+y:
        assert (K*h*h+y*y)/(2*(h+y)**2)>=c(K)
    assert c(K)<min(K/2,Q(1,2))
    N+=1
print("PASS",N,"exact squares including both axes and equality")
rng=Random(36026)
N=0
for i in range(1,101):
    z=Q(1,2**(i+5))
    for D,t,h in [(z*z,z,z),(z,z,z),(z,z*z,z),(0,z,0),(z,0,z),
                  (0,0,z),(z*z,z*z,z),(z,0,0),(0,z,z*z)]:
        T=D+t
        m=Q(1,5)
        y=(D+t*m)/(1+t)**2
        assert Q(1,20)*T<=y<=T
        assert h+y>0
        # actual minimum edit may be strictly smaller than candidate.
        e=(h+y)*Q(rng.randrange(2,10),10)
        qbound=(lo*h*h+y*y)/2
        assert qbound/e**2>=qbound/(h+y)**2>=c(lo)
        N+=1
print("PASS",N,"exact scale and actual/candidate denominator controls")
# Independent diagonal error bound when score error<=d^3 and |D-d|<=d^3.
# On constructed sharp sequence, score gap/d^2 lies in [0,1].
N=0
for j in range(4,90):
    d=Q(1,2**j)
    for ratio,de,se in product([left,Q(1,2),Q(1)],[-1,0,1],[-1,0,1]):
        D=d+de*d**3
        gap=ratio*d*d+se*d**3
        assert D>0
        actual=gap/D**2
        assert abs(actual-ratio)<=4*d
        N+=1
print("PASS",N,"exact diagonal controls with positive denominators")
# Directly test sharp-family leading coefficients for rational k,K near pins.
for k,K in product([Q("0.4325840424700965"),Q("0.4325840424700966")],[lo,hi]):
    for j in range(5,75):
        h=Q(1,2**j); r=K*h/k
        if 2*h+r>=1-2*k: continue
        a=k+h; b=1-a-r
        e=a*b+k*(1-k)-2*k*b
        assert e==(1+K)*h-(1+K/k)*h*h>0
        quadratic=(K*h*h+(k*r)**2)/2
        assert quadratic==c(K)*((1+K)*h)**2
print("PASS rational sharp-family denominator and exact leading equality")
