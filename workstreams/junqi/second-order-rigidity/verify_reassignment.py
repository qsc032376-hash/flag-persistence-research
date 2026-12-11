"""Test the finite reassignment inequalities on every labeled triangle-free graph up to six vertices."""

from itertools import combinations


def triangle_free_graphs(n):
    edges = list(combinations(range(n), 2))
    neighbors = [0] * n

    def extend(start):
        yield neighbors
        for i in range(start, len(edges)):
            u, v = edges[i]
            if neighbors[u] & neighbors[v]:
                continue
            neighbors[u] ^= 1 << v
            neighbors[v] ^= 1 << u
            yield from extend(i + 1)
            neighbors[u] ^= 1 << v
            neighbors[v] ^= 1 << u

    yield from extend(0)


def check_cut(neighbors, a, universe):
    b = universe ^ a
    a_size, b_size = a.bit_count(), b.bit_count()
    missing = a_size * b_size - sum(
        (row & b).bit_count() for i, row in enumerate(neighbors) if a & (1 << i)
    )
    new_a = 0
    max_minority = 0
    for i, row in enumerate(neighbors):
        p, q = (row & a).bit_count(), (row & b).bit_count()
        assert p * q <= missing
        max_minority = max(max_minority, min(p, q))
        if q > p or (p == q and a & (1 << i)):
            new_a |= 1 << i
    moved = (new_a ^ a).bit_count()
    min_degree = min(row.bit_count() for row in neighbors)
    assert min_degree * max_minority <= 2 * missing
    assert moved * (min(a_size, b_size) - max_minority) <= 2 * missing
    new_missing = 0
    for i, row in enumerate(neighbors):
        opposite = universe ^ new_a if new_a & (1 << i) else new_a
        cross_degree = (row & opposite).bit_count()
        assert cross_degree >= row.bit_count() - max_minority - moved
        if new_a & (1 << i):
            new_missing += opposite.bit_count() - cross_degree
    assert new_missing <= missing + moved * len(neighbors)


if __name__ == "__main__":
    for n in range(2, 7):
        graphs = cuts = 0
        universe = (1 << n) - 1
        for neighbors in triangle_free_graphs(n):
            graphs += 1
            # Include one representative of each complementary pair of nonempty cuts.
            for a in range(1, universe, 2):
                check_cut(neighbors, a, universe)
                cuts += 1
        print(f"n={n}  triangle_free_graphs={graphs}  cuts_checked={cuts}")
