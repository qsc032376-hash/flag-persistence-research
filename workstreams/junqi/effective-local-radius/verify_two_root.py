"""Exact small-graph replay of the physical-cut two-root inequality."""

from fractions import Fraction
from itertools import combinations
from functools import lru_cache


def verify(a_vertices, b_vertices, root_count):
    core_count = a_vertices + b_vertices
    vertex_count = core_count + root_count
    edges = list(combinations(range(vertex_count), 2))
    bit_index = {edge: i for i, edge in enumerate(edges)}
    end_state = (1 << len(edges)) - 1

    def part(i):
        if i < a_vertices:
            return 'A'
        return 'B' if i < core_count else 'E'

    kinds = [''.join(sorted((part(u), part(v)))) for u, v in edges]
    tri_pairs = []
    for u, v in edges:
        tri_pairs.append(tuple(
            (1 << bit_index[tuple(sorted((u, w)))]) |
            (1 << bit_index[tuple(sorted((v, w)))])
            for w in range(vertex_count) if w not in (u, v)
        ))
    # eligible[o] contains events disjoint from the designated pair o
    # for which the two pairs use two ordinary and two exceptional vertices.
    eligible = [sum(1 << j for j, (u, v) in enumerate(edges)
                    if u not in edge and v not in edge and
                    sum(k >= core_count for k in (*edge, u, v)) == 2)
                for edge in edges]
    survivors = [sum(1 << i for i in range(len(edges))
                     if state >> i & 1 and all(state & trig != trig for trig in tri_pairs[i]))
                 for state in range(end_state+1)]
    masks = {kind: sum(1 << i for i, label in enumerate(kinds) if label == kind)
             for kind in ('AB', 'AA', 'BB', 'AE', 'BE', 'EE')}
    internal_core = masks['AA'] | masks['BB']
    a = Fraction(a_vertices, core_count)
    b = 1-a
    duration = Fraction(internal_core.bit_count(), core_count**2)
    edge_units = core_count*root_count
    prefixes = cases = 0

    for prefix in range(end_state+1):
        if prefix & internal_core or survivors[prefix] != prefix:
            continue
        prefixes += 1
        original_area = sum((eligible[i] & prefix).bit_count()
                            for i in range(len(edges)) if prefix >> i & 1)//2
        da = Fraction((prefix & masks['AE']).bit_count(), edge_units)
        db = Fraction((prefix & masks['BE']).bit_count(), edge_units)
        benchmark = a/2 - (a-da)**2/2

        @lru_cache(None)
        def forward(state):
            if state == prefix:
                return original_area
            return max(forward(state ^ (1 << i)) +
                       (eligible[i] & prefix & survivors[state]).bit_count()
                       for i in range(len(edges)) if state >> i & 1 and not prefix >> i & 1)

        @lru_cache(None)
        def backward(state):
            if state == end_state:
                return 0
            return max(backward(state | (1 << i)) +
                       (eligible[i] & prefix & survivors[state | (1 << i)]).bit_count()
                       for i in range(len(edges)) if not state >> i & 1)

        missing = end_state ^ prefix
        added = missing
        while True:
            state = prefix | added
            cb = Fraction((state & masks['BE']).bit_count(), edge_units)
            ma = a-Fraction((state & masks['AE']).bit_count(), edge_units)
            la = Fraction((prefix & survivors[state] & masks['AE']).bit_count(), edge_units)
            clock = Fraction((state & internal_core).bit_count(), core_count**2)
            rhs = (benchmark+db+da*cb+(b-cb)*la+clock/2+
                   (duration-clock)*min(Fraction(1, 2), ma/a))
            lhs = Fraction(forward(state)+backward(state), edge_units**2)
            if lhs > rhs:
                raise ArithmeticError((prefix, state, lhs, rhs))
            cases += 1
            if not added:
                break
            added = (added-1) & missing
        forward.cache_clear()
        backward.cache_clear()
    return prefixes, cases


def check_cutoff_constants():
    a_low, a_high = Fraction('.432'), Fraction('.433')
    b_high = 1-a_low
    max_duration = (a_high**2+b_high**2)/2
    if 3*(1+a_high)/2+max_duration/a_low >= 3:
        raise ArithmeticError('coefficient of early radius')
    if (1+a_high)*b_high+a_high*b_high+max_duration >= 2:
        raise ArithmeticError('coefficient of bad root mass')
    ten = Fraction(10)
    if 2*ten**7*ten**-10 > Fraction(1, 4)**3:
        raise ArithmeticError('ideal B timing gate')
    if 2*ten**5*ten**-6 > Fraction(1, 2):
        raise ArithmeticError('ideal A timing gate')
    cap, early_radius = ten**-54, ten**-120
    rho = cap/2
    theta = min(ten**-10*rho**3, ten**-10*rho*early_radius**3,
                ten**-6*early_radius**2)
    if theta != ten**-10*rho*early_radius**3:
        raise ArithmeticError('sample tolerance branch')
    sample_radius = cap/3*(early_radius*theta/300)**24
    if sample_radius <= ten**-13200:
        raise ArithmeticError('sample actual-edit radius')


if __name__ == '__main__':
    check_cutoff_constants()
    print('rational two-root gates passed, including sample actual edit 10^-13200')
    for p, q, k in ((1, 1, 2), (1, 2, 2), (2, 1, 2), (1, 1, 3)):
        n, cuts = verify(p, q, k)
        print(f'ordinary sides ({p},{q}), roots {k}: {n} prefixes, {cuts} optimal-through-cut checks')
    print('all exact two-root receipts passed')
