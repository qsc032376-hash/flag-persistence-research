"""Exact finite checks. Run with Python 3.10+ from any working directory."""

import argparse
from functools import cache
from itertools import combinations, permutations
from fractions import Fraction
from math import comb


def capacity(p, s):
    a = min(p, s // 2)
    return a * (s - a)


def prefix_value(p, q):
    h = p * q
    n = p + q
    return comb(h + 1, 2) - (n - 1)*h + sum(capacity(p, s) for s in range(1, n))


def pooled_groups(size):
    if size == 1:
        return []
    k = max(1, 3*size // 4 - 1)
    mean = Fraction((k+1)*(3*size-2*k-4), 6)
    return [(mean, tuple(range(1, k+1)))] + [
        (i*(size-1-i), (i,)) for i in range(k+1, size)]


def optimal_blocks(p, q):
    groups = [(score, side, blocks) for side, size in enumerate((p, q))
              for score, blocks in pooled_groups(size)]
    # Stable descending sort keeps the order within either side at a tie.
    groups.sort(key=lambda group: group[0], reverse=True)
    return [(side, i) for _, side, blocks in groups for i in blocks]


def restricted(p, q):
    if not 1 <= p <= q:
        raise ValueError('expected 1 <= p <= q')
    remaining = [p-1, q-1]
    total = prefix_value(p, q)
    for side, length in optimal_blocks(p, q):
        remaining[side] -= 1
        total += length * remaining[0] * remaining[1]
    return total


def grid_suffix(p, q):
    def reduced_components(s):
        return [s-1] + [s-k for k in range(2, s+1) for _ in range(k-1)]
    row = [0]*(comb(q, 2)+1)
    for i, ca in enumerate(reduced_components(p)):
        for j, cb in enumerate(reduced_components(q)):
            if i or j:
                row[j] = max(row[j] if i else 0, row[j-1] if j else 0) + ca*cb
    return row[-1]


def components(vertices, graph):
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        todo = [unseen.pop()]
        while todo:
            v = todo.pop()
            neighbors = {w for w in unseen if tuple(sorted((v, w))) in graph}
            unseen -= neighbors
            todo.extend(neighbors)
    return count


def subset_prefix(p, q):
    edges = [(u, v) for u in range(p) for v in range(p, p+q)]
    best = [0]*(1 << len(edges))
    for mask in range(1, len(best)):
        bits = [j for j in range(len(edges)) if (mask >> j) & 1]
        graph = {edges[j] for j in bits}
        beta = len(bits) - p - q + components(range(p+q), graph)
        best[mask] = beta + max(best[mask ^ (1 << j)] for j in bits)
    return best[-1]


def optimal_order(p, q):
    parts = (list(range(p)), list(range(p, p+q)))
    prefix = []
    seen = [[], []]
    for i in range(q):
        for side in (0, 1):
            if i < len(parts[side]):
                v = parts[side][i]
                prefix.extend(tuple(sorted((v, w))) for w in seen[1-side])
                seen[side].append(v)
    suffix = [(parts[s][k], parts[s][i]) for s, i in optimal_blocks(p, q) for k in range(i)]
    return tuple(prefix + suffix)


def finite_checks():
    # Compare the scheduled orders with the transfer workstream's signed chain
    # matrices and positive-length barcodes; the optimization code is separate.
    from verify_transfer import trace
    partitions = 0
    for n in range(2, 33):
        for p in range(1, n//2 + 1):
            q = n-p
            total = restricted(p, q)
            prefix = prefix_value(p, q)
            pair_sum = sum(max(a, b)*len(left)*len(right)
                           for a, left in pooled_groups(p) for b, right in pooled_groups(q))
            assert total == prefix + pair_sum == prefix + grid_suffix(p, q)
            partitions += 1
    print(f'edge-grid suffix comparisons: {partitions} splits through n=32')
    prefix_cases = [(p, q) for p in range(1, 5) for q in range(p, 8) if p*q <= 15]
    for p, q in prefix_cases:
        assert subset_prefix(p, q) == prefix_value(p, q)
    print(f'labeled subset prefix comparisons: {len(prefix_cases)} splits, pq <= 15')
    runs = 0
    for n in range(2, 13):
        for p in range(1, n//2 + 1):
            q = n-p
            for field in (2, 3):
                profile, _ = trace(n, optimal_order(p, q), p*q, field)
                assert sum(profile) == restricted(p, q)
                runs += 1
    print(f'signed-matrix and barcode checks: {runs} split/field pairs through n=12')
    print('n=12 by smaller side:', [restricted(p, 12-p) for p in range(1, 7)])


def rooted_states(size):
    """Quotient labeled masks by permutations fixing vertex zero."""
    pairs = list(combinations(range(size), 2))
    index = {e: j for j, e in enumerate(pairs)}
    permutations_of_edges = []
    for perm in permutations(range(1, size)):
        vertex = (0,) + perm
        permutations_of_edges.append([1 << index[tuple(sorted((vertex[u], vertex[v])))]
                                      for u, v in pairs])
    orbit = {}
    representatives = []
    for mask in range(1 << len(pairs)):
        if mask in orbit:
            continue
        representatives.append(mask)
        selected = [i for i in range(len(pairs)) if mask & (1 << i)]
        for action in permutations_of_edges:
            orbit[sum(action[i] for i in selected)] = mask
    representatives.sort(key=int.bit_count, reverse=True)
    ids = {m: i for i, m in enumerate(representatives)}
    states = []
    for mask in representatives:
        graph = {e for i, e in enumerate(pairs) if mask & (1 << i)}
        moves = sorted({ids[orbit[mask | (1 << j)]] for j, e in enumerate(pairs)
                        if e not in graph})
        dim = components(range(size), graph)-1
        deleted = components(range(1, size), graph)-1
        isolated = all(u != 0 for u, v in graph)
        # Inclusion after deleting vertex zero misses exactly its component if isolated.
        kernel = deleted - (dim - int(isolated))
        states.append((dim, deleted, kernel, moves))
    return states, ids[0]


def one_hole_suffix(size):
    states, empty = rooted_states(size)
    count = len(states)
    full = [[0]*count for _ in states]
    hole = [[0]*count for _ in states]
    for i, (a, aa, ka, moves_a) in enumerate(states):
        for j, (b, bb, kb, moves_b) in enumerate(states):
            join_beta = a*b
            hole_beta = aa*b + a*bb - aa*bb + ka*kb
            best_full, best_hole = 0, 0
            for target in moves_a:
                best_full = max(best_full, full[target][j])
                best_hole = max(best_hole, hole[target][j])
            for target in moves_b:
                best_full = max(best_full, full[i][target])
                best_hole = max(best_hole, hole[i][target])
            full[i][j] = join_beta + best_full
            hole[i][j] = hole_beta + max(best_hole, full[i][j])
    return count, hole[empty][empty]


def one_hole():
    count, suffix = one_hole_suffix(6)
    # Through 35 edges the colex order minus its last cross edge attains the optimum.
    prefix35 = prefix_value(6, 6) - 25
    result = prefix35 - 24 + suffix
    print(f'K(6,6) minus an edge: rooted types={count}, '
          f'inclusive suffix={suffix}, exact total={result}')
    return result


@cache
def component_costs(x, y):
    """Missing edges across components, sorted by decreasing component count."""
    costs = set()
    def extend(left, right, aa, bb, ab, last, count):
        if left + right == 0:
            costs.add((count, comb(x, 2)-aa, comb(y, 2)-bb, x*y-ab))
            return
        for i in range(left+1):
            for j in range(right+1):
                if i+j and (i,j) >= last:
                    extend(left-i, right-j, aa+comb(i, 2), bb+comb(j, 2),
                           ab+i*j, (i,j), count+1)
    extend(x, y, 0, 0, 0, (0, 0), 0)
    return sorted(costs, reverse=True)


@cache
def link_bound(x, y, missing_a, missing_b, missing_cross):
    for c, aa, bb, ab in component_costs(x, y):
        if aa <= missing_a and bb <= missing_b and ab <= missing_cross:
            return max(0, c-1)
    raise ValueError('negative missing-edge budget')


@cache
def anchored(a, b, i, j, k):
    """Upper bound with an apex of maximum degree a, and b nonneighbors."""
    if b == 0:
        return 0
    maxima = [0, 0, 0]
    for x in range(max(0, k-a*(b-1)), min(k, a)+1):
        for y in range(max(0, j-comb(b-1, 2)), min(j, b-1)+1):
            if x+y > a:
                continue
            choices = [b*x >= k, b*y >= 2*j, b*(x+y) >= k+2*j]
            if not any(choices):
                continue
            if 2*i+k-x > a*(a-1) or 2*(j-y)+k-x > (b-1)*a:
                continue
            link = link_bound(x, y, comb(a, 2)-i, comb(b-1, 2)-(j-y),
                              a*(b-1)-(k-x))
            candidate = link + anchored(a, b-1, i, j-y, k-x)
            for t, allowed in enumerate(choices):
                if allowed:
                    maxima[t] = max(maxima[t], candidate)
    return min(maxima)


def layer_upper(n, m):
    upper = 0
    for a in range((2*m+n-1)//n, n):
        b = n-1-a
        for i in range(comb(a, 2)+1):
            for j in range(comb(b, 2)+1):
                k = m-a-i-j
                if not 0 <= k <= a*b:
                    continue
                if 2*i+k <= a*(a-1) and 2*j+k <= b*a:
                    upper = max(upper, anchored(a, b, i, j, k))
    return upper


def small_unrestricted_checks():
    from verify_transfer import state
    pairs = tuple(combinations(range(5), 2))
    for mask in range(1 << len(pairs)):
        graph = frozenset(e for j, e in enumerate(pairs) if mask & (1 << j))
        for field in (2, 3):
            assert state(5, graph, field).beta <= layer_upper(5, len(graph))
    initial = frozenset((u, v) for u in range(3) for v in range(3, 6) if (u, v) != (0, 3))
    extra = sorted(set(combinations(range(6), 2)) - initial)
    _, suffix = one_hole_suffix(3)
    for field in (2, 3):
        @cache
        def best(mask):
            graph = initial.union(e for j, e in enumerate(extra) if mask & (1 << j))
            children = (mask | (1 << j) for j in range(len(extra)) if not mask & (1 << j))
            return state(6, graph, field).beta + max((best(child) for child in children), default=0)
        assert best(0) == suffix
        best.cache_clear()
    print('upper bounds checked on 1024 labeled five-vertex graphs; '
          'one-hole DP checked on K(3,3) minus an edge over GF(2), GF(3)')


def twelve_checks():
    small_unrestricted_checks()
    hole = one_hole()
    upper = [0] + [m - next(s for s in range(2, 13) if s*s//4 >= m) + 1
                    for m in range(1, 37)]
    upper.extend(layer_upper(12, m) for m in range(37, 67))
    print('unrestricted layer upper bounds at m=37..66:', upper[37:])
    by_h = []
    for h in range(11, 35):
        cap = h-11
        if h > 31:
            # The first triangle-creating edge is internal to a prefix bipartition.
            cap -= min(max(0, p-(p*(12-p)-h)-1) for p in range(1, 7) if p*(12-p) >= h)
        by_h.append(sum(upper[:h+1]) + sum(min(cap, u) for u in upper[h+1:]))
    print(f'normal prefix h<=27: upper={max(by_h[:17])}; '
          f'28<=h<=34: upper={max(by_h[17:])}')
    print('upper bounds for h=28..34:', by_h[17:])
    print(f'h>=35: upper={max(hole, restricted(5, 7), restricted(6, 6))}')
    # A coordinatewise maximum over two actual paths is already too loose.
    from verify_transfer import trace
    paths = [trace(12, optimal_order(p, 12-p), p*(12-p), 2)[0] for p in (5, 6)]
    print('sum of stagewise maxima of two attainable profiles:', sum(map(max, zip(*paths))))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('check', nargs='?', choices=('finite', 'twelve', 'all'), default='all')
    choice = parser.parse_args().check
    if choice in ('all', 'finite'):
        finite_checks()
    if choice in ('all', 'twelve'):
        twelve_checks()
