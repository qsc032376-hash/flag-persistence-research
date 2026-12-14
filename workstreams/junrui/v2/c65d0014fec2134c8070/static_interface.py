"""Exact polynomial identities for STATIC_INTERFACE.md; standard library only."""
from fractions import Fraction as F

def trim(a):
    a = list(map(F, a))
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a
def add(a,b):
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
                 for i in range(max(len(a),len(b)))])
def scale(a,c):
    return trim([c*x for x in a])
def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return trim(out)
def power(a,k):
    out=[F(1)]
    for _ in range(k):
        out=mul(out,a)
    return out
def diff(a):
    return trim([i*a[i] for i in range(1,len(a))] or [0])
def at(a,x):
    return sum(c*x**i for i,c in enumerate(a))

if not __debug__:
    raise RuntimeError('assertions required')
Q=[1,0,1]
N=[0,2,-1,0,1]  # T=N/(2 Q^2)
D=mul([-1,1],[-1,0,3])
assert add(mul(diff(N),Q),scale(mul(N,diff(Q)),-2))==scale(D,2)
# E=u/Q^2 has derivative (1-3u^2)/Q^3.
assert add(Q,scale(mul([0,1],diff(Q)),-2))==[F(1),F(0),F(-3)]
# Rational part R=P/(96 Q^4); R'+1/(32Q)=E*T'.
P=[0,-3,48,-43,0,11,0,3]
lhs=add(add(mul(diff(P),Q),scale(mul(P,diff(Q)),-4)),scale(power(Q,4),3))
assert lhs==scale(mul([0,1],D),96)
assert F(at(N,1),2*at(Q,1)**2)==F(1,4)
assert F(at(P,1),96*at(Q,1)**4)==F(1,96)
assert F(1,32)-F(1,96)==F(1,48)
# Stationary family a=u(u-1)/Q, b=u/Q, c=1/Q.
A=[0,-1,1]; B=[0,1]; C=[1]
assert add(add(A,B),C)==list(map(F,Q))
assert add(power(A,2),scale(mul(B,add(A,C)),2))==list(map(F,N))
assert mul(B,C)==list(map(F,B))
print('PASS exact polynomial identities: T derivative, E derivative, antiderivative, stationary masses')
print('T(1)=1/4; R(1)=1/96; total static integral=1/48+pi/128')
print('Signs: T prime >0 and E prime <0 for u>1; algebraic proof in STATIC_INTERFACE.md')
print('No graph enumeration, production rerun, or proof-assistant certification performed')
