"""Finite consistency checks for A1.6. Run with Python 3.10+ and assertions."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "junqi"))
from verify_betti_bridge import betti, score
from verify_transfer import edges, has_witness, state


def edit_checks():
    """Count unordered disagreements directly, including split vertex blocks."""
    pairs = edges(range(4))
    graphs = list(product((0, 1), repeat=6))
    cuts = list(product((0, 1), repeat=4))
    fine = list(product(range(5), repeat=4))

    def cost(g, x, m):
        value = sum(i * (m - i) for i in x)
        for bit, (i, j) in zip(g, pairs):
            cross = x[i] * (m - x[j]) + x[j] * (m - x[i])
            value += m * m - cross if bit else cross
        return value

    opt = {}
    for g in graphs:
        for k in range(3):
            opt[g, k] = min(cost(g, x, 1) for x in cuts if sum(x) == k)
        best = [257] * 9
        for x in fine:
            if sum(x) <= 8:
                best[sum(x)] = min(best[sum(x)], cost(g, x, 4))
        for s, value in enumerate(best):
            k, moved = divmod(s, 4)
            assert abs(value - 16 * opt[g, k]) <= moved * (16 - moved)

    rectangles = {tuple(s[i]*t[j] + s[j]*t[i] for i, j in pairs)
                  for s in cuts for t in cuts}
    norms = {z: max(abs(sum(a*b for a, b in zip(z, r))) for r in rectangles)
             for z in product((-1, 0, 1), repeat=6)}
    for g, h in product(graphs, repeat=2):
        bound = 2 * norms[tuple(a-b for a, b in zip(g, h))]
        for k in range(3):
            assert abs(opt[g, k] - opt[h, k]) <= bound
    print("Edit: 576 grid minima, 12288 aligned cut tests")


def check_order(n, order):
    vertices = set(range(n))
    free, _ = score(n, order, 0)
    normal = sorted(order, key=lambda e: e not in free)
    assert score(n, normal, len(free))[0] == free
    totals = []
    for p in (2, 3):
        total = betti(n, normal, p)
        assert betti(n, order, p) <= total
        totals.append(total)

    for k in range(4, n + 1):
        # Count the same disjoint lifetime credits via S and T separately.
        by_s = by_t = all_credits = 0
        graph = frozenset()
        for f in normal:
            graph = graph.union([f])
            for extra in combinations(sorted(vertices.difference(f)), k - 4):
                sample = set(extra).union(f)
                outside = [e for e in graph if sample.isdisjoint(e)]
                u = sum(e in free and not has_witness(e, sample, graph)
                        for e in outside)
                by_s += u
                for p in (2, 3):
                    assert state(n, graph, p).rank2 >= len(outside) - u

        for labels in combinations(range(n), k):
            t = set(labels)
            induced = [e for e in normal if t.issuperset(e)]
            h = len(free.intersection(induced))
            all_credits += score(n, induced, h)[1]
            seen = set()
            for f in induced:
                seen.add(f)
                by_t += sum(t.difference(f).issuperset(e) and
                            not has_witness(e, t, seen)
                            for e in free.intersection(seen))
        assert by_s == by_t <= all_credits
        lam = Q(comb(n-k+2, 2), comb(n-2, 2))
        scale = lam * Q(comb(n, 4), comb(k, 4)) / comb(n, k)
        assert scale == Q(1, comb(n-2, k-4))
        assert max(totals) <= len(order)*n*(k-2) + scale*all_credits


def diagonal_checks():
    # Test both signs of each error in the d^3 approximation.
    c = Q(16, 100)
    count = 0
    for j in range(2, 102):
        d = Q(1, j)
        for a, b in product((-1, 1), repeat=2):
            ratio = (c*d**2 + a*d**3) / (d + b*d**3)**2
            bound = (d + c*(2*d**2 + d**4)) / (1-d**2)**2
            assert abs(ratio - c) <= bound
            count += 1
    print("Diagonal arithmetic:", count, "signed tests")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    edit_checks()
    for order in permutations(edges(range(4))):
        check_order(4, order)
    rng = Random(1616)
    for n in (5, 6, 7):
        labels = list(edges(range(n)))
        for _ in range(40):
            rng.shuffle(labels)
            check_order(n, labels)
    print("Sampling and rank: 720 exhaustive orders at n=4 and 120 seeded orders at n=5,6,7")
    diagonal_checks()
    print("PASS")
