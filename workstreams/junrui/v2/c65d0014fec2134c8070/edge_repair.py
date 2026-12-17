"""Independent exact edge-anchored repair audit. No external dependencies."""
from itertools import combinations, permutations
import json

assert __debug__
counts = dict(graphs=0, weighted_cases=0, anchors=0, empty_cases=0)
for n in range(2, 7):
    pairs = list(combinations(range(n), 2))
    orders = list(permutations(range(n), 4))
    for mask in range(1 << len(pairs)):
        adj = [set() for _ in range(n)]
        edges = []
        for k, (u, v) in enumerate(pairs):
            if mask >> k & 1:
                adj[u].add(v)
                adj[v].add(u)
                edges.append((u, v))
        if any(adj[u] & adj[v] for u, v in edges):
            continue
        counts['graphs'] += 1
        weights = [[1]*n]
        if n <= 5:
            weights += [[v+1 for v in range(n)], [v % 3 for v in range(n)]]
        for w in weights:
            counts['weighted_cases'] += 1
            total = sum(w)
            mass = sum(w[u]*w[v] for u, v in edges)
            if not mass:
                counts['empty_cases'] += 1
                continue
            p4 = k22 = 0
            for v, x, y, z in orders:
                if x not in adj[v] or z not in adj[y] or y in adj[v] or z in adj[v]:
                    continue
                wt = w[v]*w[x]*w[y]*w[z]
                if y in adj[x] and z not in adj[x]:
                    p4 += wt
                if y not in adj[x] and z not in adj[x]:
                    k22 += wt
            costs = []
            summed = 0
            for u, v in edges:
                if not w[u]*w[v]:
                    continue
                a, b = adj[v], adj[u]
                assert not a & b
                target = {(x, y) for x, y in pairs
                          if (x in a and y in b) or (x in b and y in a)}
                cost = sum(w[x]*w[y] for x, y in set(edges) ^ target)
                outside = set(range(n))-a-b
                holes = sum(w[x]*w[y] for x in a for y in b if y not in adj[x])
                deleted = sum(w[x]*w[y] for x, y in edges if x in outside or y in outside)
                assert cost == holes+deleted
                summed += 2*w[u]*w[v]*cost
                costs.append(cost)
                counts['anchors'] += 1
            assert 2*summed == 6*p4+k22
            best = min(costs)
            assert 4*mass*best <= 6*p4+k22
            ii = [sum(w[x]*w[y] for x, y in edges
                      if x not in adj[v] and y not in adj[v]) for v in range(n)]
            rnum = sum(w[v]*ii[v]*(mass-ii[v]) for v in range(n))
            assert 9*total*rnum >= 4*mass*best*best
            assert (best == 0) == (rnum == 0)
print(json.dumps(counts, sort_keys=True))
print('PASS exact repair decomposition, weighted anchor average, constructive distance and R bounds')
print('No prescribed-edit lower bound or positive chronological score margin is inferred.')
