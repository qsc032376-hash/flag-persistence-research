"""Exhaust the finite sampling identities for n <= 5. Run with python3 -BS.

The edit, degree, and triple counts are stored in integer units. Fractions
normalize them at the point of comparison. These checks do not test the
large-n local reward theorem or prove the estimates for general n.
"""

from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import floor, prod


def partitions(vertices):
    """Insert the least vertex as a singleton or into each existing part."""
    if not vertices:
        yield ()
        return
    v, *rest = vertices
    for parts in partitions(rest):
        yield ((v,),) + parts
        for i, part in enumerate(parts):
            yield parts[:i] + ((v,) + part,) + parts[i + 1:]


@dataclass(frozen=True)
class Stats:
    degrees: tuple
    triples: tuple
    edits: int
    score: Q


def check_size(n):
    vertices = tuple(range(n))
    pairs = tuple(combinations(vertices, 2))
    triples = tuple(combinations(vertices, 3))
    # The rational enclosure from BIPARTITE_OPTIMUM.md determines k exactly.
    k = floor(n * Q(".4325840424700965"))
    assert k == floor(n * Q(".4325840424700966"))
    p = Q(k, n)
    gamma = Q(1, 2) - p
    assert gamma > Q(1, 15)

    def cut(side):
        return frozenset((u, v) for u, v in pairs if (u in side) != (v in side))

    targets = tuple(cut(side) for side in combinations(vertices, k))

    @lru_cache(None)
    def phi(x):
        f = min(abs(x - p), abs(x - (1 - p)))
        if p <= x <= 1 - p:
            value = (x * (1 - x) - p * (1 - p)) / gamma
            assert value == 2 * f - f**2 / gamma
        else:
            value = 2 * f
        assert f <= value <= 2 * f
        return value

    @lru_cache(None)
    def stats(graph):
        assert all(not graph.issuperset(combinations(t, 2)) for t in triples)
        one = tuple(t for t in triples if sum(e in graph for e in combinations(t, 2)) == 1)
        degrees = []
        for v in vertices:
            neighbors = {w for w in vertices if tuple(sorted((v, w))) in graph}
            assert len(graph ^ cut(neighbors)) == sum(v in t for t in one)
            degrees.append(len(neighbors))
        edits = min(len(graph ^ target) for target in targets)
        score = Q(3 * len(one), n**3) + sum(phi(Q(d, n)) for d in degrees) / n
        assert Q(edits, n**2) <= score <= Q(7 * edits, n**2)
        return Stats(tuple(degrees), one, edits, score)

    def check_conditionals(graph, parts, eta, samples):
        """Condition on part i having representative v. All other choices are uniform."""
        for i, part in enumerate(parts):
            for v in part:
                values = [stats(j).degrees[v] for reps, j in samples if reps[i] == v]
                count = len(values)
                assert count * len(part) == len(samples)
                x = Q(stats(graph).degrees[v], n)
                mean = Q(sum(values), count * n)
                var = Q(sum(y**2 for y in values), count * n**2) - mean**2
                omitted = sum(tuple(sorted((v, w))) in graph for w in part)
                assert x - mean == Q(omitted, n) <= eta
                # With a_j neighbors among s_j vertices the j-th contribution
                # to the variance of the degree count is a_j (s_j - a_j).
                var_count = 0
                for h, other in enumerate(parts):
                    if h != i:
                        a = sum(tuple(sorted((v, w))) in graph for w in other)
                        var_count += a * (len(other) - a)
                assert var == Q(var_count, n**2) <= eta / 4
                expected_phi = sum(phi(Q(y, n)) for y in values) / count
                assert abs(phi(x) - phi(mean)) <= 2 * abs(x - mean)
                assert phi(mean) <= expected_phi + var / gamma
                assert phi(x) <= expected_phi + 2 * eta + eta / (4 * gamma)

    def check_partition(graph, parts):
        sizes = tuple(map(len, parts))
        eta = Q(max(sizes), n)
        owner = {v: i for i, part in enumerate(parts) for v in part}
        internal = frozenset((v, w) for v, w in pairs if owner[v] == owner[w])
        original = stats(graph)
        distinct = sum(len({owner[v] for v in t}) == 3 for t in original.triples)
        assert 0 <= len(original.triples) - distinct <= eta * n**3 / 2
        samples = []
        for reps in product(*parts):
            expanded = frozenset((u, v) for u, v in pairs
                                 if tuple(sorted((reps[owner[u]], reps[owner[v]]))) in graph)
            samples.append((reps, expanded))
        count = len(samples)
        assert count == prod(sizes)
        assert sum(len(stats(j).triples) for _, j in samples) == count * distinct
        check_conditionals(graph, parts, eta, samples)
        expected_score = sum(stats(j).score for _, j in samples) / count
        expected_edit = Q(sum(stats(j).edits for _, j in samples), count * n**2)
        assert original.score <= expected_score + Q(29, 4) * eta
        assert Q(original.edits, n**2) <= 7 * expected_edit + 8 * eta

        aligned = 0
        for target in targets:
            if target & internal or len(graph ^ target) != original.edits:
                continue
            aligned += 1
            costs = {reps: len(j ^ target) for reps, j in samples}
            assert sum(costs.values()) == count * (original.edits - len(graph & internal))
            for reps, j in samples:
                assert stats(j).edits <= costs[reps]
                for i, part in enumerate(parts):
                    for v in part:
                        changed = reps[:i] + (v,) + reps[i + 1:]
                        assert abs(costs[reps] - costs[changed]) <= len(part) * n
            assert sum(Q(s, n)**2 for s in sizes) <= eta
        return count, aligned

    graphs = partition_count = choices = aligned_count = 0
    for bits in product((0, 1), repeat=len(pairs)):
        graph = frozenset(e for e, bit in zip(pairs, bits) if bit)
        if any(graph.issuperset(combinations(t, 2)) for t in triples):
            continue
        graphs += 1
        for parts in partitions(vertices):
            count, aligned = check_partition(graph, parts)
            partition_count += 1
            choices += count
            aligned_count += aligned
    return graphs, partition_count, choices, aligned_count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    print("n  labeled_graphs  graph_partitions  samples  aligned_minimizers")
    rows = []
    for size in range(1, 6):
        row = check_size(size)
        rows.append(row)
        print(size, *row)
    totals = tuple(map(sum, zip(*rows)))
    assert totals[:3] == (439, 20831, 77806)
    print("Total", *totals)
    print("Exact neighborhood, triple, conditional moment, phi and edit checks passed.")
    print("Aligned fixed-cut expectation and bounded differences passed.")
