"""Exact endpoint-pair identities and score regressions; no file writes."""
from fractions import Fraction as F
from itertools import combinations, permutations
import json


def main():
    counts = dict(graphs=0, orders=0, partitions=0, zero_intervals=0,
                  score_duals=0, sharp_bicliques=0)
    for n in range(2, 6):
        edges = list(combinations(range(n), 2))
        full = (1 << len(edges))-1

        def degrees(mask):
            return [sum(bool(mask >> i & 1) and v in e
                        for i, e in enumerate(edges)) for v in range(n)]

        def live(H, J):
            ns = [set() for _ in range(n)]
            for i, (u, v) in enumerate(edges):
                if J >> i & 1:
                    ns[u].add(v)
                    ns[v].add(u)
            return F(sum(bool(H >> i & 1) and not(ns[u] & ns[v])
                         for i, (u, v) in enumerate(edges)), n*n)

        if n < 5:
            originals = range(1, full)
        else:
            originals = [sum(1 << i for i, (u, v) in enumerate(edges)
                             if (v-u == 1 or (u, v) == (0, 4))),
                         sum(1 << i for i, (u, v) in enumerate(edges)
                             if u < 2 <= v)]
        for H in originals:
            counts['graphs'] += 1
            h = F(H.bit_count(), n*n)
            f = [F(d, n) for d in degrees(H)]
            X = [x-2*h for x in f]
            V = sum(x*x for x in X)/n
            M = 1-F(1, n)-2*h
            Y = [X[u]+X[v] for u, v in edges]
            QH = sum((Y[i]-V/h)**2 for i in range(len(edges))
                     if H >> i & 1)/(2*n*n)
            R = (F(1, 2)-F(1, n))*V-V*V/(2*h)
            assert sum(y*y for y in Y) == n*(n-2)*V
            assert sum(Y[i] for i in range(len(edges)) if H >> i & 1) == n*n*V
            assert R-QH == sum(Y[i]**2 for i in range(len(edges))
                               if not H >> i & 1)/(2*n*n)
            assert V*V/M <= R-QH
            tf = not any(all(H >> edges.index(e) & 1 for e in combinations(t, 2))
                         for t in combinations(range(n), 3))
            for order in permutations([i for i in range(len(edges)) if not H >> i & 1]):
                counts['orders'] += 1
                masks = [H]
                for i in order:
                    masks.append(masks[-1] | 1 << i)
                if tf:
                    prefix = h*h/2+h/(2*n*n)
                    score = prefix+sum(live(H, J) for J in masks[1:])/(n*n)
                for snaps in (masks, [H, H, masks[len(masks)//2], full]):
                    ms = [[1-F(d, n) for d in degrees(J)] for J in snaps]
                    mu = [sum(m)/n for m in ms]
                    C = [sum(x*y for x, y in zip(f, m))/n for m in ms]
                    delta = [x-y for x, y in zip(mu, mu[1:])]
                    aa = [x-y-2*h*d for x, y, d in zip(C, C[1:], delta)]
                    assert sum(aa) == -V
                    assert sum(a*a/d for a, d in zip(aa, delta) if d) <= R-QH
                    for j, (a, d) in enumerate(zip(aa, delta)):
                        inserted = snaps[j+1] ^ snaps[j]
                        assert a == sum(Y[i] for i in range(len(edges))
                                        if inserted >> i & 1)/(n*n)
                        assert -2*h*d <= a <= M*d
                        counts['zero_intervals'] += d == 0
                    counts['partitions'] += 1
                    if not tf:
                        continue
                    for mode in range(3):
                        z = [min(min(m), F(1, 4)) for m in ms[:-1]]
                        theta = [F((i+mode) % 3, 2) for i in range(len(delta))]
                        beta = [d*t/(2*(1-2*r)) for d, t, r in zip(delta, theta, z)]
                        D = sum(d*((1-t)*h-2*h*r*t/(1-2*r))/2
                                for d, t, r in zip(delta, theta, z))
                        b = [sum(beta[j:]) for j in range(1, len(mu))]
                        A0 = 2*h*sum(x*y for x, y in zip(beta, mu))-V*sum(beta)
                        for lam, eta in ((F(0), F(0)), (F(10), F(-1, 2)), (F(1, 2), F(1, 7))):
                            U = A0-eta*V+lam*(R-QH)
                            for d, bj in zip(delta, b):
                                if lam:
                                    x = min(M, max(-2*h, -(bj+eta)/(2*lam)))
                                    psi = -(bj+eta)*x-lam*x*x
                                else:
                                    psi = max((bj+eta)*2*h, -(bj+eta)*M)
                                U += d*psi
                            assert sum(x*y for x, y in zip(beta, C)) <= U
                            assert score <= prefix+D+U
                            counts['score_duals'] += 1
    for n in range(3, 21):
        for p in range(1, n):
            h = F(p*(n-p), n*n)
            X = [F(n-p, n)-2*h]*p+[F(p, n)-2*h]*(n-p)
            V = sum(x*x for x in X)/n
            R = (F(1, 2)-F(1, n))*V-V*V/(2*h)
            energy = F(0)
            for vertices in (range(p), range(p, n)):
                sums = [X[u]+X[v] for u, v in combinations(vertices, 2)]
                if sums:
                    delta = F(2*len(sums), n*n)
                    a = sum(sums)/(n*n)
                    energy += a*a/delta
            assert energy == R
            counts['sharp_bicliques'] += 1
    h, V = F(1, 5), F(1, 1000)
    delta, aa = [F(3, 10)]*2, [F(-11, 1000), F(1, 100)]
    old, new = V-V*V/(2*h), V/2-V*V/(2*h)
    energy = sum(a*a/d for a, d in zip(aa, delta))
    assert sum(aa) == -V
    assert all(-2*h*d <= a <= (1-2*h)*d for a, d in zip(aa, delta))
    assert new == F(199, 400000) < energy == F(221, 300000) < old == F(399, 400000)
    lam, eta = F(10), F(-1, 2)
    upper = -eta*V+lam*new
    for d, b in zip(delta, [F(1), F(0)]):
        x = -(b+eta)/(2*lam)
        assert -2*h <= x <= 1-2*h
        upper += d*(-(b+eta)*x-lam*x*x)
    assert upper == F(369, 40000)
    assert -aa[0]-upper == F(71, 40000)
    print(json.dumps(counts, sort_keys=True))
    print('PASS exact pair identities, chronological energy, zero increments and mixed-score duals')
    print('PASS complete bipartite equality cases through n=20')
    print('PASS old boxed feasible energy 221/300000 exceeds pair budget 199/400000')
    print('PASS support dual 369/40000 excludes old feasible value 11/1000 by 71/40000')
    print('Residual annulus OPEN; scalar obstruction is not a graph counterexample')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
