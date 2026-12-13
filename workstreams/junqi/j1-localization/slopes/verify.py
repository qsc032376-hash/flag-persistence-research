"""Exact scalar replay and small weighted regressions for the lower envelope."""

from fractions import Fraction as F
from itertools import product


def constants():
    amin, a, z = map(F, (".4325", ".4327", ".2644"))
    bmin, bmax = 1 - a, 1 - amin
    assert z * (1 - z) < F(".1945")
    assert a * a < F(".1945") and 2 * z > a
    k = F(".183")
    assert 2 * (a - z) ** 2 / amin < F(".132") < k
    assert z**2 / (4 * (2 * z - a)) < k
    assert 2 * bmin - 3 * a / 2 - (F(1, 4) + F(1, 3)) * (bmax + k) > F(".04")
    assert bmin**2 - a * (1 - 9 * F(".1") ** 2) * (bmax + k) > 0
    j, split, k = map(F, (".0188", ".28", ".152"))
    assert F(".1") * a * a < j < split**2 / 2
    assert F(".132") < k
    assert j / (2 * split - a) < k
    assert j * (1 - j / split**2) / (2 * z - a) < k
    assert bmin**2 - a * (bmax + k) > 0
    j, k = F(".0051"), F(".054")
    cap = 2 * a - bmin
    assert cap == F(".2981") and cap * (cap - z) / 2 < j
    assert max(2 * j**2 / (amin * z**2), j / (2 * z - a)) < k
    assert bmin**2 - a * (bmax + k) > F(".052")
    assert F(".052") * z / bmax**2 > cap - z == F(".0337")
    print("§4.3 rational endpoint inequalities passed")


def identities():
    # Each difference below is polynomial of degree <= 4 per input.
    # Five distinct values per variable suffice by univariate interpolation.
    for a, x, i, j in product(range(-2, 3), repeat=4):
        b, y = 1 - a, 1 - x
        c, h = b - a, x * y
        delta, C = h - a * b, h - i
        M = i - delta
        assert a * b * (i - j) - M * (h + i - 2 * j) == (
            h * delta - i**2 - (a * b - 2 * M) * j
        )
        assert b * (C + 2 * j) ** 2 + a * (h + i - 2 * j) ** 2 == (
            4 * a * b * h**2 + (c * h - i + 2 * j) ** 2
        )
        factor = (C - a * x) * (a * y - C)
        assert M * (c * h - i) - a * (h * delta - i**2) == b * factor
        assert M * C - a**2 * i == factor
        assert h * delta - ((x - a) * y) ** 2 == a * y * (x - a) * (y - x)
    print("§2 five polynomial identities passed by interpolation")


def weighted(masses, edges, a, h, sigma, crossing):
    # Every pair of partially selected classes can transfer selected mass
    # between them. The crossing function has second derivative 4W_ij >= 0
    # along this transfer, so an optimum has only one partial class at most.
    assert sum(masses) == 1 and min(masses) >= 0
    n = len(masses)
    degree = [F(0)] * n
    for (u, v), prob in edges.items():
        assert u < v and 0 <= prob <= 1
        degree[u] += prob * masses[v]
        degree[v] += prob * masses[u]
    for u, v, w in product(range(n), repeat=3):
        if u < v < w:
            assert not all(edges.get(pair) for pair in ((u, v), (u, w), (v, w)))
    assert sum(m * d for m, d in zip(masses, degree)) == 2 * h
    assert sum(m * d**2 for m, d in zip(masses, degree)) == h - sigma
    best = F(-1)
    for partial in range(n):
        for mask in range(1 << n):
            if mask >> partial & 1:
                continue
            z = [m * (mask >> k & 1) for k, m in enumerate(masses)]
            z[partial] = a - sum(z)
            if 0 <= z[partial] <= masses[partial]:
                best = max(best, sum(
                    p * (z[u] * (masses[v] - z[v]) + z[v] * (masses[u] - z[u]))
                    for (u, v), p in edges.items()
                ))
    assert best == crossing


def examples(a):
    b, c = 1 - a, 1 - 2 * a
    h0 = a * b
    for X, Y in [(F(".39"), F(".6")), (a, b), (F(".1945") / b, b)]:
        h, sigma = X * Y, X * Y * (1 - X - Y)
        assert h <= h0 and 0 <= sigma <= h * (h0 - h) / b
        weighted([X, Y, 1 - X - Y], {(0, 1): F(1)}, a, h, sigma, b * X)
    h = F(".1945")
    for lam in (F(0), F(1, 3), F(1)):
        sizes = [h / b, a - h / b, b]
        edges = {(0, 2): 1 - lam + lam * h / h0, (1, 2): lam * h / h0}
        sigma = h - h**2 / b - sum(
            sizes[k] * (b * edges[k, 2]) ** 2 for k in range(2)
        )
        assert h * (h0 - h) / b <= sigma <= h * (h0 - h) / h0
        weighted(sizes, edges, a, h, sigma, h)
    for x, r in [(F(".45"), F(".55")), (F(".45"), F(".549"))]:
        y, h = 1 - x, x * (1 - x)
        t, C = b - r, a * r
        i, M = h - C, h0 - C
        P = h * (h - h0) - i**2
        assert (x - a) * y <= i <= c * h and P > 0
        sigma = h - 4 * h**2 - (c * h - i) ** 2 / h0 - P**2 / (b * M * C)
        d = (y - r) * (r - x)
        assert sigma == d - d**2 * (1 / r + 1 / t)
        weighted([a, t, r], {(0, 2): F(1), (1, 2): i / (t * r)}, a, h, sigma, C)
    for h in (F(".1945"), F(".2401"), h0, F(1, 4)):
        for i in (c * h / 2, c * h):
            if h * (h - h0) > i**2:
                continue
            C = h - i
            sigma = h - 4 * h**2 - (c * h - i) ** 2 / h0
            r, t = b * h / (h + i), b * i / (h + i)
            edges = {(0, 2): C / (a * r), (1, 2): i / (t * r)}
            weighted([a, t, r], edges, a, h, sigma, C)
    print(f"a={a}: small weighted constructions and all target cuts passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are enabled")
    constants()
    identities()
    for target in map(F, (".4325", ".432584", ".4327")):
        examples(target)
