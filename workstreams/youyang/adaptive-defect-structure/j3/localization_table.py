"""J3 Corollary J3.4: for a near-extremal Betti sequence (P/n^4 >= B* - eps), every free-graph limit
satisfies D_* <= 3 sigma + g(min(T, 1/2)),  T^2 = (eps + C(h) sigma - 245 sigma^2/4)/k,
from LXXVI-J1 (1) (PR #18) transported through the fixed-limit Betti transfer (3) of PR #9.
Upper endpoints are rounded upward with exact rationals except the final square root (float, table only)."""
from fractions import Fraction as Fr
import math
k = Fr(529, 2500)
def C(h): return Fr(161, 6) - 553*h/12
def g(z): return z*(1-z)
H_LO = Fr(1945, 10000)       # benchmark-reaching laws have h > .1945 (Junqi, E6 cut-free band)
rows = []
for eps in (Fr(0), Fr(1, 10**6)):
    for sig in (Fr(1, 10**8), Fr(1, 10**6), Fr(1, 10**4), Fr(1, 1000), Fr(1, 100)):
        T2 = (eps + C(H_LO)*sig - Fr(245, 4)*sig*sig)/k
        T = min(math.sqrt(float(T2)), 0.5)
        D = float(3*sig) + T*(1-T)
        u2 = float(eps + C(H_LO)*sig)
        rows.append((float(eps), float(sig), D, math.sqrt(u2)))
print(f"{'eps':>8} {'sigma':>8} {'D* bound':>10} {'u bound':>9}")
for r in rows: print(f"{r[0]:8.0e} {r[1]:8.0e} {r[2]:10.5f} {r[3]:9.5f}")
d = Fr(1, 10**12)   # illustration; the certified radius is 10^-1000000
print("entry rows (PR #18 table): eps < d^2/10 and sigma <= d^2/250 (h>=0), d^2/170 (h>=.1945), d^2/150 (h>=.24)")
