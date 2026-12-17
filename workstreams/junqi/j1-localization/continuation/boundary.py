"""L11-12 isolate and pentagon checks."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('enable assertions')
for x,y in [(F('.5'),F('.5')),(F(0),F('.8')),(F(0),F(0))]:
    h=x*y
    e=1-x-y
    contact=e*h*(1+y)/2
    assert contact==0
    print('x y e h contact',x,y,e,h,contact)
f=F(2,5)
h=f/2
Q=f**2
sig=h-Q
V=Q-4*h*h
print('C5 h Q sigma V',h,Q,sig,V)
assert h>F('.1997') and V==0 and sig>F('.03875')
