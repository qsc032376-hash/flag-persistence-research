"""Exhaustive finite verification of the isolated-star synchronization formula."""

from collections import Counter
from functools import cache
from itertools import combinations


def pairs(n):
    return tuple(combinations(range(n), 2))


def bits(mask):
    while mask:
        least = mask & -mask
        yield least
        mask ^= least


def unrestricted(n, original):
    """Ordinary subset DP. Test all triangles in the updated full graph."""
    edges = pairs(n)
    edge_index = {edge: 1 << i for i, edge in enumerate(edges)}
    original_bits = sum(edge_index[e] for e in original)
    full = (1 << len(edges)) - 1
    triangles = [
        tuple(
            edge_index[tuple(sorted((u, w)))] | edge_index[tuple(sorted((v, w)))]
            for w in range(n) if w not in (u, v)
        )
        for u, v in original
    ]

    @cache
    def best(graph):
        if graph == full:
            return 0
        return max(value(graph | bit) + best(graph | bit) for bit in bits(full ^ graph))

    @cache
    def value(graph):
        return sum(all(graph & killers != killers for killers in row) for row in triangles)

    h = len(original)
    return h * (h + 1) // 2 + best(original_bits)


def synchronized(m, k, original):
    """Formula (1), using a single distinguished star and core adjacency rows."""
    edges = pairs(m)
    edgebits = [1 << j for j in range(len(edges))]
    vertexbits = [(1 << u) | (1 << v) for u, v in edges]
    core_full = (1 << len(edges)) - 1
    vertices_full = (1 << m) - 1
    prefix = sum(b for b, edge in zip(edgebits, edges) if edge in original)
    original_indices = [i for i, edge in enumerate(edges) if edge in original]

    @cache
    def live_before_star(graph):
        rows = [0] * m
        for bit, (u, v) in zip(edgebits, edges):
            if graph & bit:
                rows[u] |= 1 << v
                rows[v] |= 1 << u
        return tuple(vertexbits[i] for i in original_indices if not (rows[edges[i][0]] & rows[edges[i][1]]))

    @cache
    def live(graph, star):
        return sum(endpoints & star != endpoints for endpoints in live_before_star(graph))

    @cache
    def best(graph, star):
        if graph == core_full and star == vertices_full:
            return 0
        choices = [live(graph | e, star) + best(graph | e, star) for e in bits(core_full ^ graph)]
        choices.extend(k * live(graph, star | v) + best(graph, star | v) for v in bits(vertices_full ^ star))
        return max(choices)

    h = len(original)
    return h * (h + 1) // 2 + k * (k - 1) // 2 * h + best(prefix, 0)


def main():
    counts = Counter()
    for m in range(1, 5):
        edges = pairs(m)
        for mask in range(1 << len(edges)):
            original = frozenset(edge for i, edge in enumerate(edges) if mask & (1 << i))
            if any(all(pair in original for pair in combinations(tri, 2))
                   for tri in combinations(range(m), 3)):
                continue
            for k in (1, 2):
                exact = unrestricted(m + k, original)
                proposed = synchronized(m, k, original)
                if exact != proposed:
                    raise AssertionError((m, k, sorted(original), exact, proposed))
                counts[m, k] += 1
    print("Unrestricted full-graph DP agrees with synchronized single-star DP")
    for (m, k), count in sorted(counts.items()):
        print(f"core {m}, isolates {k}: {count} labelled triangle-free core graphs")
    print(f"Total exact comparisons: {sum(counts.values())}")


if __name__ == "__main__":
    main()
