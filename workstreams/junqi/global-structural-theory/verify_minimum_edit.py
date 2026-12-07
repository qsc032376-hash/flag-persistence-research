"""Reproduce the finite cut identities and rational midpoint checks in Task A."""
import argparse
import json
from itertools import combinations, product
from pathlib import Path


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def boundary(rows, side, opposite):
    return sum((rows[u] & opposite).bit_count() for u in vertices(side))


def missing_square(rows, a, b):
    best = 0
    s = a
    while s:
        common = b
        for u in vertices(s):
            common &= ~rows[u]
        best = max(best, min(s.bit_count(), common.bit_count()))
        s = (s - 1) & a
    return best


def check_fractional(rows, cost):
    # f_i=t_i/4; all energies are multiplied by 16 n^2.
    n = len(rows)
    m = sum(x.bit_count() for x in rows) // 2
    edges = [(u, v) for u in range(n) for v in vertices(rows[u]) if u < v]
    count = 0
    for t in product(range(5), repeat=n):
        a = sum(t)
        cross_num = sum(4*(t[u]+t[v])-2*t[u]*t[v] for u, v in edges)
        excess = 16*(m-cost) + a*(4*n-a) - 2*cross_num
        assert excess >= 0
        soft = sum(min(x, 4-x) for x in t)
        # Check excess >= (3-2 sqrt(2))*soft^2 with integers.
        residual = 3*soft**2-excess
        assert residual <= 0 or residual**2 <= 8*soft**4
        count += 1
    return count


def check_graph(rows):
    n = len(rows)
    full = (1 << n) - 1
    h = sum(x.bit_count() for x in rows) // 2
    costs = []
    for a in range(full+1):
        b = full ^ a
        costs.append(h+a.bit_count()*b.bit_count()-2*boundary(rows, a, b))
    opt = min(costs)
    fractional = check_fractional(rows, opt) if n <= 4 else 0
    count = 0
    for a in range(full+1):
        if a & 1 or costs[a] != opt:
            continue
        b = full ^ a
        if a.bit_count() > b.bit_count():
            a, b = b, a
        p, q = a.bit_count(), b.bit_count()
        crossing = boundary(rows, a, b)
        d = p*q-crossing
        i_a, i_b = boundary(rows, a, a)//2, boundary(rows, b, b)//2
        residual = [row ^ (b if a >> v & 1 else a) for v, row in enumerate(rows)]
        slack = [n-1-2*row.bit_count() for row in residual]
        for s in range(full+1):
            k = s.bit_count()
            gain = costs[a ^ s]-opt
            assert gain == k*(n-k)-2*boundary(residual, s, full ^ s)
            assert gain == sum(slack[v] for v in vertices(s))-k*(k-1)+2*boundary(residual, s, s)
            assert gain >= 0
            for part, opposite in ((a, b), (b, a)):
                if s & ~part:
                    continue
                assert (2*boundary(rows, s, part ^ s) <= 2*boundary(rows, s, opposite)
                        + k*(part.bit_count()-opposite.bit_count()-k))
        count += 1
        if not p:
            continue
        r = missing_square(rows, a, b)
        delta = q-p
        # Multiply (4) by 2 p^2 q.
        assert 2*p*p*q*(i_a+i_b) <= delta*p*q*d + 2*d*r*(2*p*p+(2*p+delta)*q)
        if delta:
            assert i_a*q*(delta+1) <= 4*d*d
            assert 2*p*p*delta*i_b <= delta*delta*p*d + 8*(2*p+delta)*d*d
    return count, fractional


def local_trap():
    edges = {(0, 3), (0, 5), (1, 2), (1, 4), (2, 3)}
    all_pairs = set(combinations(range(6), 2))
    def residual(part):
        return edges ^ {e for e in all_pairs if (e[0] in part) != (e[1] in part)}
    old = residual({0, 1})
    new = residual({1, 3, 5})
    maximum_degree = max(sum(v in edge for edge in old) for v in range(6))
    assert (len(old), len(new), maximum_degree) == (5, 4, 2)
    return dict(initial_cost=len(old), improved_cost=len(new), maximum_degree=maximum_degree)


def run():
    totals = []
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        graphs = cuts = fractional = 0
        for mask in range(1 << len(pairs)):
            rows = [0]*n
            for u, v in (pairs[i] for i in vertices(mask)):
                if rows[u] & rows[v]:
                    break
                rows[u] |= 1 << v
                rows[v] |= 1 << u
            else:
                c, f = check_graph(rows)
                graphs += 1
                cuts += c
                fractional += f
        totals.append(dict(n=n, triangle_free_graphs=graphs, nearest_cuts=cuts,
                           rational_cut_tests=fractional))
    sharp = 0
    for a in range(1, 21):
        for b in range(a+1, 30):
            for t in range(1, b-a+1):
                s = (b-a-t)//2
                z = b-t-s
                if min(z-t, z-a-s) < 0:
                    continue
                x, y = t, a+s
                candidates = []
                for flip in product(range(2), repeat=3):
                    side = sum(v*k for v, k in zip(flip, (x, y, z)))
                    boundary_disagreements = x*y if flip[0] != flip[1] else 0
                    candidates.append(x*y+side*(a+b-side)-2*boundary_disagreements)
                assert min(candidates) == a*t+s*t
                sharp += 1
    return dict(graphs=totals, extremal_constructions=sharp, path_trap=local_trap())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    data = run()
    if args.check:
        assert json.loads(Path(__file__).with_name("minimum_edit_checks.json").read_text()) == data
    print(json.dumps(data, indent=2, sort_keys=True))
