"""Exact checks of the finite-clock lemmas in SYMMETRIZATION.md (Python 3)."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
import json
import random


def pair(i, j):
    return (i, j) if i <= j else (j, i)


def cutoffs(n, births):
    return {
        (x, y): min(max(births[pair(x, z)], births[pair(y, z)]) for z in range(n)) - 1
        for (x, y), t in births.items() if t == 0
    }


def feasible(n, births, tags):
    return all(max(births[pair(x, z)], births[pair(y, z)]) > s
               for (x, y), s in tags.items() for z in range(n))


def score(k, weights, births, tags):
    """Return four times the normalized score and the ordered live profile."""
    mass = {edge: weights[x] * weights[y] * (1 if x == y else 2)
            for edge in births for x, y in [edge]}
    live = [sum(mass[e] for e, s in tags.items() if s >= t) for t in range(k + 1)]
    slots = [sum(mass[e] for e, t in births.items() if t == b) for b in range(k + 1)]
    return live[0] ** 2 * F(1, 2) + sum(l * e for l, e in zip(live[1:], slots[1:])), live


def retime(n, births, tags, independent):
    new = births.copy()
    for x, y in combinations_with_replacement(independent, 2):
        new[x, y] = 1 + max([0] + [tags[pair(u, z)]
            for u, v in [(x, y), (y, x)] for z in range(n)
            if pair(u, z) in tags and births[pair(v, z)] <= tags[pair(u, z)]])
    return new


def live_neighbors(n, x, tags, t):
    return {z for z in range(n) if tags.get(pair(x, z), -1) >= t}


def null_vector(rows):
    """Return one nonzero vector in the rational nullspace, if possible."""
    a = [list(map(F, row)) for row in rows]
    width = len(a[0])
    pivots = []
    for j in range(width):
        i = len(pivots)
        pivot = next((p for p in range(i, len(a)) if a[p][j]), None)
        if pivot is None:
            continue
        a[i], a[pivot] = a[pivot], a[i]
        scale = a[i][j]
        a[i] = [x / scale for x in a[i]]
        for p in range(len(a)):
            if p != i:
                scale = a[p][j]
                a[p] = [x - scale * y for x, y in zip(a[p], a[i])]
        pivots.append(j)
    free = next((j for j in range(width) if j not in pivots), None)
    if free is None:
        return None
    v = [F(0)] * width
    v[free] = F(1)
    for i, j in enumerate(pivots):
        v[j] = -a[i][free]
    assert all(sum(x * y for x, y in zip(row, v)) == 0 for row in rows)
    return v


def global_compress(k, initial, births, tags, delta, counts):
    """Construct the global compression and check its promised invariants."""
    n = len(initial)
    shortened = dict.fromkeys(tags, 0)
    for j in range(1, k):
        active = set(range(n))
        edges = {e for e, s in tags.items() if s >= j}
        while active:
            x = next((v for v in sorted(active)
                      if sum(initial[z] for z in active if pair(v, z) in edges) < delta), None)
            if x is None:
                break
            active.remove(x)
        # A separate exhaustive maximality check for these small graphs.
        for mask in range(1 << n):
            group = {v for v in range(n) if mask & (1 << v)}
            if any(sum(initial[z] for z in group if pair(v, z) in edges) < delta
                   for v in group):
                continue
            assert group <= active
        lost = sum(2 * initial[x] * initial[y] for x, y in edges if {x, y} - active)
        assert lost <= 2 * delta
        for e in edges:
            if set(e) <= active:
                assert shortened[e] == j - 1
                shortened[e] = j
    weights = list(initial)
    current = births.copy()
    prior, _ = score(k, weights, current, tags)
    value, frozen = score(k, weights, current, shortened)
    assert feasible(n, current, shortened) and prior - value <= 2 * delta
    retire = [1 + max([0] + [s for e, s in shortened.items() if x in e]) for x in range(n)]
    witness = [live_neighbors(n, x, shortened, retire[x] - 1) if retire[x] > 1 else set()
               for x in range(n)]
    assert all(sum(initial[z] for z in witness[x]) >= delta
               for x in range(n) if retire[x] > 1)
    for z in [*range(n), None]:
        while True:
            if z is None:
                retired = [x for x in range(n) if weights[x] and retire[x] == 1]
                group = next((g for g in combinations(retired, 3)
                              if all(e not in tags for e in combinations(g, 2))), ())
            else:
                group = tuple(x for x in range(n) if weights[x] and z in witness[x])
                if len(group) <= k + 1:
                    break
            if not group:
                break
            assert all(e not in tags for e in combinations(group, 2))
            current = retime(n, current, shortened, group)
            assert feasible(n, current, shortened)
            assert all(current[x, y] == max(retire[x], retire[y])
                       for x, y in combinations_with_replacement(group, 2))
            rows = [[1] * len(group)]
            rows.extend([sum(weights[v] for v in live_neighbors(n, x, shortened, j))
                         for x in group] for j in range(k))
            v = null_vector(rows)
            assert v is not None
            options = []
            for sign in (-1, 1):
                step = min(-weights[x] / (sign * d)
                           for x, d in zip(group, v) if sign * d < 0)
                altered = weights.copy()
                for x, d in zip(group, v):
                    altered[x] += sign * step * d
                candidate, profile = score(k, altered, current, shortened)
                assert min(altered) == 0 and profile == frozen
                options.append((candidate, altered))
            new_value, weights = max(options)
            assert new_value >= value
            value = new_value
            counts["global_inactive_eliminations" if z is None else "global_witness_eliminations"] += 1
    positive = [x for x in range(n) if weights[x]]
    for z in range(n):
        assert sum(z in witness[x] for x in positive) <= k + 1
    assert sum(retire[x] == 1 for x in positive) <= 5
    if delta > 0:
        assert sum(retire[x] > 1 for x in positive) <= (k + 1) // delta
    counts["global_core_schedules"] += 1
    return weights, current, shortened


def exact_sparsify(k, weights, births, tags, counts):
    """Remove ghost types and rerun until the current positive support is stable."""
    while True:
        old_score, old_profile = score(k, weights, births, tags)
        new, schedule, tags = global_compress(k, weights, births, tags, F(0), counts)
        positive = [i for i, w in enumerate(new) if w]
        new_score, new_profile = score(k, new, schedule, tags)
        assert new_score >= old_score and old_profile == new_profile
        if len(positive) == len(weights):
            n = len(weights)
            upper = [live_neighbors(n, i, tags, k - 1) for i in range(n)]
            assert k == 1 or max(map(len, upper)) <= k + 1
            assert sum(not live_neighbors(n, i, tags, 1) for i in range(n)) <= 5
            return
        weights = [new[i] for i in positive]
        remap = {old: idx for idx, old in enumerate(positive)}
        births = {(remap[x], remap[y]): t for (x, y), t in schedule.items()
                  if x in remap and y in remap}
        tags = {(remap[x], remap[y]): t for (x, y), t in tags.items()
                if x in remap and y in remap}


def check_case(k, weights, births, tags, counts):
    n = len(weights)
    assert feasible(n, births, tags)
    original, _ = score(k, weights, births, tags)
    counts["schedules"] += 1
    global_compress(k, weights, births, tags, F(1, 4), counts)
    for size in range(2, n + 1):
        for independent in combinations(range(n), size):
            if any(e in tags for e in combinations(independent, 2)):
                continue
            counts["independent_sets"] += 1
            mass = sum(weights[x] for x in independent)
            internal = list(combinations_with_replacement(independent, 2))
            new = retime(n, births, tags, independent)
            updated, _ = score(k, weights, new, tags)
            assert updated >= original and feasible(n, new, tags)
            delayed = births | dict.fromkeys(internal, k)
            for e in internal:
                first = next(t for t in range(1, k + 1) if feasible(n, delayed | {e: t}, tags))
                assert first == new[e]
                counts["earliest_births"] += 1

            delta = F(1, 4)
            shortened = tags.copy()
            for x in independent:
                for j in range(1, k):
                    neighbors = live_neighbors(n, x, tags, j)
                    if sum(weights[z] for z in neighbors) < delta:
                        for z in neighbors:
                            shortened[pair(x, z)] = j - 1
                        break
            truncated, _ = score(k, weights, births, shortened)
            assert 0 <= original - truncated <= 2 * mass * delta
            new = retime(n, births, shortened, independent)
            value, live = score(k, weights, new, shortened)
            assert value >= truncated and feasible(n, new, shortened)
            retire = {x: 1 + max([0] + [s for e, s in shortened.items() if x in e])
                      for x in independent}
            assert all(new[x, x] == retire[x] for x in independent)
            for j in range(1, k):
                for x in independent:
                    if retire[x] > j:
                        assert sum(weights[z] for z in live_neighbors(n, x, shortened, j)) >= delta
            for x, y in combinations(independent, 2):
                theta = new[x, y]
                assert theta <= max(retire[x], retire[y])
                if theta < max(retire[x], retire[y]):
                    assert live_neighbors(n, x, shortened, theta).isdisjoint(
                        live_neighbors(n, y, shortened, theta))
                    counts["bad_pairs"] += 1

            for m in range(2, size + 1):
                for good in combinations(independent, m):
                    if any(live[new[x, y]] != min(live[retire[x]], live[retire[y]])
                           for x, y in combinations(good, 2)):
                        continue
                    rows = [[1] * m]
                    rows.extend([[sum(weights[z] for z in live_neighbors(n, x, shortened, j))
                                  for x in good] for j in range(k)])
                    v = null_vector(rows)
                    if v is None:
                        continue
                    endpoints = []
                    for sign in (1, -1):
                        step = min(-weights[x] / (sign * d)
                                   for x, d in zip(good, v) if sign * d < 0)
                        altered = list(weights)
                        for x, d in zip(good, v):
                            altered[x] += sign * step * d
                        assert min(altered) == 0 and sum(altered) == 1
                        end_score, end_live = score(k, altered, new, shortened)
                        assert end_live == live
                        endpoints.append(end_score)
                    assert max(endpoints) >= value
                    counts["convex_eliminations"] += 1


def schedules(n, exhaustive, rng):
    """Enumerate all triangle-free labeled originals, including the empty graph."""
    pairs = list(combinations_with_replacement(range(n), 2))
    edges = list(combinations(range(n), 2))
    for selector in product((False, True), repeat=len(edges)):
        originals = {e for e, use in zip(edges, selector) if use}
        if any(all(e in originals for e in combinations(vertices, 2))
               for vertices in combinations(range(n), 3)):
            continue
        missing = [e for e in pairs if e not in originals]
        k = 2 if exhaustive else 3
        orders = (product(range(1, k + 1), repeat=len(missing)) if exhaustive else
                  ([rng.randint(1, k) for _ in missing] for _ in range(4)))
        for times in orders:
            birth = dict.fromkeys(originals, 0) | dict(zip(missing, times))
            tags = cutoffs(n, birth)
            if not exhaustive:
                tags = {e: rng.randint(0, s) for e, s in sorted(tags.items())}
            yield k, birth, tags


def five_type_example(counts):
    n, k = 5, 2
    birth = dict.fromkeys(combinations_with_replacement(range(n), 2), 2)
    tags = {(i, i + 1): 1 for i in range(4)}
    birth.update(dict.fromkeys(tags, 0))
    birth[1, 4] = 1
    weights = [F(1, 5)] * 5
    check_case(k, weights, birth, tags, counts)
    before, _ = score(k, weights, birth, tags)
    after, _ = score(k, [F(0), *weights[1:4], F(2, 5)], birth, tags)
    assert (before / 4, after / 4) == (F(12, 625), F(16, 625))
    return [str(before / 4), str(after / 4)]


def main():
    counts = dict(schedules=0, independent_sets=0, earliest_births=0, bad_pairs=0,
                  convex_eliminations=0, global_core_schedules=0,
                  global_inactive_eliminations=0, global_witness_eliminations=0)
    exact = dict(global_core_schedules=0, global_inactive_eliminations=0,
                 global_witness_eliminations=0)
    rng = random.Random(2211589)
    for n, exhaustive in [(3, True), (4, False)]:
        weights = ([F(1, 3)] * 3 if exhaustive else
                   [F(i + 1, 10) for i in range(4)])
        for k, birth, tags in schedules(n, exhaustive, rng):
            check_case(k, weights, birth, tags, counts)
            exact_sparsify(k, weights, birth, tags, exact)
    # In this star all six leaves share a last witness, exercising global cloning.
    k_star = 2
    star = dict.fromkeys(combinations_with_replacement(range(7), 2), k_star)
    star_tags = {(0, i): 1 for i in range(1, 7)}
    star.update(dict.fromkeys(star_tags, 0))
    global_compress(k_star, [F(2, 5)] + [F(1, 10)] * 6, star, star_tags, F(1, 4), counts)
    exact_sparsify(k_star, [F(2, 5)] + [F(1, 10)] * 6, star, star_tags, exact)
    example = five_type_example(counts)
    print(json.dumps(dict(checked=counts, exact_sparsification=exact, five_type_scores=example), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
