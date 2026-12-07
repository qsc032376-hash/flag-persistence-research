"""Independent finite certificates for the max-cut SC-E audit (standard library)."""
import argparse
import json
from functools import lru_cache
from itertools import combinations, permutations
from math import comb
from pathlib import Path

WITNESSES = ("H???FaM", "H???FbM")


def decode_graph6(code):
    n = ord(code[0]) - 63
    assert 0 < n < 63 and len(code) == 1 + (comb(n, 2) + 5) // 6
    payload = "".join(f"{ord(c)-63:06b}" for c in code[1:])
    pairs = [(i, j) for j in range(n) for i in range(j)]
    return n, [e for bit, e in zip(payload, pairs) if bit == "1"]


def replay(n, original, order):
    assert len(order) == comb(n, 2) and set(order) == set(combinations(range(n), 2))
    assert set(order[:len(original)]) == set(original)
    adj = [0] * n
    present = set()
    lives = []
    for u, v in order:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
        present.add((u, v))
        lives.append(sum(e in present and not adj[e[0]] & adj[e[1]] for e in original))
    return lives


def solve(n, original):
    missing = sorted(set(combinations(range(n), 2)) - set(original))
    bit = {e: 1 << i for i, e in enumerate(missing)}
    singles, doubles = [], []
    for u, v in original:
        forced = 0
        both = []
        for w in range(n):
            if w in (u, v):
                continue
            a, b = [bit.get(tuple(sorted((z, w))), 0) for z in (u, v)]
            assert a or b  # triangle-free prefix
            if a and b:
                both.append((a, b))
            else:
                forced |= a | b
        singles.append(forced)
        doubles.append(both)

    def predecessors(e, available):
        start = available & ~singles[e]
        choices = [start]
        for a, b in doubles[e]:
            if start & a and start & b:
                choices = [s ^ deletion for s in choices for deletion in (a, b)]
        return choices

    @lru_cache(None)
    def value(unused, available):
        best = 0
        remaining = unused.bit_count()
        if remaining and available:
            for e in range(len(original)):
                flag = 1 << e
                if unused & flag:
                    for s in predecessors(e, available):
                        count = s.bit_count()
                        if remaining * count > best:
                            best = max(best, count + value(unused ^ flag, s))
        return best

    unused, available = (1 << len(original)) - 1, (1 << len(missing)) - 1
    result = comb(len(original)+1, 2) + value(unused, available)
    layers = []
    while unused:
        target = value(unused, available)
        e, s = next((e, s) for e in range(len(original)) if unused >> e & 1
                    for s in predecessors(e, available)
                    if s.bit_count() + value(unused ^ (1 << e), s) == target)
        layers.append(available ^ s)
        available, unused = s, unused ^ (1 << e)
    layers.append(available)
    order = list(original)
    for mask in reversed(layers):
        order.extend(f for i, f in enumerate(missing) if mask >> i & 1)
    lives = replay(n, original, order)
    assert sum(lives) == result
    value.cache_clear()
    return result, order, lives


@lru_cache(None)
def biclique(p, q):
    """Best interleaving of clique growth; i means i blocks completed."""
    previous = None
    for i in range(p):
        row = [0] * q
        for j in range(q):
            live = (p-i-int(i>0)) * (q-j-int(j>0))
            row[j] = max(previous[j] + i*live if i else 0,
                         row[j-1] + j*live if j else 0)
        previous = row
    return comb(p*q+1, 2) + previous[-1]


def cut_stats(n, edges):
    rows = []
    for mask in range(1, (1 << n)-1, 2):  # choose the side containing vertex zero
        p = mask.bit_count()
        cross = sum(((mask >> i) ^ (mask >> j)) & 1 for i, j in edges)
        defect = p*(n-p)-len(edges)
        cap = biclique(p, n-p) - defect*(defect+1)//2
        rows.append((cross, cap, mask))
    cross = max(c for c, _, _ in rows)
    optimal = [(v, m) for c, v, m in rows if c == cross]
    return max(v for v, _ in optimal), [m for _, m in optimal]


def witnesses():
    results = {}
    for code in WITNESSES:
        n, edges = decode_graph6(code)
        score, order, lives = solve(n, edges)
        cap, cuts = cut_stats(n, edges)
        assert len(cuts) == 1
        left = [i for i in range(n) if cuts[0] >> i & 1]
        right = sorted(set(range(n)) - set(left))
        graph = set(edges)
        holes = {(u, v) for u in left for v in right if tuple(sorted((u, v))) not in graph}
        assert holes and all(any((u, v) not in holes for u in a for v in b)
                             for a in combinations(left, 2) for b in combinations(right, 2))
        assert score == cap + 1
        results[code] = dict(edges=edges, parts=[left, right], D=len(holes), score=score,
                             sc_e_ceiling=cap, order=order, live_counts=lives)
    return results


def small_construction():
    # X, C are on the small side, B and Y on the large side. Omit X by Y.
    x, c, b, y = range(3), [3], range(4, 16), range(16, 19)
    h = [(u, v) for u in [*x, *c] for v in [*b, *y] if u not in x or v not in y]
    def clique(group):
        return [(u, v) for j, v in enumerate(group) for u in group[:j]]
    order = h + clique(y) + [(v, w) for v in b for w in y] + clique(c) + clique(b)
    used = set(order)
    order += [edge for edge in combinations(range(19), 2) if edge not in used]
    live = replay(19, h, order)
    restricted = [biclique(p, 19-p) for p in range(1, 10)]
    ceiling = restricted[3] - comb(10, 2)
    assert sum(live) == 3625 > ceiling == 3609
    assert 3*sum(live) > 2*max(restricted) == 10584
    return dict(class_sizes=[3, 12, 1, 3], edges=len(h), D=9, score=sum(live),
                split_scores=restricted, sc_e_ceiling=ceiling, order=order, live_counts=live)


def exhaustive_four_vertices():
    pairs = list(combinations(range(4), 2))
    count = 0
    for mask in range(1 << len(pairs)):
        h = [e for i, e in enumerate(pairs) if mask >> i & 1]
        if any(all(e in h for e in combinations(v, 2)) for v in combinations(range(4), 3)):
            continue
        suffix = [e for e in pairs if e not in h]
        brute = max(sum(replay(4, h, h+list(order))) for order in permutations(suffix))
        assert solve(4, h)[0] == brute
        count += 1
    return count


def test_normal_construction():
    # A nontrivial connector block, several private vertices and both core sides.
    left, centers, common, other, right = [0, 1, 2], [3, 4, 5, 6], [7, 8], [9, 10], [11, 12]
    groups = [left, centers, common, other, right]
    original = {tuple(sorted((a, b))) for group, following in zip(groups, groups[1:])
                for a in group for b in following}
    n = sum(map(len, groups))
    graph = set(original)
    core_original = {(a, b) for a in left for b in centers}
    core = set(core_original)
    def witnesses(e, present):
        a, b = e
        return any(tuple(sorted((a, z))) in present and tuple(sorted((b, z))) in present
                   for z in range(n) if z not in e)
    def legal(e):
        assert e not in graph and witnesses(e, graph)
        graph.add(e)
    legal((centers[0], other[0]))
    for a in left:
        legal((a, other[0]))
    fills = [(a, b) for a in left for b in right]
    def clique(group):
        return [tuple(sorted((a, b))) for j, b in enumerate(group) for a in group[:j]]
    slots = fills + clique(right+centers) + clique(left)
    for e in slots:
        legal(e)
        core.add(e)
        assert all(witnesses(f, graph) == witnesses(f, core) for f in core_original
                   if centers[0] not in f)
    all_pairs = set(combinations(range(n), 2))
    while graph != all_pairs:
        legal(next(e for e in sorted(all_pairs-graph) if witnesses(e, graph)))
    return len(slots)


def inspect_table(path):
    """Audit cut arithmetic on an optional supplied table; its Q* column is input."""
    seen, connected, bad = set(), 0, []
    for line in path.read_text().splitlines():
        code, n_text, m_text, score_text = line.split()
        n, edges = decode_graph6(code)
        assert n == int(n_text) == 9 and len(edges) == int(m_text)
        assert code not in seen
        seen.add(code)
        vertices = {0}
        for _ in range(n-1):
            for u, v in edges:
                if u in vertices or v in vertices:
                    vertices.update((u, v))
        if len(vertices) < n:
            continue
        connected += 1
        score = int(score_text)
        assert score >= 0
        ceiling, _ = cut_stats(n, edges)
        if score > ceiling:
            bad.append((code, score, ceiling))
    return dict(table_rows=len(seen), connected=connected, exceptions=sorted(bad))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--score-table", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    if args.score_table:
        print(json.dumps(inspect_table(args.score_table), indent=2))
        return
    finite = dict(nine=witnesses(), split_scores_9=[biclique(p, 9-p) for p in range(1, 5)],
                  nineteen=small_construction(), four_vertex_prefix_checks=exhaustive_four_vertices(),
                  normal_construction_core_slots=test_normal_construction())
    output = json.dumps(finite, indent=2, sort_keys=True) + "\n"
    if args.check:
        assert json.loads(output) == json.loads(Path(__file__).with_name("sc_e_finite.json").read_text())
    print(output, end="")


if __name__ == "__main__":
    main()
