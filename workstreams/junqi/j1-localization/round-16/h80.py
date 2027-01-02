#!/usr/bin/env python3
"""Exact measured reachability controls for H80; standard library only."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def powerset(n):
    for k in range(1 << n):
        yield {i for i in range(n) if k >> i & 1}


def cover_min(ca, cb, edges):
    return min(sum(ca[i] for i in a) + sum(cb[j] for j in b)
               for a in powerset(len(ca)) for b in powerset(len(cb))
               if all(i in a or j in b for i, j in edges))


def exact_maxflow(ca, cb, edges):
    """Independent rational Edmonds-Karp from zero, in finite controls only."""
    na, nb = len(ca), len(cb)
    s, t = na + nb, na + nb + 1
    n = t + 1
    cap = [[Q(0) for _ in range(n)] for _ in range(n)]
    for i, c in enumerate(ca):
        cap[s][i] = c
    for j, c in enumerate(cb):
        cap[na + j][t] = c
    for i, j in edges:
        cap[i][na + j] = sum(ca) + sum(cb) + 1
    total = Q(0)
    while True:
        prev = {s: None}
        queue = [s]
        for v in queue:
            for u in range(n):
                if u not in prev and cap[v][u] > 0:
                    prev[u] = v
                    queue.append(u)
            if t in prev:
                break
        if t not in prev:
            return total
        path = []
        u = t
        while u != s:
            v = prev[u]
            path.append((v, u))
            u = v
        d = min(cap[v][u] for v, u in path)
        total += d
        for v, u in path:
            cap[v][u] -= d
            cap[u][v] += d


def explicit_path_mass(depth, xi, mu, sa, sb, ra, rb):
    """Independent finite path-sequence product, not the density recurrence."""
    terms = [(i, ra[i]) for i in range(len(sa)) if ra[i]]
    for k in range(depth + 1):
        nxt = [(j, mass * v / sa[i]) for i, mass in terms
               for (a, j), v in xi.items() if a == i]
        if k == depth:
            return sum(mass * rb[j] / sb[j] for j, mass in nxt)
        terms = [(i, mass * v / sb[j]) for j, mass in nxt
                 for (i, b), v in mu.items() if b == j]
    raise AssertionError


def check_law(sa, sb, ca, cb, xi, mu, M, depth, explicit=False):
    na, nb = len(sa), len(sb)
    assert all(0 <= c <= s for c, s in zip(ca, sa))
    assert all(0 <= c <= s for c, s in zip(cb, sb))
    assert all(v > 0 for v in xi.values())
    assert all(e in xi and v >= 0 for e, v in mu.items())
    mua = [sum(mu.get((i, j), 0) for j in range(nb)) for i in range(na)]
    mub = [sum(mu.get((i, j), 0) for i in range(na)) for j in range(nb)]
    m = sum(mua)
    assert m == sum(mub) <= M
    ra = [a - u for a, u in zip(ca, mua)]
    rb = [b - u for b, u in zip(cb, mub)]
    assert min(ra + rb) >= 0
    delta = M - m
    alpha = [r / s for r, s in zip(ra, sa)]  # density
    R = {i for i, r in enumerate(ra) if r > 0}
    R0 = set(R)
    cumA, cumB = set(), set()
    positive = False
    fringe_sum = Q(0)
    min_upper = None
    for k in range(depth):
        beta = [sum(alpha[i] * xi.get((i, j), Q(0)) for i in range(na)) / sb[j]
                for j in range(nb)]
        cumA |= {i for i, x in enumerate(alpha) if x}
        cumB |= {j for j, y in enumerate(beta) if y}
        S = {j for i, j in xi if i in R}
        assert R == cumA and S == cumB
        path = sum(x * y for x, y in zip(beta, rb))
        if explicit and k <= 2:
            assert path == explicit_path_mass(k, xi, mu, sa, sb, ra, rb)
        positive |= path > 0
        g = sum(rb[j] for j in S)
        assert positive == (g > 0)
        P = {i for (i, j), v in mu.items() if v and j in S}
        Rp = R | P
        frontier = sum(mua[i] for i in Rp - R)
        mk = sum(v for (i, j), v in mu.items() if i not in R and j in S)
        assert mk <= frontier
        cost = sum(ca[i] for i in range(na) if i not in R) + sum(cb[j] for j in S)
        assert all(i not in R or j in S for i, j in xi)
        assert cost == m + g + mk
        assert M <= cost
        fringe_sum += mk
        min_upper = min(g + mk, min_upper) if min_upper is not None else g + mk
        assert fringe_sum <= sum(mua[i] for i in Rp - R0) <= m
        assert delta <= min_upper <= g + Q(sum(mua[i] for i in Rp - R0)) / (k + 1)
        if not positive:
            assert delta <= m / (k + 1)
        alpha = [sum(beta[j] * mu.get((i, j), Q(0)) for j in range(nb)) / sa[i]
                 for i in range(na)]
        if Rp == R:  # complete reached cut: no double-covered matching mass.
            assert mk == 0 and delta <= g
        R = Rp
    assert positive == (delta > 0)
    return delta


def unit_controls():
    edges = list(product(range(3), repeat=2))
    masks = list(range(1 << len(edges)))
    matchings = []
    for sub in masks:
        es = [e for k, e in enumerate(edges) if sub >> k & 1]
        if len({e[0] for e in es}) == len(es) == len({e[1] for e in es}):
            matchings.append((sub, es))
    assert len(matchings) == 34
    qty = 0
    positive = 0
    for mask in masks:
        xi = {e: Q(1 + (k % 3), 5) for k, e in enumerate(edges) if mask >> k & 1}
        legal = [(sub, es) for sub, es in matchings if sub & mask == sub]
        M = Q(max(len(es) for _, es in legal))
        assert cover_min([Q(1)] * 3, [Q(1)] * 3, xi) == M
        for _, es in legal:
            mu = {e: Q(1) for e in es}
            delta = check_law([Q(1)] * 3, [Q(1)] * 3,
                              [Q(1)] * 3, [Q(1)] * 3,
                              xi, mu, M, 4)
            qty += 1
            positive += delta > 0
    print("unit masks", len(masks), "matching states", qty,
          "strictly improvable", positive)


def rational_controls():
    rng = Random(20270102)
    qty = positive = 0
    for _ in range(200):
        sa = [Q(rng.randint(1, 6), 7) for _ in range(3)]
        sb = [Q(rng.randint(1, 6), 7) for _ in range(3)]
        ca = [s * Q(rng.randint(0, 4), 4) for s in sa]
        cb = [s * Q(rng.randint(0, 4), 4) for s in sb]
        xi = {(i, j): Q(rng.randint(1, 5), 11)
              for i, j in product(range(3), repeat=2) if rng.randrange(3)}
        ra, rb = list(ca), list(cb)
        mu = {}
        for i, j in rng.sample(list(xi), len(xi)):
            x = min(ra[i], rb[j]) * Q(rng.randint(0, 4), 4)
            if x:
                mu[i, j] = x
                ra[i] -= x
                rb[j] -= x
        M = exact_maxflow(ca, cb, xi)
        assert M == cover_min(ca, cb, xi)
        delta = check_law(sa, sb, ca, cb, xi, mu, M, 4, explicit=True)
        qty += 1
        positive += delta > 0
    print("rational weighted matching states", qty, "strictly improvable", positive)


def layers():
    for n in (1, 2, 3, 5, 8, 16):
        w = Q(1, 2 * (n + 1))
        xi = {(i, i): w for i in range(n + 1)}
        xi.update({(i + 1, i): w for i in range(n)})
        mu = {(i + 1, i): w for i in range(n)}
        M = (n + 1) * w
        assert check_law([w] * (n + 1), [w] * (n + 1),
                         [w] * (n + 1), [w] * (n + 1),
                         xi, mu, M, n + 1) == w
        assert n * w / n == w
        print("layered depth", n, "shortest length", 2 * n + 1,
              "sharp missing mass", w)


def small_mass():
    for k in (1, 10, 100):
        w = Q(1, 10 ** k)
        assert explicit_path_mass(0, {(0, 0): w}, {}, [Q(1)], [Q(1)],
                                  [Q(1)], [Q(1)]) == w
        assert exact_maxflow([Q(1)], [Q(1)], {(0, 0): w}) == 1
    print("small raw path mass, fixed capacity gap: 3 controls")


if __name__ == "__main__":
    unit_controls()
    rational_controls()
    layers()
    small_mass()
