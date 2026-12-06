"""Exact rational interval certificate for XXVI. Python 3, stdlib only."""
from fractions import Fraction

R = 10000
dx = 5
dd = 2
worst = (Fraction(-1), None)
for dlo in range(3900, 4000, dd):
    dhi = dlo + dd
    total = 0
    for x in range(0, R, dx):
        lo, hi = 0, R + 1
        while hi - lo > 1:
            a = (hi + lo) // 2
            if R * (dlo*a*a + 1250*a*(R-a)) <= dlo*x*R*R:
                lo = a
            else:
                hi = a
        coeff = 2*dlo - x - dx
        s = lo if coeff >= 0 else R
        total += 2*(R-dhi)*x + max(x-8000, 0)*R + coeff*s
    u = (Fraction(dhi, 4*R) - Fraction(dhi*dhi, 8*R*R)
         - Fraction(dlo*total*dx, 8*R**4))
    assert u < Fraction(437272, 10000000), (dlo, float(u))
    if u > worst[0]:
        worst = (u, (dlo, dhi))
assert worst == (Fraction(349258267981803, 8000000000000000), (3998, 4000))
print(worst, float(worst[0]))
# Actual output:
# (Fraction(349258267981803, 8000000000000000), (3998, 4000)) 0.04365728349772537
