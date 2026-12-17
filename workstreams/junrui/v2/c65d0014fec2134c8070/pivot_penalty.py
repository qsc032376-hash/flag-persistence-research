"""Independent exact checks of the retained pivot-penalty interface."""
from fractions import Fraction as F
from itertools import combinations
import json

assert __debug__, 'assertions required'
C = F(833, 200)
lam = (2*C+1)/(4*C)
A = F(1, 2)+2*C*lam**2
k = 2*C-1
counts = dict(graphs=0, identities=0, rational_bounds=0, cell_bounds=0,
              operator_checks=0, zero_variance=0)

def check(p, adj, count=True):
    n = len(p)
    mean = lambda x: sum((p[a]*x[a] for a in range(n)), F(0))
    K = lambda x: [sum((p[b]*adj[a][b]*x[b] for b in range(n)), F(0)) for a in range(n)]
    f = K([F(1)]*n)
    h = mean(f)/2
    Kf = K(f)
    i = [h-x for x in Kf]
    D = [f[a]*(1-f[a])-Kf[a] for a in range(n)]
    sig = mean(i)
    assert mean(D) == 2*sig
    assert all(0 <= i[a] <= h and 0 <= D[a] <= f[a] for a in range(n))
    X = [x-sig for x in i]
    Y = [x-2*sig for x in D]
    Z = [(x-F(1,2))**2 for x in f]
    z = [x-mean(Z) for x in Z]
    assert z == [X[a]-Y[a] for a in range(n)]
    W = sig*(h-sig)
    T, U = mean([x*x for x in X]), mean([x*x for x in z])
    V = mean([(x-2*h)**2 for x in f])
    R1 = mean([x*(h-x) for x in i])
    Rlam = mean([(Y[a]-lam*X[a])**2 for a in range(n)])
    P = A*R1+2*C*Rlam
    assert R1 == W-T and 0 <= T <= W and 0 <= U <= V
    assert P == A*W-F(3,2)*T+2*C*U-k*mean([X[a]*z[a] for a in range(n)])
    Ki = K(i)
    iD = mean([i[a]*D[a] for a in range(n)])
    assert mean([f[a]*Ki[a] for a in range(n)]) == R1
    assert iD*iD <= mean(Ki)**2 <= mean([x*x for x in Ki]) <= h*R1
    eps = F(1,10000)
    for b in (F(1,10), F(1), k*k/(8*C), F(10)):
        coeff = min(F(0), 2*C-k*k/(4*b))
        bound = A*W-(F(3,2)+b)*W+coeff*V
        assert P >= bound
        # Outward cell containing this exact parameter tuple.
        cell = A*max(0,W-eps)-(F(3,2)+b)*(W+eps)+coeff*(V+eps)
        assert P >= cell
        if count:
            counts['rational_bounds'] += 1
            counts['cell_bounds'] += 1
    assert P >= A*(W-T)
    if h:
        for r in (F(1,10), F(1,2), F(1), F(3)):
            den = (h+lam*lam*W+lam*(r*h+W/r))/A+W/(2*C)
            bound = (lam*W+2*sig*sig)**2/den
            assert P >= bound
            whi, wlo, hhi, slo = W+eps, max(0,W-eps), h+eps, max(0,sig-eps)
            dhi = (hhi+lam*lam*whi+lam*(r*hhi+whi/r))/A+whi/(2*C)
            assert P >= (lam*wlo+2*slo*slo)**2/dhi
            if count:
                counts['rational_bounds'] += 1
                counts['cell_bounds'] += 1
    if count:
        counts['graphs'] += 1
        counts['identities'] += 1
        counts['operator_checks'] += 1
        counts['zero_variance'] += (V == 0)
    return P

for n in range(2,6):
    edges = list(combinations(range(n),2))
    for mask in range(1 << len(edges)):
        adj = [[0]*n for _ in range(n)]
        for j,(a,b) in enumerate(edges):
            if mask >> j & 1:
                adj[a][b] = adj[b][a] = 1
        if any(adj[a][b]*adj[a][c]*adj[b][c] for a,b,c in combinations(range(n),3)):
            continue
        check([F(1,n)]*n, adj)

# Exact weighted blow-up parameters, not a floating graph sample.
example = check([F(12,25),F(1,2),F(1,50)], [[0,1,0],[1,0,0],[0,0,0]], False)
assert example == F(2254719,664062500)
balanced = check([F(1,2)]*2, [[0,1],[1,0]], False)
assert balanced == 0
print(json.dumps(counts, sort_keys=True))
print('isolate_example_penalty', example)
print('PASS finite identities, neighborhood operator chain, rational penalties and outward cells')
print('Full chronological comparison is upstream; residual annular separation remains OPEN')
