"""Finite regression checks. These do not prove the continuous score inequalities."""
from itertools import combinations, permutations
from math import comb

if not __debug__:
    raise SystemExit("run without -O")


def supports(n):
    """Test credits on exactly n labels, in all orders with every prefix break."""
    pairs = list(combinations(range(n), 2))
    count = best = 0
    for order in permutations(pairs):
        for k in range(len(order)+1):
            state = [set() for _ in range(n)]
            score = 0
            for j, (u, v) in enumerate(order):
                if j < k and state[u] & state[v]:
                    break
                state[u].add(v)
                state[v].add(u)
                for x, y in order[:min(j+1, k)]:
                    if len({u, v, x, y}) == n and not state[x] & state[y]:
                        score += 1
            else:
                count += 1
                best = max(score, best)
    assert best == (2 if n == 4 else 1)
    print(f'labels={n} histories={count} max credits using all labels={best}')


def graphs(n):
    pairs = list(combinations(range(n), 2))
    vertices = range(n)
    one = [1 << k for k in range(n)]
    incident = [sum(1 << k for k, edge in enumerate(pairs) if v in edge)
                for v in vertices]
    triangles = [sum(1 << k for k, (u, v) in enumerate(pairs) if u in t and v in t)
                 for t in combinations(vertices, 3)]
    cuts = []
    for mask in range(1 << (n-1)):
        size = mask.bit_count()
        cut = sum(1 << k for k, (u, v) in enumerate(pairs)
                  if bool(mask & one[u]) != bool(mask & one[v]))
        cuts.append((cut, min(size, n-size)))

    total = minima = 0
    for h in range(1 << len(pairs)):
        if any(h & t == t for t in triangles):
            continue
        total += 1
        edges = h.bit_count()
        sigma = sum((h & t).bit_count() == 1 for t in triangles)
        assert sigma == n*edges-sum((h & m).bit_count()**2 for m in incident)
        dist = [n*n]*(1+n//2)
        for cut, k in cuts:
            dist[k] = min(dist[k], (h ^ cut).bit_count())
        free = min(dist)
        assert free*n <= 3*sigma
        assert 2*sigma*n >= free*n*n-8*free**2
        for k, cost in enumerate(dist):
            assert cost >= abs(edges-k*(n-k)) and cost*n >= sigma
        for cut, p in cuts:
            mis = h ^ cut
            if mis.bit_count() != free:
                continue
            minima += 1
            assert all(2*(mis & m).bit_count() < n for m in incident)
            assert all(abs(v-abs(p-j)*(n-abs(p-j))) <= free
                       for j, v in enumerate(dist))
            # Replay charge at the first deleted label in decreasing current
            # mismatch degree. Check every intermediate retained vertex set.
            active = (1 << n)-1
            rest = mis
            triples = triangles
            paid = 0
            for size in range(n, 0, -1):
                z = rest.bit_count()
                square = sum((rest & m).bit_count()**2 for m in incident)
                t = sum(rest & tri == tri for tri in triples)
                assert sigma-paid == size*z-square+4*t
                v = max((v for v in vertices if active & one[v]),
                        key=lambda v: (rest & incident[v]).bit_count())
                d = (rest & incident[v]).bit_count()
                if d:
                    assert square*d <= d*d*z+2*z*z
                rest &= ~incident[v]
                step = sum((h & tri).bit_count() == 1 for tri in triples
                           if tri & incident[v])
                assert step >= d*(size-1-d)-rest.bit_count()
                triples = [tri for tri in triples if not tri & incident[v]]
                active ^= one[v]
                paid += step
            assert paid == sigma
    print(f'n={n} triangle-free graphs={total} minimizing cuts={minima}')
    return total


if __name__ == '__main__':
    for n in (2, 3, 4):
        supports(n)
    for v in range(100):
        def defect(t):
            return t**4-12*(2*comb(t, 4)+comb(t, 3)+comb(t, 2))
        assert defect(v+1)-defect(v) == 12*v*v-10*v+1 >= 1
    assert [graphs(n) for n in range(1, 7)] == [1, 2, 7, 41, 388, 5789]
