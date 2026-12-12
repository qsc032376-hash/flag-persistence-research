"""Finite cut moment checks. Run with python3 -BS verify_cut_moments.py.

All quantities below are integer counts. The side proportions are a/n and b/n,
the edge density is e/n**2, and the defect is one_edge/n**3. The checks cover
the empty graph and every nontrivial cut up to exchange of the two sides.
"""

from itertools import combinations


def triangle_free_graphs(n):
    """Enumerate every labeled simple graph, rejecting the first closed triangle."""
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        neighbors = [0] * n
        for k, (u, v) in enumerate(pairs):
            if mask & (1 << k):
                if neighbors[u] & neighbors[v]:
                    break
                neighbors[u] |= 1 << v
                neighbors[v] |= 1 << u
        else:
            yield neighbors, mask.bit_count()


def check_graph(neighbors, e):
    n = len(neighbors)
    degrees = [row.bit_count() for row in neighbors]
    q = sum(d * d for d in degrees)
    # Count induced triples independently of the triangle-free moment identity.
    one_edge = sum(
        ((neighbors[u] >> v) & 1) + ((neighbors[u] >> w) & 1)
        + ((neighbors[v] >> w) & 1) == 1
        for u, v, w in combinations(range(n), 3)
    )
    assert one_edge == n * e - q
    variance = n * q - 4 * e**2  # n**4 times Var(degree/n)

    # Vertex n-1 stays in B. Positive masks choose all possible nonempty A.
    cuts = 0
    for mask in range(1, 1 << (n - 1)):
        left = [u for u in range(n) if mask & (1 << u)]
        right = [u for u in range(n) if not mask & (1 << u)]
        a, b = len(left), len(right)
        rows = [(neighbors[u] & ~mask).bit_count() for u in left]
        cols = [(neighbors[v] & mask).bit_count() for v in right]
        c = sum(rows)
        assert c == sum(cols)
        ia = sum((neighbors[u] & mask).bit_count() for u in left) // 2
        ib = sum((neighbors[v] & ~mask).bit_count() for v in right) // 2
        assert e == c + ia + ib

        # Degree sums e +/- (ia-ib) determine the between-side variance.
        # Check both exact Jensen and its consequence using total internal edges.
        delta = (b - a) * e + n * (ia - ib)
        assert a * b * variance >= delta**2
        assert a * b * variance >= max(0, abs(b - a) * e - n * (ia + ib))**2
        # The Jensen tangents at opposite-side proportions give a linear bound.
        assert one_edge <= n * (a * b - e) - 2 * (b - a) * (ia - ib)

        # For a uniform cross pair, the variance of the row mean plus the
        # variance of the column mean is at most p(1-p), where p=c/(ab).
        # Clear denominators by multiplying by a**2 * b**2.
        row_sq = sum(d * d for d in rows)
        col_sq = sum(d * d for d in cols)
        assert a * row_sq + b * col_sq - c**2 <= a * b * c
        cross_defect = sum(d * (b - d) for d in rows)
        cross_defect += sum(d * (a - d) for d in cols)
        assert cross_defect == n * c - row_sq - col_sq
        assert a * b * cross_defect >= min(a, b) * c * (a * b - c)

        # Restoring internal edges reduces the cross-edge slack by the sum of
        # cross degree times internal degree. The ends of an internal edge
        # have disjoint opposite-side neighborhoods, bounding this penalty.
        penalty = sum(d * (degrees[u] - d) for u, d in zip(left, rows))
        penalty += sum(d * (degrees[v] - d) for v, d in zip(right, cols))
        assert penalty <= b * ia + a * ib
        assert one_edge >= cross_defect - penalty
        assert (one_edge + max(a, b) * (ia + ib)) * a * b >= min(a, b) * c * (a * b - c)
        cuts += 1
    return cuts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    total_graphs = total_cuts = 0
    for n, expected in enumerate((2, 7, 41, 388, 5789), start=2):
        graphs = cuts = 0
        for neighbors, e in triangle_free_graphs(n):
            cuts += check_graph(neighbors, e)
            graphs += 1
        assert graphs == expected
        assert cuts == graphs * ((1 << (n - 1)) - 1)
        print(f"n={n}  labeled triangle-free graphs={graphs}  nontrivial cuts={cuts}")
        total_graphs += graphs
        total_cuts += cuts
    assert (total_graphs, total_cuts) == (6227, 185589)
    print(f"Two-sided Jensen and cross present-missing variance checks passed "
          f"on {total_graphs} graphs and {total_cuts} cuts modulo exchange.")
