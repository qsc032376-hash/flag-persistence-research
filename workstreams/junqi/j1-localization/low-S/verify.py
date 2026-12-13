"""Exact scalar checks for the balanced diluted extremizer."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("allow assertions")

a = F(".43259")
b = 1-a
h = F(".24")
I = F(1, 4)-h
M = 2*I
H = h-I
T = F(".49")
R = F(".531")
d = F(".14")
assert F(".4")*F(".6") == h and b*H/F(".6") > a/2
assert T*T > h and R > 1-H/T and H > a*R
assert F(".2")**2 == 2*M and d < R/2
costs = (R+M/d+2*a/H*R*R/4, R+F(".2")+2*a/H*d*(R-d))
assert max(costs) < 4*h
print("Selector feasibility and both endpoint bounds passed.")
print("Minimum endpoint slack against 4h:", 4*h-max(costs))

# The two-moment theorem with sigma <= .00215 never uses S <= 2 sqrt h.
s = F(".00215")
ab = a*b
assert 1-4*F(".245")-2*s/h > 0
assert 2/F(".245") > 4 and 1-4*ab-2*s/F(".245") > 0
print("Small-defect theorem overlap check passed.")
