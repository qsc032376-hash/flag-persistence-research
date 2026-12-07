"""Exact integer box certificate for balanced clone multiplicities of the two witnesses.

NumPy supplies bounded int64 array operations. No floating point or LP solver is used.
"""
import argparse
import json
from fractions import Fraction
from itertools import combinations_with_replacement, product
from pathlib import Path

import numpy as np

GRID = 36
TIME = 24
SCALE = 2000
PREFIX = {(0, 2), (0, 3), (1, 2), (1, 4)}
SELECTED = (2, 3, 4)


def sampled_states(weights):
    pairs = list(combinations_with_replacement(range(5), 2))
    missing = [edge for edge in pairs if edge not in PREFIX]
    rows = [{} for _ in range(8)]
    for mask in range(1 << len(missing)):
        graph = PREFIX | {e for k, e in enumerate(missing) if mask >> k & 1}
        live = 0
        for a, b in PREFIX:
            if all(tuple(sorted((a, z))) not in graph or tuple(sorted((b, z))) not in graph
                   for z in range(5)):
                live += weights[a]*weights[b]
        slots = sum(weights[a]*weights[b]*(1 if a == b else 2)
                    for a, b in graph-PREFIX if a != b or a not in SELECTED)
        tag = sum(1 << i for i, z in enumerate(SELECTED) if (z, z) in graph)
        rows[tag][slots] = max(live, rows[tag].get(slots, -1))
    return rows


def prices_for(rows):
    prices = {Fraction(p) for p in (0, 1, 2, 4, 10)} | {Fraction(1, 2)}
    for row in rows:
        hull = []
        for x, y in sorted(row.items()):
            while len(hull) >= 2:
                (u, v), (a, b) = hull[-2:]
                if (y-b)*(a-u) < (b-v)*(x-a):
                    break
                hull.pop()
            hull.append((x, y))
        for (u, v), (a, b) in zip(hull, hull[1:]):
            prices.add(Fraction(v-b, a-u))
    assert min(prices) == 0
    return sorted(prices)


def integral_bound(weights):
    rows = sampled_states(weights)
    prices = prices_for(rows)
    h = sum(weights[a]*weights[b] for a, b in PREFIX)
    coordinates = np.indices((GRID+1,)*3, dtype=np.int64)
    masses = [np.prod([coordinates[i] if tag >> i & 1 else GRID-coordinates[i]
                       for i in range(3)], axis=0) for tag in range(8)]
    assert np.all(sum(masses) == GRID**3)
    loop_mass = GRID*sum((weights[z]*coordinates[i])**2 for i, z in enumerate(SELECTED))
    box_bounds = []
    for price in prices:
        a, b = price.numerator, price.denominator
        costs = [max(b*y + a*x for x, y in row.items()) for row in rows]
        denom = b*GRID**3
        max_num = (max(costs)+a*sum(w*w for w in weights))*GRID**3
        assert max_num*SCALE+denom < 2**63  # bounds every nonnegative array summand and sum
        numerator = a*loop_mass + sum(c*m for c, m in zip(costs, masses))
        rounded = (SCALE*numerator+denom-1)//denom
        corners = [rounded[i:i+GRID, j:j+GRID, k:k+GRID] for i,j,k in product(range(2), repeat=3)]
        box_bounds.append(np.maximum.reduce(corners).reshape(-1))
    base = np.array(box_bounds)
    cells = (sum(weights)**2-2*h)*TIME // 2
    total = 0
    for j in range(cells):
        reductions = np.array([2*j*p.numerator*SCALE//(TIME*p.denominator) for p in prices])
        best_at_left = (base-reductions[:, None]).min(axis=0).max()
        total += int(best_at_left)
    upper = Fraction(h*h, 2) + Fraction(total, TIME*SCALE)
    d = 14-h
    target = Fraction(98) + Fraction(343, 3) - Fraction(d*d, 2)
    # The full biclique order has an explicit finite-size correction.
    margin = target - upper
    assert margin > 0
    threshold = 49 // margin + 1
    assert margin*threshold > 49
    return {"class_sizes": weights, "upper": str(upper), "target_lower": str(target),
            "leading_margin": str(margin), "valid_from": threshold,
            "prices": [str(x) for x in prices]}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = {code: integral_bound(weights) for code, weights in
            (("H???FaM", [1, 1, 1, 3, 3]), ("H???FbM", [1, 1, 2, 2, 3]))}
    if args.check:
        assert data == json.loads(Path(__file__).with_name("sc_e_blowups.json").read_text())
    print(json.dumps(data, indent=2, sort_keys=True))
