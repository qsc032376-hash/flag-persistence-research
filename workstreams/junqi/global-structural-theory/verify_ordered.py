"""Exact checks for original death ranks, scalar prices, and a nearest-cut witness."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import json
from math import comb
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from certify_constant import coefficient_bounds, coefficients, horner_bounds


def nearest_witness():
    e = Q(1, 1000)
    p, q = Q(1, 2) - e, Q(1, 2) + e
    ratio = p / q
    lower, _ = horner_bounds(coefficient_bounds(coefficients(100)), ratio**2)
    f_lower = (ratio**2 / 2 + ratio / 6 + ratio**5 * lower) / (1 + ratio)**4
    excess = f_lower - e**2 - Q(1051, 24576)
    assert excess > Q(1, 41000)
    return {"epsilon": str(e), "excess_floor_in_units_of_1e-10": int(excess * 10**10)}


def triples(n):
    edges = list(combinations(range(n), 2))
    return edges, [tuple(edges.index(edge) for edge in combinations(t, 2))
                   for t in combinations(range(n), 3)]


def finite_clock():
    edges, triangles = triples(4)
    n_checked = 0
    for perm in permutations(range(len(edges))):
        birth = [perm.index(i) for i in range(len(edges))]
        death = [min(max(birth[j] for j in t) for t in triangles if i in t)
                 for i in range(len(edges))]
        for h in range(1, len(edges)):
            orig = perm[:h]
            if any(all(i in orig for i in t) for t in triangles):
                break
            order = sorted(orig, key=lambda i: (death[i], i))
            rank = {i: j for j, i in enumerate(order, 1)}
            cost = {f: sum(death[i] <= birth[f] for i in orig) for f in perm[h:]}
            for t in triangles:
                threshold = max(cost[i] for i in t if i not in orig)
                assert all(rank[i] <= threshold for i in t if i in orig)
            suffix_credits = sum(death[i] > birth[f] for i in orig for f in perm[h:])
            assert suffix_credits == sum(h - s for s in cost.values())
            n_checked += 1
    return n_checked


def legal(*colors):
    # -j denotes O_j, nonnegative i denotes N_i.
    originals = [-c for c in colors if c < 0]
    return not originals or max(originals) <= max((c for c in colors if c >= 0), default=-1)


def columns(m, k, track_defect=False):
    """All distinct columns for the disjoint-pair LP (3), exchanging labels."""
    edges, triangles = triples(k)
    pairs = list(combinations(range(len(edges)), 2))
    disjoint = [(a, b) for a, b in pairs if set(edges[a]).isdisjoint(edges[b])]
    triangle_partners = []
    if track_defect:
        if k < 6:
            raise ValueError("disjoint triple moments require six vertices")
        vertex_sets = list(map(set, combinations(range(k), 3)))
        triangle_partners = [(a, b) for a, b in combinations(range(len(triangles)), 2)
                             if vertex_sets[a].isdisjoint(vertex_sets[b])]
    colors = range(-m, m + 1)
    assigned = [0] * len(edges)
    completed = [[t for t in triangles if max(t) == i] for i in range(len(edges))]

    def visit(i):
        if i == len(edges):
            counts = Counter(assigned)
            match = Counter()
            for a, b in disjoint:
                ca, cb = assigned[a], assigned[b]
                match[ca, cb] += 1
                match[cb, ca] += 1
            col = (tuple(counts[c] for c in colors),
                   tuple(match[orig, c] for orig in range(-m, 0) for c in colors))
            if track_defect:
                one = [sum(assigned[e] < 0 for e in t) == 1 for t in triangles]
                # Ordered disjoint triples, after first forgetting vertex order within a triple.
                both = 2 * sum(one[a] and one[b] for a, b in triangle_partners)
                col += (sum(one), both)
            yield col
            return
        for c in colors:
            assigned[i] = c
            if all(legal(*(assigned[j] for j in t)) for t in completed[i]):
                yield from visit(i + 1)

    return Counter(visit(0))


def lp_system(m, k, tau, states, one_edge_frequency=None):
    """Integer coefficients except for the exact objective. Columns are scaled counts."""
    edges = comb(k, 2)
    partners = comb(k - 2, 2)
    freq = tau / m
    rows_rhs = [Q(1)] + [edges * freq] * m + [Q(0)] * (m * (2*m + 1))
    coeffs, objectives = [], []
    if one_edge_frequency is not None:
        triples_count = comb(k, 3)
        rows_rhs += [triples_count * one_edge_frequency,
                     triples_count * comb(k - 3, 3) * one_edge_frequency**2]
    for column in states:
        hist, matches = column[:2]
        rows = [1, *hist[:m]]
        rows += [Q(count) - partners * freq * hist[i % len(hist)]
                 for i, count in enumerate(matches)]
        suffix = sum((m-i) * hist[m + i] for i in range(m + 1))
        obj = tau**2 / 8 + freq * suffix / (4 * edges)
        if one_edge_frequency is not None:
            rows.extend(column[2:])
        coeffs.append(rows)
        objectives.append(obj)
    return coeffs, rows_rhs, objectives


def palette_checks():
    m, k = 2, 4
    states = columns(m, k)
    price_tests = 0
    for (hist, _matches) in states:
        # Equipartite four-type blow-up with N_m on loops.
        for a1, a2 in product((-3, 0, 2, 5), repeat=2):
            for b0, b1, b2 in ((2, 0, -1), (0, -1, -3), (-1, -1, -1)):
                charge = 2 * sum(x*y for x,y in zip(hist, (a2,a1,b0,b1,b2))) + k*b2
                assert 2 * charge <= k*k * max(2*b0, a1+b1, a2+b2)
                price_tests += 1
    return {"k": k, "m": m, "legal_labeled_colorings": sum(states.values()),
            "distinct_LP_columns": len(states), "scalar_price_checks": price_tests}


def certificate(m, k, tau, dual):
    states = columns(m, k)
    coeffs, rhs, objectives = lp_system(m, k, tau, states)
    assert len(dual) == len(rhs)
    assert all(sum(y*a for y,a in zip(dual, row)) >= value
               for row, value in zip(coeffs, objectives))
    return {"bins": m, "vertices": k, "original_density": str(tau),
            "legal_labeled_colorings": sum(states.values()), "LP_columns": len(states),
            "dual_upper": str(sum(y*b for y,b in zip(dual, rhs))),
            "dual": list(map(str, dual))}


if __name__ == "__main__":
    record = {"finite_clock_checks": finite_clock(), "nearest_cut": nearest_witness(),
              "palette": palette_checks()}
    path = Path(__file__).resolve().with_name("ordered_lp_dual.json")
    data = json.loads(path.read_text())
    record["LP"] = certificate(data["bins"], data["vertices"], Q(data["original_density"]),
                               list(map(Q, data["dual"])))
    assert record["LP"] == data
    print(json.dumps(record, indent=2))
