"""Exact dual certificates retaining R1+T=W; no residual-cover claim."""
from fractions import Fraction as F
from itertools import product
import json

assert __debug__, 'assertions required'
C = F(833, 200)
lam = (2*C+1)/(4*C)
A = F(1, 2)+2*C*lam**2

def dual(h, w, sig, u, v):
    assert h >= 0 and w >= 0 and sig >= 0 and u > 0 and v > 0
    alpha = lam+u-1/(4*v)
    scale = max(alpha/A, v/(2*C))
    return max(F(0), (lam*w+2*sig**2-h/(4*u)-w/(4*v))/scale)

def cell(hhi, wlo, whi, slo, u, v):
    alpha = lam+u-1/(4*v)
    scale = max(alpha/A, v/(2*C))
    coeff = lam-1/(4*v)
    return max(F(0), (coeff*(wlo if coeff >= 0 else whi)
                      +2*slo*slo-hhi/(4*u))/scale)

parameters = [(F(u), F(v)) for u, v in product((1, 10, 178, 1000), (F(1,10), 1, 50, 500))]
counts = dict(templates=0, dual_checks=0, cell_checks=0, zero_penalty=0)

def check(weights, edges):
    n = len(weights)
    assert sum(weights) == 1 and min(weights) >= 0
    adj = [[int((min(a,b),max(a,b)) in edges) for b in range(n)] for a in range(n)]
    assert all(not(adj[a][b] and adj[b][c] and adj[c][a])
               for a,b,c in product(range(n), repeat=3))
    mean = lambda xs: sum((w*x for w,x in zip(weights,xs)), F(0))
    K = lambda xs: [sum((weights[b]*adj[a][b]*xs[b] for b in range(n)), F(0)) for a in range(n)]
    f = K([F(1)]*n)
    h = mean(f)/2
    kf = K(f)
    i = [h-x for x in kf]
    D = [f[a]*(1-f[a])-kf[a] for a in range(n)]
    sig = mean(i)
    W = sig*(h-sig)
    R = mean([x*(h-x) for x in i])
    T = mean([(x-sig)**2 for x in i])
    L = mean([(D[a]-2*sig-lam*(i[a]-sig))**2 for a in range(n)])
    P = A*R+2*C*L
    assert R+T == W and min(R,T,L) >= 0
    idmean = mean([i[a]*D[a] for a in range(n)])
    assert idmean**2 <= h*R
    assert (idmean-2*sig**2-lam*T)**2 <= T*L
    for u,v in parameters:
        # Direct Young envelope of the coupled operator constraint.
        assert lam*W+2*sig**2 <= (lam+u-1/(4*v))*R+v*L+h/(4*u)+W/(4*v)
        assert P >= dual(h,W,sig,u,v)
        eps = F(1,100000)
        assert P >= cell(h+eps,max(F(0),W-eps),W+eps,max(F(0),sig-eps),u,v)
        counts['dual_checks'] += 1
        counts['cell_checks'] += 1
    counts['templates'] += 1
    counts['zero_penalty'] += P == 0

# Rational weighted families, including zero weights and equality faces.
for a in range(21):
    for b in range(21-a):
        check([F(a,20),F(b,20),F(20-a-b,20)], {(0,1)})
cycle = {(0,1),(1,2),(2,3),(3,4),(0,4)}
for a,b in product(range(6), repeat=2):
    check([F(a,20),F(b,20),F(1,5),F(1,5),F(12-a-b,20)],cycle)

# Strict improvement over the exact upstream (11), not just a coarse enclosure.
h, sig = F(6,25), F(3,625)
W = sig*(h-sig)
new = dual(h,W,sig,F(178),F(50))
lo, hi = F(0), F(1)
for _ in range(80):
    mid = (lo+hi)/2
    if mid*mid <= h*W:
        lo = mid
    else:
        hi = mid
assert lo*lo <= h*W <= hi*hi
old_upper = (lam*W+2*sig**2)**2/((h+lam*lam*W+2*lam*lo)/A+W/(2*C))
assert new == F(41140404880413,7032439839218750000)
assert new-old_upper > F(325,10**9)
assert cell(h,W,W,sig,F(178),F(50)) == new
print(json.dumps(counts, sort_keys=True))
print('example_new_lower',new)
print('old_exact_bound_upper',old_upper)
print('strict_improvement_above', F(325,10**9))
print('PASS coupled operator dual, signed outward cells, weighted families and equality faces')
print('No new annular cutoff; score use requires comparison (9)')
