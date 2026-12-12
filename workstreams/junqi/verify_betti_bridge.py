"""Finite checks for the Betti bridge. Run with python3 -BS verify_betti_bridge.py."""

from itertools import combinations, permutations, product

from verify_transfer import barcode, edges


def score(n, order, cut):
    """Return the free graph and designated score by a post-event live-edge sweep."""
    neighbors = [set() for _ in range(n)]
    live = set()
    free = set()
    total = 0
    for i, (u, v) in enumerate(order):
        common = neighbors[u] & neighbors[v]
        if not common:
            free.add((u, v))
        if i < cut:
            assert not common
            live.add((u, v))
        for w in common:
            live.discard(tuple(sorted((u, w))))
            live.discard(tuple(sorted((v, w))))
        neighbors[u].add(v)
        neighbors[v].add(u)
        total += len(live)
    return free, total


def betti(n, order, p):
    return sum(death - birth for birth, death in barcode(n, order, p))


def check_sorting(n, order):
    """Count every preceding triangle-creating insertion at each free cycle birth."""
    free, _ = score(n, order, 0)
    component = list(range(n))
    earlier_legal = 0
    cycle_inversions = 0
    for u, v in order:
        if (u, v) not in free:
            earlier_legal += 1
        elif component[u] == component[v]:
            cycle_inversions += earlier_legal
        else:
            a, b = component[u], component[v]
            component = [a if x == b else x for x in component]
    assert len(set(component)) == 1
    h = len(free)
    displaced = len(set(order[:h]) - free)
    lower = displaced * max(0, displaced - n + 1)
    sorted_order = sorted(order, key=lambda e: e not in free)
    assert score(n, sorted_order, h)[0] == free
    for p in (2, 3):
        gain = betti(n, sorted_order, p) - betti(n, order, p)
        assert gain >= cycle_inversions >= lower
    return free, displaced, cycle_inversions, lower


def clique_first():
    # K8 has a free star followed by 21 legal edges. The disjoint K5,5
    # contributes 16 cycle births, then one free bridge joins both components.
    order = list(edges(range(8)))
    order.extend((i, j) for i in range(8, 13) for j in range(13, 18))
    order.extend([(0, 8), (0, 13)])
    used = set(order)
    order.extend(e for e in edges(range(18)) if e not in used)
    free, displaced, inversions, lower = check_sorting(18, order)
    assert (len(free), displaced, inversions, lower) == (33, 21, 336, 84)
    print(f"K8 then disjoint K5,5 on 18 vertices: l={displaced}, "
          f"cycle inversions={inversions}, displacement bound={lower}.")


def early_triangle():
    # A 5+7 core with a spanning double star first, followed by its other crosses.
    a, b = range(5), range(5, 12)
    crosses = [(x, y) for x in a for y in b]
    tree = [(x, y) for x, y in crosses if x == 0 or y == 5]
    core = tree + [edge for edge in crosses if edge not in tree]
    core += list(combinations(b, 2)) + list(combinations(a, 2))
    prefix = tree + [(0, 12), (12, 13), (13, 14)]
    decorated = prefix + [(12, 14)] + core[len(tree):]
    used = set(decorated)
    decorated += [edge for edge in edges(range(15)) if edge not in used]
    free, displaced, inversions, lower = check_sorting(15, decorated)
    assert len(prefix) == 14 and decorated[14] not in free
    assert len(free) == len(crosses) + 3
    assert (displaced, inversions, lower) == (1, 24, 0)
    for p in (2, 3):
        assert betti(15, decorated, p) >= betti(12, core, p)
    print("Tree-first order: 14 initial tree edges, 38 free edges on 15 vertices, "
          "24 cycle inversions.")


def expand(sizes, order, h):
    """Replay the template with independent clone classes and auxiliary witnesses."""
    classes = []
    ordinary = 0
    for size in sizes:
        assert size >= 1
        classes.append(range(ordinary, ordinary + size))
        ordinary += size
    blocks = [[(x, y) for x in classes[i] for y in classes[j]] for i, j in order]
    pairs = [edge for block in blocks[:h] for edge in block]
    original_cut = len(pairs)
    supports = [(i,) for i in range(len(classes))] + list(order[h:])
    n = ordinary + len(supports)
    for helper, labels in enumerate(supports, ordinary):
        for label in labels:
            pairs.extend((x, helper) for x in classes[label])
    cutoff = len(pairs)
    pairs.extend(edge for block in blocks[h:] for edge in block)
    for group in classes:
        pairs.extend(combinations(group, 2))
    present = set(pairs)
    pairs.extend((x, w) for x in range(ordinary) for w in range(ordinary, n)
                 if (x, w) not in present)
    pairs.extend(combinations(range(ordinary, n), 2))
    assert len(pairs) == n * (n - 1) // 2 and set(pairs) == set(edges(range(n)))
    return n, pairs, original_cut, cutoff


def check_lift(sizes, order, h, check_betti):
    _, q = score(len(sizes), order, h)
    n, pairs, original_cut, cutoff = expand(sizes, order, h)
    free, value = score(n, pairs, cutoff)
    assert free == set(pairs[:cutoff])
    # Auxiliary credits must not hide a shortfall on the lifted originals.
    _, ordinary_value = score(n, pairs, original_cut)
    m = min(sizes)
    assert 2 * value >= 2 * ordinary_value >= 2 * q * m**4 - h * (m**4 - m**2)
    lower = value - len(pairs) * (n - 1)
    if check_betti:
        for p in (2, 3):
            assert betti(n, pairs, p) >= lower
    return n, value, lower


def unequal_clones():
    order = [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2), (1, 3)]
    n, value, lower = check_lift((5, 6, 5, 6), order, 4, True)
    assert n == 28 and lower > 0
    print(f"Unequal clones (5,6,5,6) on {n} vertices: Q={value}, "
          f"P >= Q - (n-1)N = {lower} over GF(2) and GF(3).")


def exhaustive():
    k = 4
    checked, normalizations = 0, 0
    prefixes = set()
    for order in permutations(edges(range(k))):
        free, _, _, _ = check_sorting(k, order)
        normalizations += 1
        for h in range(len(order) + 1):
            prefix = frozenset(order[:h])
            if not prefix <= free:
                break
            check_lift((2,) * k, order, h, prefix not in prefixes)
            prefixes.add(prefix)
            checked += 1
    assert (normalizations, checked, len(prefixes)) == (720, 2880, 41)
    print(f"Checked sorting and cycle inversions on {normalizations} four-label "
          "orders over GF(2) and GF(3).")
    print(f"Checked free graphs and original lifetimes for {checked} two-clone expansions.")
    print(f"Recomputed homology on one expansion per labeled prefix ({len(prefixes)}), both fields.")


def check_marked_lift(classes, order, h, birth, tags):
    """Check first-triangle times at the template coordinates, including tied events."""
    ordinary = sum(map(len, classes))
    pair_start = ordinary + len(classes)
    n = pair_start + len(order)
    neighbors = [set() for _ in range(n)]
    deaths = {}

    def insert(u, v, free, time=None):
        assert u < v and v not in neighbors[u]
        common = neighbors[u] & neighbors[v]
        assert (not common) == free
        if time is not None and common:
            # A suffix cross is triangular at birth. Record the first witness
            # of each older ordinary pair as well, even inside a tied burst.
            if v < ordinary:
                deaths[u, v] = (time, None)
            for w in common:
                if w < ordinary:
                    for x in (u, v):
                        if x < ordinary:
                            witness = v if x == u else u
                            deaths.setdefault(tuple(sorted((x, w))), (time, witness))
        neighbors[u].add(v)
        neighbors[v].add(u)

    for i, j in order[:h]:
        for x, y in product(classes[i], classes[j]):
            insert(x, y, True)
    for i, group in enumerate(classes):
        for x in group:
            insert(x, ordinary + i, True)
    for index, (i, j) in enumerate(order):
        for x in classes[i]:
            insert(x, pair_start + index, True)
        if index >= h:
            for y in classes[j]:
                insert(y, pair_start + index, True)

    # A death helper joins its second class before suffix blocks at the same time.
    events = [(tag, 0, index) for index, tag in enumerate(tags)]
    events += [(birth[order[index]], 1, index) for index in range(h, len(order))]
    for time, suffix, index in sorted(events):
        i, j = order[index]
        if suffix:
            for x, y in product(classes[i], classes[j]):
                insert(x, y, False, time)
        else:
            for y in classes[j]:
                insert(y, pair_start + index, False, time)
    for index, (i, j) in enumerate(order):
        expected = ((tags[index], pair_start + index) if index < h
                    else (birth[i, j], None))
        for x, y in product(classes[i], classes[j]):
            assert deaths[x, y] == expected

    for group in classes:
        for x, y in combinations(group, 2):
            insert(x, y, False)
    for x, y in combinations(range(n), 2):
        if y not in neighbors[x]:
            insert(x, y, False)
    assert all(len(row) == n - 1 for row in neighbors)


def marked_helpers():
    """Enumerate every integer tag between threshold zero and the first witness."""
    classes = ((0, 1), (2,), (3, 4), (5, 6, 7))
    labels = range(len(classes))
    checked = 0
    for order in permutations(edges(labels)):
        for h in range(len(order) + 1):
            for width in (1, 2):  # Strict times, then consecutive suffix pairs tied.
                birth = {edge: i - h if i < h else 1 + (i - h) // width
                         for i, edge in enumerate(order)}
                caps = [min(max(birth[tuple(sorted((i, w)))], birth[tuple(sorted((j, w)))])
                            for w in labels if w not in (i, j))
                        for i, j in order[:h]]
                if any(cap < 0 for cap in caps):
                    continue  # A triangle in the designated prefix.
                for tags in product(*(range(cap + 1) for cap in caps)):
                    check_marked_lift(classes, order, h, birth, tags)
                    checked += 1
    assert checked == 36576
    print(f"Checked {checked} marked lifts with clone sizes (2,1,2,3), "
          "strict and tied suffix times, and all admissible integer death tags.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    early_triangle()
    clique_first()
    unequal_clones()
    exhaustive()
    marked_helpers()
