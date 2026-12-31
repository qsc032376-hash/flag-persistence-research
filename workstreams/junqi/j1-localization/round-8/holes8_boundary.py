"""Rational checks for HOLES8_BOUNDARY.md."""
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("run with assertions enabled")
a0,a1 = Q('.432'), Q('.433')
b0,b1 = 1-a1, 1-a0
h0,h1 = Q('.24'),Q('.25')
e = Q('1e-32')
tau = Q('1e-16')
zeta = 2*tau + 2*e/tau
g0 = 3*(b0*b0-a1*a1)/16
y = Q('.74')
x = Q('.0001')
assert a0*b0 > h0 and g0>Q('.025')
assert g0*x*(Q('.75')-y)>2*e
gain = h0*(a0*y*(1-x)-b1*(y*y/2+y*x+1-y)-zeta)
assert gain > Q('.003')
step = Q('1e-4')
points = 2501
assert points > h1/step
assert points*zeta*h1/step < (Q('.0001')/h1)**2
cost = step+Q('.0001')

d = Q('.11')
Kupper=b1*(y*y/2+y*x+1-y)+zeta
def lower(s):
    return a0*(1-x)*s+b0*((y*y-s*s)/2+(1-y)*y)
expensive=min(lower(d),lower(y),a0*(1-x)*y)
spoke_gap = h0*(expensive-Kupper)-cost
assert spoke_gap > Q('.0005')
n_bad=1000
assert a1*e**2+e**3 < e**2
# L, H and D^2/2 all divided by e. Core labels with a new attachment
# contribute at most h1*w. Core comparisons shift by at most w.
L = cost+e/2+2*e+h1*zeta+e**2+h1*(x+n_bad*e+e/2)
H = b1*((d*b1+e**2)**2+(e+x)**2)/2 + b1*n_bad*e/2
loss = L+H+e*b1**2/2
assert L < Q('.0003') and H < Q('.0012')
assert gain-e/2-loss>Q('.002')
print("Priority gap lower", g0)
print("Deficiency/e greater than .0039", gain-e/2>Q('.0039'))
assert gain-e/2>Q('.0039')
print("Price repair upper", cost)
print("Expensive contact gap lower",spoke_gap)
print("L/e < .0003, H/e < .0012")
print("PASS strict violation > .002 e at every minimizing rank, connected examples")
