"""Replay the new cut identities in integer units and constants over Q."""
from fractions import Fraction as F
from itertools import combinations

assert __debug__
k = F(529, 2500)
assert k < F(".2116641387464")
assert F(79, 6)*F(9, 2)+2 == F(245, 4)
for h, n in [(0, 250), (F(".1945"), 170), (F(".24"), 150)]:
    c = F(161, 6)-F(553, 12)*h
    assert c == F(1, 2)+F(79, 6)*(2-F(7, 2)*h)
    loss = k*(1-F(3, 2*n))**2-c/n
    assert loss > F(1, 10)
    print("N", n, "loss coefficient at least", loss)


def check(n):
    edges = list(combinations(range(n), 2))
    cuts = [sum(1 << j for j, (a, b) in enumerate(edges)
                if ((s >> a) ^ (s >> b)) & 1) for s in range(1 << n)]
    targets = [[cuts[s] for s in range(1 << n) if s.bit_count() == m]
               for m in range(n//2+1)]
    triangles = [sum(1 << edges.index(e) for e in combinations(t, 2))
                 for t in combinations(range(n), 3)]
    count = 0
    for graph in range(1 << len(edges)):
        if any(graph & t == t for t in triangles):
            continue
        count += 1
        triples = sum((graph & t).bit_count() == 1 for t in triangles)
        h = graph.bit_count()
        adj = [0]*n
        for j, (a, b) in enumerate(edges):
            if graph >> j & 1:
                adj[a] |= 1 << b
                adj[b] |= 1 << a
        assert n*h-sum(s.bit_count()**2 for s in adj) == triples
        si = sd = lhs = rhs = 0
        dist = [min((graph ^ c).bit_count() for c in row) for row in targets]
        for s in adj:
            a = s.bit_count()
            i = (graph & ~cuts[s]).bit_count()
            d = (cuts[s] & ~graph).bit_count()
            si += i
            sd += d
            lhs += 2*(n*n-2*a*(n-a))*d
            rhs += 2*(n*n-2*h)*d+i*i-(2*d-i)**2
            for m, row in enumerate(targets):
                t = abs(min(a, n-a)-m)
                cost = t*(n-t)
                assert cost == min((cuts[s] ^ c).bit_count() for c in row)
                assert abs(dist[m]-cost) <= i+d
                assert n*dist[m] >= triples
        assert si == triples and sd == 2*triples and lhs == rhs
        assert n*lhs <= n*(4*n*n-7*h)*triples-9*triples**2
    return count


counts = [check(n) for n in range(1, 7)]
print("triangle-free graphs", counts, "total", sum(counts))
assert counts == [1, 2, 7, 41, 388, 5789]
