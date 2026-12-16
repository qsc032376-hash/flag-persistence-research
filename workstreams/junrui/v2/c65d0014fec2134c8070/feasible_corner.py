"""Rational certificates for variance-constrained moment cells; no graph cover."""
from fractions import Fraction as F
import json

if not __debug__:
    raise RuntimeError('assertions required')
C = F(833, 200)
lam = (2*C+1)/(4*C)
b = 4*C+F(5, 2)-2*C*lam**2
c = 2*C*(2-lam)**2
zeta = F(127, 100)
H0, H1, S = F(389, 2000), F(1, 4), F(409, 10000)
assert b-2*zeta*S/H0**2 > 0
assert 2*C+F(1,2)-b*H1-2*(c+2*zeta/H0)*S > 0

def g(h):
    return h-4*h*h

def phi(h, sigma):
    return -(2*C+F(1,2)-b*h)*sigma+(c+2*zeta/h)*sigma*sigma

def certificate(hl, hu, sl, su, vl, vu, steps=64):
    assert H0 <= hl <= hu <= H1 and 0 <= sl <= su <= S
    assert 0 <= vl <= vu
    if g(hu) > su+vu or g(hl) < sl+vl:
        return None
    lo, hi = hl, hl
    if g(hl) > su+vu:
        hi = hu
        for _ in range(steps):
            mid = (lo+hi)/2
            if g(mid) > su+vu:
                lo = mid
            else:
                hi = mid
        assert g(lo) >= su+vu >= g(hi)
    cap = min(su, g(lo)-vl)
    assert cap >= sl
    lower = phi(lo, cap)
    # Opposite monotone corner bounds the optimum above; need not be feasible.
    upper_sigma = max(F(0), min(su, g(hi)-vl))
    upper = phi(hi, upper_sigma)
    assert lower <= upper and lower >= phi(hl, su)
    return lower, upper, lo, hi, cap

cells = empty = points = strict = roots = 0
for j in range(10):
    hl = H0+(H1-H0)*F(j,10)
    hu = H0+(H1-H0)*F(j+1,10)
    for k in range(10):
        sl, su = S*F(k,10), S*F(k+1,10)
        for l in range(10):
            vl, vu = F(l,250), F(l+1,250)
            result = certificate(hl,hu,sl,su,vl,vu)
            cells += 1
            empty += result is None
            if result:
                low, high, lo, hi, cap = result
                strict += low > phi(hl,su)
                roots += lo != hi
                assert high-low < F(1,10**16)
            for u in (F(0),F(1,2),F(1)):
                for v in (F(0),F(1,2),F(1)):
                    h = hl+u*(hu-hl)
                    sigma = sl+v*(su-sl)
                    if vl <= g(h)-sigma <= vu:
                        assert result is not None and phi(h,sigma) >= result[0]
                        points += 1

# All equality faces: zero sigma, zero variance, and a forced rational root.
for h in (H0,F(1,5),F(6,25),H1):
    sigma = min(S,g(h))
    v = g(h)-sigma
    r = certificate(h,h,sigma,sigma,v,v)
    assert r[0] == r[1] == phi(h,sigma)
r = certificate(F(1,5),F(6,25),F(1,100),F(1,50),F(0),F(4,625))
assert r[2] <= F(11,50) <= r[3]
assert r[0] <= phi(F(11,50),F(1,50)) <= r[1]
assert r[0] > phi(F(1,5),F(1,50))
# An irrational singleton in h is retained rather than discarded by rounding.
r = certificate(H0,H1,F(1,100),F(1,100),F(1,100),F(1,100))
assert r is not None and r[1]-r[0] < F(1,10**16)
print(json.dumps(dict(cells=cells,empty=empty,feasible_point_checks=points,
                      strict_improvements=strict,root_cells=roots),sort_keys=True))
print('forced_root_exact_improvement',phi(F(11,50),F(1,50))-phi(F(1,5),F(1,50)))
r = certificate(F(6,25),H1,F(0),F(1,50),F(1,1000),F(1,100))
print('variance_floor_exact_improvement',r[0]-phi(F(6,25),F(1,50)))
print('PASS variance-constrained corner certificates, equality faces and irrational singleton')
print('No feasible graph cover or new annular cutoff claimed')
