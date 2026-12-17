"""Exact structural boundary audit; no files or external processes are used."""
from itertools import combinations, permutations
from fractions import Fraction as F
import json

assert __debug__
counts = dict(graphs=0, zero_R=0, positive_R=0, motif_checks=0)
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
        M = len(edges)
        ii = [sum(u not in adj[v] and w not in adj[v] for u, w in edges)
              for v in range(n)]
        rnum = sum(i * (M-i) for i in ii)
        jnum = sum(len(adj[v]) * ii[v] for v in range(n))
        p4 = k22 = 0
        for v, x, y, z in orders:
            if x not in adj[v] or z not in adj[y]:
                continue
            if y in adj[v] or z in adj[v]:
                continue
            if y in adj[x] and z not in adj[x]:
                p4 += 1
            if y not in adj[x] and z not in adj[x]:
                k22 += 1
        assert 2*jnum == 2*p4+k22
        assert jnum*jnum <= M*n*rnum
        # Independent recognition of one complete biclique plus isolates.
        nonisolated = {v for v in range(n) if adj[v]}
        if not nonisolated:
            recognized = True
        else:
            v = min(nonisolated)
            A = adj[v]
            B = nonisolated-A
            recognized = all(adj[a] == B for a in A) and all(adj[b] == A for b in B)
        assert (rnum == 0) == recognized == (p4+k22 == 0)
        if M:
            R = F(rnum, n**5)
            h = F(M, n*n)
            motif = F(p4, n**4)+F(k22, 2*n**4)
            assert R >= motif*motif/h
        counts['graphs'] += 1
        counts['zero_R' if not rnum else 'positive_R'] += 1
        counts['motif_checks'] += 1
print(json.dumps(counts, sort_keys=True))
print('PASS exact induced P4/2K2 identity, operator bound and zero-R classification through n=6')
print('No positive motif floor on the residual annulus is asserted; no score exclusion follows alone.')
