"""Exact regressions for Theorem K; offline, no file writes."""
from fractions import Fraction as F
from itertools import combinations
import json

if not __debug__:
    raise RuntimeError('assertions required')

def pos(x):
    return max(F(0), x)

counts = dict(graphs=0, thresholds=0, histogram_checks=0, equality_checks=0)
for n in range(2, 6):
    pairs = list(combinations(range(n), 2))
    for mask in range(1, 1 << len(pairs)):
        edges = [e for j, e in enumerate(pairs) if mask >> j & 1]
        nonedges = [e for j, e in enumerate(pairs) if not (mask >> j & 1)]
        deg = [sum(v in e for e in edges) for v in range(n)]
        h = F(len(edges), n*n)
        f = [F(d, n) for d in deg]
        X = [d-2*h for d in f]
        V = sum(x*x for x in X)/n
        atoms = sorted(set((x+y)/2 for x in X for y in X))
        thresholds = sorted(set(atoms + [(a+b)/2 for a,b in zip(atoms,atoms[1:])]
                                + [atoms[0]-1, atoms[-1]+1, F(0)]))
        # A disjoint bin assignment with exact vertex masses, width 1/7.
        low = [F((7*x).__floor__(), 7) for x in X]
        up = [l+F(1,7) for l in low]
        constant_edges = len(set(X[u]+X[v] for u,v in edges)) == 1
        for r in thresholds:
            P = F(2,n*n)*sum(pos(r-(X[u]+X[v])/2) for u,v in nonedges)
            Q = sum(pos(r-(x+y)/2) for x in X for y in X)/n**2
            diagonal = sum(pos(r-x) for x in X)/n
            edge_hinge = F(2,n*n)*sum(pos(r-(X[u]+X[v])/2) for u,v in edges)
            U = Q-diagonal/n-pos(2*h*r-V)
            I = sum((1-F(1,n)-f[v])*pos(r-X[v]) for v in range(n))/n
            assert P == Q-diagonal/n-edge_hinge
            assert 0 <= P <= min(U,I)
            upper = sum(pos(r-(x+y)/2) for x in low for y in low)/n**2
            upper -= sum(pos(r-x) for x in up)/n**2
            upper -= pos(2*h*r-V)
            assert upper >= U >= P
            # Uncertain h,V subtraction, both signs of r.
            hlo,hhi,Vhi = h-F(1,100), h+F(1,100), V+F(1,100)
            conservative = 2*r*(hlo if r >= 0 else hhi)-Vhi
            assert pos(conservative) <= pos(2*h*r-V)
            if constant_edges:
                assert U == P
                counts['equality_checks'] += 1
            counts['thresholds'] += 1
            counts['histogram_checks'] += 1
        counts['graphs'] += 1

# Explicit unequal complete-bipartite witness.
n=5; h=F(6,25); V=F(6,625)
X=[F(3,25)]*2+[F(-2,25)]*3
Q=sum(pos(-(x+y)/2) for x in X for y in X)/25
D=sum(pos(-x) for x in X)/5
U=Q-D/5
I=sum((1-F(1,5)-(x+2*h))*pos(-x) for x in X)/5
assert U == I == F(12,625)
# One edge and an isolated vertex: the incidence bound is strictly weaker.
X=[F(1,9),F(1,9),F(-2,9)]; h=F(1,9)
Q=sum(pos(-(x+y)/2) for x in X for y in X)/9
D=sum(pos(-x) for x in X)/3
U=Q-D/3
I=sum((1-F(1,3)-(x+2*h))*pos(-x) for x in X)/3
assert U == F(2,81) and I == F(4,81)
print(json.dumps(counts, sort_keys=True))
print('PASS exact pair partition, both degree-only bounds, outward bins and signed cell bounds')
print('PASS constant original-edge sums attain U at every tested threshold')
print('PASS K(2,3) at r=0: P=U=I=12/625')
print('PASS K2 plus isolated vertex at r=0: P=U=2/81 < I=4/81')
print('Residual annulus OPEN; no complete degree/trajectory cover asserted')
