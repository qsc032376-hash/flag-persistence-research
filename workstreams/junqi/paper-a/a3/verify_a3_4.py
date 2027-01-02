"""Exact checks of signed scale algebra and reference-priority strip."""
from fractions import Fraction as Q
from itertools import product
from random import Random

rng=Random(34026)
# Generate exact rational descending-priority solutions by fixing a,b,y,t
# and matching the old/new priorities algebraically via the displaced path.
# Instead of rounding radicals, use formal w: g=(b^2-w^2)/4;
# new boundary equation gives (w+2delta+t)^2=(b+t)^2-4g.
# Solve t from any rational delta in the admissible positive branch.
checks=0
for a,w,delta in product([Q(432,1000),Q(433,1000)],[Q(3,10),Q(7,20),Q(2,5),Q(1,2)],[Q(1,10000),Q(1,1000),Q(1,500)]):
    b=1-a
    y=(b+w)/2
    v=b-y
    if not 0<delta<v: continue
    g=y*(b-y)
    t=delta*(w+delta)/(v-delta)
    assert (y+delta+t)*(b-y-delta)==g
    # derivative at 0 and exact signed correction.
    assert 0<delta/t<v/w
    assert t*v-w*delta==delta*(delta+t)
    # Exact strip cost and exact contact gain by polynomial antiderivative.
    I=w*delta**2/2+delta**3/3
    J=v*delta-delta**2/2
    def G(s): return (g*s-b*s*s/2+s**3/3)
    assert I==G(y+delta)-G(y)
    assert J==b*delta-((y+delta)**2-y*y)/2
    # Optimize actual row using completed-square leading coefficient.
    assert -I+t*J <= t*t*v*v/(2*w)
    checks+=1
print("PASS",checks,"exact reference strip / perturbation controls")
# actual four-label polynomial: core+exception probability mass.
for t in [Q(),Q(1,1000),Q(1,17),Q(1,2),Q(1)]:
    q=sum(Q(1,4)*t**sum(bits) for bits in product((0,1),repeat=4))
    assert q==(1+t)**4/4
    remainder=sum(Q(1,4)*t**sum(bits) for bits in product((0,1),repeat=4) if sum(bits)>=3)
    assert remainder<=Q(5,4)*t**3
print("PASS exact four-label mass polynomial and uniform remainder")
for _ in range(4000):
    D,t,m,a=Q(rng.randrange(100),1000),Q(rng.randrange(100),1000),Q(rng.randrange(432),1000),Q(433,1000)
    T=D+t
    if not T: continue
    g=Q(rng.randrange(400),10000)
    X=Q(rng.randrange(100),1000) # sqrt(I+)
    Iplus=X*X
    If=2*g*g
    R=Iplus+Q(rng.randrange(100),1000)
    assert -R+2*t*g*X<=t*t*If/2
    assert -Iplus+2*t*g*X==t*t*If/2-(X-t*g)**2
    assert -D*D/2-t*m*D-t*t*m*m/2==-(D+t*m)**2/2
    assert 0<=t*D/T**2<=Q(1,4)
    assert T*t<=T*T and D+t*m<=T
print("PASS 4000 exact common-budget and mixed-term checks")
# All positive-scale boundaries, including zero D and zero t independently.
for k in range(2,100):
    e=Q(1,2**k)
    for D,t in [(e*e,e),(e,e),(e,e*e),(0,e),(e,0)]:
        T=D+t
        assert (D+Q(1,3)*t)**2<=T*T
        if D==e and t==e*e:
            assert t*t/T**2<=e*e and t*D/T**2<=e
        if D==e*e and t==e: assert t*D/T**2<=e
print("PASS 490 exact scale tests: zero, comparable and both separated ratios")
