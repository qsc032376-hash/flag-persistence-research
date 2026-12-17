"""Exact regression for the edge imbalance decomposition and cell dual."""
from fractions import Fraction as F
from itertools import combinations
import json

assert __debug__
counts = dict(graphs=0, cells=0, strict=0, zero_mass_bins=0)

def check(p, adj, counted=True):
    n = len(p)
    f = [sum((p[j]*adj[i][j] for j in range(n)), F(0)) for i in range(n)]
    edges = [(i,j,p[i]*p[j]) for i,j in combinations(range(n),2) if adj[i][j]]
    h = sum((w for i,j,w in edges), F(0))
    sigma = sum((w*(1-f[i]-f[j]) for i,j,w in edges), F(0))
    D = [sum((p[j]*adj[i][j]*(1-f[i]-f[j]) for j in range(n)), F(0)) for i in range(n)]
    I = sum((p[i]*D[i]*abs(1-2*f[i]) for i in range(n)), F(0))
    quadratic = sum((w*(1-f[i]-f[j])**2 for i,j,w in edges), F(0))
    excess = sum((w*(1-f[i]-f[j])*max(0,max(f[i],f[j])-F(1,2)) for i,j,w in edges), F(0))
    assert I == 2*quadratic+4*excess
    base = 2*sigma*sigma/h if h else F(0)
    assert I >= base
    if counted:
        counts['graphs'] += 1
        counts['strict'] += I > base
    # Bins for the larger endpoint degree: [0,1/2), [1/2,3/4), [3/4,1].
    cut = [F(0),F(1,2),F(3,4),F(1)]
    bound = F(0)
    cell = F(0)
    for k in range(3):
        chosen = [(i,j,w) for i,j,w in edges if cut[k] <= max(f[i],f[j]) and (max(f[i],f[j]) < cut[k+1] or k == 2)]
        H = sum((w for i,j,w in chosen), F(0))
        S = sum((w*(1-f[i]-f[j]) for i,j,w in chosen), F(0))
        a = max(0,cut[k]-F(1,2))
        if H:
            t = S/H
            bound += 2*S*S/H+4*a*S
        else:
            t = F(0)
            assert S == 0
            if counted: counts['zero_mass_bins'] += 1
        eps = F(1,10000)
        cell += 4*(t+a)*max(0,S-eps)-2*t*t*(H+eps)
    assert I >= bound >= base
    assert I >= max(0,cell)
    if counted: counts['cells'] += 1
    return I,base,excess

for n in range(2,6):
    pairs = list(combinations(range(n),2))
    for mask in range(1 << len(pairs)):
        adj = [[0]*n for _ in range(n)]
        for k,(i,j) in enumerate(pairs):
            if mask >> k & 1: adj[i][j] = adj[j][i] = 1
        if any(adj[i][j]*adj[i][k]*adj[j][k] for i,j,k in combinations(range(n),3)):
            continue
        check([F(1,n)]*n,adj)
example = check([F(27,100),F(72,100),F(1,100)], [[0,1,0],[1,0,0],[0,0,0]],False)
assert example[0] > example[1] > 0
print(json.dumps(counts,sort_keys=True))
print('biclique_27_72_1 I, coarse, high_degree_excess:', *(str(x) for x in example))
print('additional_score_credit:', F(127,100)*(example[0]-example[1]))
print('PASS exact identities, rational bins, outward cells, empty bins and equality boundaries')
print('Score implication conditional on comparison (9); full annular separation OPEN')
