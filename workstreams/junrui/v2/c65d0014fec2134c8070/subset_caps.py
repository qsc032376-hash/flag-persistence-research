"""Exact regressions for induced-subset capacities; no external packages."""
from fractions import Fraction as F
from itertools import combinations

assert __debug__
graphs = subsets = duals = 0
for n in range(2, 6):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        edges = {e for j, e in enumerate(pairs) if mask >> j & 1}
        if any({(a,b),(a,c),(b,c)} <= edges for a,b,c in combinations(range(n),3)):
            continue
        graphs += 1
        deg = [sum(v in e for e in edges) for v in range(n)]
        h = F(len(edges), n*n)
        for sm in range(1 << n):
            S = {v for v in range(n) if sm >> v & 1}
            m = len(S)
            cap = F(2*((m*m)//4), n*n)
            actual = F(2*sum(a in S and b in S for a,b in edges), n*n)
            assert actual <= cap
            subsets += 1
            # Singleton bins, one induced-subset multiplier, signed vertex dual.
            gamma = F(3,7)
            y = [F(2*v-n, 3*n) for v in range(n)]
            r = F(1,11)
            edge_hinge = sum(2*max(F(0),r+2*h-F(deg[a]+deg[b],2*n))/n**2
                             for a,b in edges)
            dual = 2*sum(y[v]*F(deg[v],n*n) for v in range(n))-gamma*cap
            for a,b in pairs:
                c = max(F(0),r+2*h-F(deg[a]+deg[b],2*n))
                penalty = gamma if a in S and b in S else 0
                z = max(F(0),y[a]+y[b]-penalty-c)
                assert y[a]+y[b]-z-penalty <= c
                dual -= 2*z/n**2
            assert dual <= edge_hinge
            duals += 1

# An actual simple graph passing L's incidence constraints, but not triangle-free.
n = 100
edges = {tuple(sorted((v,(v+j)%90))) for v in range(90) for j in range(1,25)}
deg = [sum(v in e for e in edges) for v in range(n)]
assert deg == [48]*90+[0]*10
p, f = F(9,10), F(12,25)
h = p*f/2
V = p*f*f-(2*h)**2
sigma_proxy = h-p*f*f  # Only equals one-edge triple mass under triangle-freeness.
t = p*f
assert t <= p*p-p/n and 2*f < 1
cap = F(2*((90*90)//4), n*n)
assert (h,V,sigma_proxy,t-cap) == (F(27,125),F(324,15625),F(27,3125),F(27,1000))
assert h > F(1945,10000) and V > F(5,10**9) and 0 < sigma_proxy < F(40875,10**6)
assert len(edges) == 2160
assert 2*F(431,1000)-2*F(217,1000)-F(901,1000)**2/2 == F(44199,2000000)
print('PASS',graphs,'triangle-free graphs;',subsets,'subset caps;',duals,'exact dual checks')
print('Excluded incidence histogram: h=',h,'V=',V,'sigma_proxy=',sigma_proxy)
print('Ordered induced-edge excess=',t-cap,'; graph witness has triangles; no prescribed edit claimed')
print('PASS outward structural cell margin 44199/2000000')
