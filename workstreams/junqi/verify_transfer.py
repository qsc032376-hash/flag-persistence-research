"""Independent exact checks for TRANSFER.md. Run with Python 3.10+ and no packages."""

import argparse
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial, prod


def edges(vertices):
    return tuple(combinations(sorted(vertices), 2))


def rank(columns, p):
    """Column echelon form over the prime field, with normalized leading entries."""
    basis = {}
    for column in columns:
        vector = [x % p for x in column]
        for row, coefficient in enumerate(vector):
            if not coefficient:
                continue
            if row not in basis:
                inverse = pow(coefficient, -1, p)
                basis[row] = [x * inverse % p for x in vector]
                break
            pivot = basis[row]
            for j in range(row, len(vector)):
                vector[j] = (vector[j] - coefficient * pivot[j]) % p
    return len(basis)


@dataclass(frozen=True)
class State:
    beta: int
    components: int
    live: frozenset
    triangles: tuple
    edge_list: tuple
    boundaries: tuple
    rank2: int


@lru_cache(maxsize=4096)
def state(n, graph, p):
    edge_list = tuple(sorted(graph))
    position = {e: i for i, e in enumerate(edge_list)}
    incidence = []
    for u, v in edge_list:
        column = [0] * n
        column[u], column[v] = -1, 1
        incidence.append(column)
    live = set(graph)
    triangles = []
    boundaries = []
    for u, v, w in combinations(range(n), 3):
        sides = ((u, v), (u, w), (v, w))
        if all(e in graph for e in sides):
            column = [0] * len(graph)
            for e, sign in zip(sides, (1, -1, 1)):
                column[position[e]] = sign
            boundaries.append(tuple(column))
            triangles.append((u, v, w))
            live.difference_update(sides)
    rank1, rank2 = rank(incidence, p), rank(boundaries, p)
    return State(len(graph) - rank1 - rank2, n - rank1, frozenset(live),
                 tuple(triangles), edge_list, tuple(boundaries), rank2)


def barcode(n, order, p):
    """Reduce triangle columns in filtration order using highest edge-time pivots."""
    times = {edge: i for i, edge in enumerate(order, 1)}
    columns = []
    for u, v, w in combinations(range(n), 3):
        boundary = {times[u, v]: 1, times[u, w]: -1, times[v, w]: 1}
        columns.append((max(boundary), boundary))
    pivots = {}
    bars = []
    for death, column in sorted(columns, key=lambda entry: entry[0]):
        while column:
            birth = max(column)
            coefficient = column[birth] % p
            if birth not in pivots:
                inverse = pow(coefficient, -1, p)
                pivots[birth] = {j: x * inverse % p for j, x in column.items()}
                if birth < death:
                    bars.append((birth, death))
                break
            for j, x in pivots[birth].items():
                value = (column.get(j, 0) - coefficient * x) % p
                if value:
                    column[j] = value
                else:
                    column.pop(j, None)
    return bars


def trace(n, order, h, p):
    """Return post-insertion Betti numbers and live-prefix counts. Check both identities."""
    assert len(order) == n * (n - 1) // 2
    assert set(order) == set(edges(range(n))) and 0 <= h <= len(order)
    prefix = frozenset(order[:h])
    initial = state(n, prefix, p)
    assert not initial.triangles
    bars = barcode(n, order, p)
    previous_old, previous_late = initial.beta, 0
    present = set()
    profile, rewards = [], []
    for i, e in enumerate(order, 1):
        present.add(e)
        g = state(n, frozenset(present), p)
        assert g.beta == sum(birth <= i < death for birth, death in bars)
        live = prefix & g.live
        rest = state(n, frozenset(present - live), p)
        assert g.beta == len(live) + rest.beta - rest.components + g.components
        if i >= h:
            rows = [j for j, edge in enumerate(g.edge_list) if edge not in prefix]
            projected = rank(([col[j] for j in rows] for col in g.boundaries), p)
            old = initial.beta - g.rank2 + projected
            late = g.beta - old
            assert old == sum(birth <= h and i < death for birth, death in bars)
            assert 0 <= old <= initial.beta and late >= 0
            assert late == i - h + g.components - initial.components - projected
            assert old <= previous_old
            if i > h and e not in g.live:
                assert late <= previous_late
            previous_old, previous_late = old, late
        profile.append(g.beta)
        rewards.append(len(live))
    return profile, rewards


def all_suffixes(n, prefix):
    complete = edges(range(n))
    remaining = tuple(e for e in complete if e not in prefix)
    values = set()
    count = 0
    for suffix in permutations(remaining):
        order = prefix + suffix
        result = [trace(n, order, len(prefix), p) for p in (2, 3)]
        assert result[0] == result[1]
        profile, rewards = result[0]
        values.add((sum(profile), sum(rewards)))
        count += 1
    assert count == factorial(len(remaining))
    return count, values


def small():
    complete = edges(range(4))
    graphs, count = 0, 0
    for h in range(len(complete) + 1):
        for prefix in combinations(complete, h):
            if state(4, frozenset(prefix), 2).triangles:
                continue
            graphs += 1
            runs, _ = all_suffixes(4, prefix)
            count += runs
    print(f'n=4: {graphs} triangle-free labeled prefixes, {count} suffix orders')
    examples = [
        (4, 'empty', ()),
        (4, 'P4', ((0, 1), (1, 2), (2, 3))),
        (4, 'C4', ((0, 1), (1, 2), (2, 3), (0, 3))),
        (5, 'P5', ((0, 1), (1, 2), (2, 3), (3, 4))),
        (5, 'C5', ((0, 1), (1, 2), (2, 3), (3, 4), (0, 4))),
        (6, 'K(2,4)', tuple((u, v) for u in range(2) for v in range(2, 6))),
    ]
    for n, name, prefix in examples:
        count, values = all_suffixes(n, prefix)
        best_p, best_q = map(max, zip(*values))
        best_p_at_q = max(p for p, q in values if q == best_q)
        print(f'{name:7} n={n} orders={count} distinct(P,Q)={len(values)} '
              f'maxP={best_p} maxQ={best_q} maxP_at_maxQ={best_p_at_q}')


def twelve():
    # Vertex labels here are one less than the labels in the paper audit.
    shared = tuple((u, v) for v in range(1, 11) for u in range(v) if (u + v) % 2)
    evens, odds = tuple(range(0, 11, 2)), tuple(range(1, 11, 2))
    cases = [
        ('balanced', evens, odds + (11,), evens, (6, 6, 4, 4, 5, 5)),
        ('unbalanced', odds, evens + (11,), odds, (15, 6, 6, 4)),
    ]
    for name, a, b, neighbors, blocks in cases:
        prefix = shared + tuple((u, 11) for u in neighbors)
        stacks = [iter(sorted(edges(side), key=lambda e: e[::-1])) for side in (b, a)]
        suffix = tuple(next(stacks[j % 2]) for j, count in enumerate(blocks)
                       for _ in range(count))
        order = prefix + suffix
        result = [trace(12, order, len(prefix), p) for p in (2, 3)]
        assert result[0] == result[1]
        profile, rewards = result[0]
        pieces = (sum(profile[:35]), profile[35], sum(profile[36:]))
        print(f'{name}: stages 1..35,36,37..66={pieces}, P={sum(profile)}, Q={sum(rewards)}')
        print(f'  positive-length bars={len(barcode(12, order, 2))}')
        assert sum(profile) == (519 if name == 'balanced' else 520)


def has_witness(edge, candidates, graph):
    u, v = edge
    return any(tuple(sorted((u, w))) in graph and tuple(sorted((v, w))) in graph
               for w in candidates)


def partition_test():
    """Exhaust the representatives of four parts; test the weighted pair count locally."""
    parts = ((0, 1), (2, 3), (4,), (5,))
    labels = {v: i for i, part in enumerate(parts) for v in part}
    prefix = tuple((u, v) for u in range(4) for v in (4, 5))
    # Different external neighborhoods can develop inside the same prefix class.
    suffix = ((0, 1), (2, 3), (0, 2), (4, 5), (1, 3), (1, 2), (0, 3))
    order = prefix + suffix
    prefix = set(prefix)
    all_reps = list(product(*parts))
    weighted_total = 0
    for reps in all_reps:
        rep_order = [e for e in order if set(e) <= set(reps)]
        seen = set()
        for f in rep_order:
            seen.add(f)
            for e in prefix & seen:
                if set(e) & set(f):
                    continue
                if not has_witness(e, reps, seen):
                    weighted_total += prod(len(parts[labels[v]]) for v in (*e, *f))
    conditioned_total = 0
    seen = set()
    for f in order:
        seen.add(f)
        c, d = (labels[v] for v in f)
        if c == d:
            continue
        for reps in all_reps:
            if not set(f) <= set(reps):
                continue
            outside = {e for e in seen if set(e).isdisjoint(reps)}
            unwitnessed = {e for e in outside if not has_witness(e, reps, seen)}
            for p in (2, 3):
                g = state(6, frozenset(seen), p)
                assert g.rank2 >= len(outside) - len(prefix & unwitnessed)
            for e in prefix & seen:
                if len({labels[v] for v in (*e, *f)}) != 4:
                    continue
                new_reps = list(reps)
                for v in e:
                    new_reps[labels[v]] = v
                survives = not has_witness(e, new_reps, seen)
                if e in unwitnessed:
                    assert survives
                if survives:
                    conditioned_total += len(parts[c]) * len(parts[d])
    assert weighted_total == conditioned_total
    print(f'four-part test: {len(all_reps)} representatives, '
          f'weighted total={weighted_total}, conditioned total={conditioned_total}')


def field_check():
    # Faces of the six-vertex triangulation of RP^2. The face comparability
    # graph has the barycentric subdivision as its flag complex.
    facets = ('123', '124', '135', '146', '156', '236', '245', '256', '345', '346')
    faces = sorted({frozenset(face) for facet in facets for size in (1, 2, 3)
                    for face in combinations(facet, size)}, key=lambda f: (len(f), sorted(f)))
    graph = frozenset((u, v) for u, v in edges(range(len(faces))) if faces[u] < faces[v])
    values = tuple(state(len(faces), graph, p).beta for p in (2, 3))
    print(f'face comparability graph: vertices={len(faces)}, edges={len(graph)}, '
          f'Betti over GF(2),GF(3)={values}')
    assert values == (1, 0)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('check', choices=('all', 'small', 'twelve', 'partition', 'field'),
                        default='all', nargs='?')
    choice = parser.parse_args().check
    for name, check in [('small', small), ('twelve', twelve), ('partition', partition_test),
                        ('field', field_check)]:
        if choice in ('all', name):
            check()
