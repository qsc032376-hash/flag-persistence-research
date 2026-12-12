"""Rational replay for the union ledger, the actual P2 gate and its constants."""
from fractions import Fraction as F
from itertools import combinations
import json
import random


def verify_union():
    """Product space of three rows, two columns; root masses 1/3 and 2/3."""
    rects = []
    for rows in range(8):
        for cols in range(4):
            rects.append(sum(1 << (2 * i + j) for i in range(3) for j in range(2)
                             if rows >> i & 1 and cols >> j & 1))
    checks = 0
    full = (1 << 6) - 1
    for a in rects:
        for b in rects:
            for mask in range(full + 1):
                clean = full ^ mask
                # Quantities scaled by three.
                avg = a.bit_count() + 2 * b.bit_count()
                missing_unused = 3 * mask.bit_count() - (mask & a).bit_count() - 2 * (mask & b).bit_count()
                union_reserve = (3 * ((a | b) & clean).bit_count()
                                 - (a & clean).bit_count() - 2 * (b & clean).bit_count())
                assert 3 * (a | b | mask).bit_count() == avg + missing_unused + union_reserve
                assert 3 * union_reserve >= 2 * ((a ^ b) & clean).bit_count()
                checks += 1
    return checks


def state(n, edges):
    nbr = [set() for _ in range(n)]
    for x, y in edges:
        nbr[x].add(y)
        nbr[y].add(x)
    return nbr


def chronological_gate(root_originals, rng):
    sides = [set(range(3)), set(range(3, 6))]
    core, exc = sides[0] | sides[1], {6, 7}
    n, m, k = 8, len(core), len(exc)
    original_cross = {(a, b) for a in sides[0] for b in sides[1]} - {(0, 3), (1, 4)}
    old = original_cross | root_originals
    old_nbr = state(n, old)
    assert all(old_nbr[x].isdisjoint(old_nbr[y]) for x, y in old)
    original_core = list(sorted(original_cross))
    original_root = list(sorted(root_originals))
    suffix = list(sorted(set(combinations(range(n), 2)) - old))
    rng.shuffle(original_core)
    rng.shuffle(original_root)
    rng.shuffle(suffix)
    order = original_core + original_root + suffix
    used = set()
    two = count_a = count_b = 0
    cut = None
    for ev in order:
        used.add(ev)
        nbr = state(n, used)
        for orig in old & used:
            if set(orig).isdisjoint(ev) and len((set(orig) | set(ev)) & exc) == 2:
                two += nbr[orig[0]].isdisjoint(nbr[orig[1]])
        count_a += set(ev) <= sides[0]
        count_b += set(ev) <= sides[1]
        if count_b == 2 and cut is None:
            cut = (nbr, count_a, count_b)
    adj, atime, btime = cut
    a, b = F(len(sides[0]), m), F(len(sides[1]), m)
    y = F(2, m)  # two inserted B edges at this cut
    sigma = F(atime + btime, m*m)
    deg = [F(sum(len(old_nbr[z] & part) for z in exc), k*m) for part in sides]
    d_a, d_b = deg
    d = a*b - F(len(original_cross), m*m)
    i_exc = F(sum(set(e) <= exc for e in old), k*k)
    missing = F(sum(len(sides[1] - adj[u]) for u in sides[0]), m*m)
    deficit_a = a - F(sum(len(adj[z] & sides[0]) for z in exc), k*m)
    err_b = sum(abs(F(len(adj[z] & sides[1]), m) - y) for z in exc) / k
    # Use the pointwise M directly, which strengthens X_D/y.
    err = (d_b + d_a*(y + err_b) + b*(2*missing/y + 2*a*err_b/y)
           + i_exc*(d+sigma) + (a*a+b*b)*deficit_a/(2*a))
    bound = (a*b-d)/2 + a*d_a - d_a*d_a/2 + err
    assert F(two, m*m*k*k) <= bound
    return two


def main():
    rng = random.Random(91041)
    profiles = [{(0, 6), (3, 6), (1, 7), (4, 7), (6, 7)},
                {(0, 6), (1, 7), (6, 7)}, {(0, 6), (0, 7), (1, 6), (1, 7)},
                {(6, 7)}, {(4, 6), (5, 7)}]
    scores = [chronological_gate(prof, rng) for prof in profiles for _ in range(48)]
    amin, amax, bmax, dmax = F('.432'), F('.433'), F('.568'), F('.1')
    # Error divided by delta, substituting sqrt(2U_B) <= delta^2/10.
    contributions = [F(1,20), amax*(1+dmax/10), bmax*(F(2,100)+2*amax/10),
                     (F(1,20)+dmax)/4, (amax**2+bmax**2)/(200*amin)]
    factor = sum(contributions)
    assert factor < F('.61')
    b0 = (1 + bmax) / 100  # B_0 / delta^2
    a0 = F(1, 40) + amax*dmax/100  # A_0 / delta
    db = F(1, 40) + bmax*dmax/100
    bad_gate = (db + amax*(1+b0*dmax) + bmax*(F(2,100)+2*amax*b0)
                + (F(1,20)+dmax)/4 + (amax**2+bmax**2)*a0/(2*amin))
    mixed_gate = db + F('4.3')*a0 + F('3.3')*b0*dmax
    assert bad_gate < F('.55') and mixed_gate < F('.15')
    print(json.dumps(dict(union_configurations=verify_union(), tested_orders=len(scores),
                          exact_bound_on_error_over_delta=str(factor),
                          bad_population_bound_over_delta=str(bad_gate),
                          mixed_bound_over_delta=str(mixed_gate)), indent=2))


if __name__ == "__main__":
    main()
