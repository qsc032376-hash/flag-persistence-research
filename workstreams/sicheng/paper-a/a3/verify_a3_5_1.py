"""Exact checks of A3.5.1 using literal undirected edge sets as bitsets."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def edge_mask(pairs, predicate):
    return sum(1 << i for i, (x, y) in enumerate(pairs) if predicate(x, y))


def finite_checks():
    stats = Counter()
    for n in range(2, 13):
        pairs = list(combinations(range(n), 2))
        cuts = {}
        for k in range(1, n//2+1):
            cuts[k] = []
            for side in combinations(range(n), k):
                U = frozenset(side)
                target = edge_mask(pairs, lambda i, j: (i in U) != (j in U))
                cuts[k].append((U, target))
        # a,b,r,k,x,y,z below are counts. All costs are numbers of edits.
        for a in range(1, n//2+1):
            for b in range(a, n-a+1):
                r = n-a-b
                A, B = set(range(a)), set(range(a, a+b))
                original = edge_mask(pairs, lambda i, j: i in A and j in B)
                for k in range(1, a+1):
                    rows = [(U, (target ^ original).bit_count()) for U, target in cuts[k]]
                    optimum = min(cost for U, cost in rows)
                    winners = [U for U, cost in rows if cost == optimum]
                    assert len(winners) == comb(a, k)*(1 + (a == b))
                    assert optimum == a*b + k*(n-k) - 2*k*b
                    h = a-k
                    assert optimum == n*h + k*r - h*h - h*r
                    stats["partitions and targets"] += 1
                    for U, cost in rows:
                        x, y = len(U & A), len(U & B)
                        z = k-x-y
                        assert (cost == optimum) == (U <= A or (a == b and U <= B))
                        gap = cost-optimum
                        assert gap == 2*b*z + 2*(b-a)*y + 4*x*y
                        if a < b:
                            distance = min(len(U ^ best) for best in winners)
                            assert distance == 2*(y+z)
                            assert gap >= (b-a)*distance
                            if U <= B:
                                assert gap == (b-a)*distance
                                stats["positive sharp gaps"] += 1
                        else:
                            stats["equal-side cuts"] += 1
                        stats["cuts"] += 1
                        stats["split isolates"] += int(0 < z < r)
                        stats["strictly mixed"] += int(x*y*z > 0)
    for key in ("equal-side cuts", "positive sharp gaps", "split isolates", "strictly mixed"):
        assert stats[key] > 0
    print(dict(sorted(stats.items())))


def rational_checks():
    # Parameters are exact test values, not an enclosure proof for k or K.
    trials = 0
    for k, K in product((Q(1, 5), Q(2, 5), Q(".43258404247"), Q(49, 100)),
                        (Q(1, 5), Q(".469796085886"), Q(".469796085887"), Q(1))):
        h0 = (1-2*k)/(2+K/k)
        for divisor in (1, 2, 3, 10, 100, 10**12, 10**60):
            h = h0/divisor
            r = K*h/k
            a, b = k+h, 1-k-h-r
            assert 0 < k < a <= b and (a == b) == (divisor == 1)
            d = h*b + k*(h+r)
            assert d > 0 and d == a*b + k*(1-k) - 2*k*b
            assert d == (1+K)*h - (1+K/k)*h*h
            assert d**2/h**2 == ((1+K)-(1+K/k)*h)**2
            trials += 1
    print("Rational scale and boundary tests", trials)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    finite_checks()
    rational_checks()
    print("PASS")
