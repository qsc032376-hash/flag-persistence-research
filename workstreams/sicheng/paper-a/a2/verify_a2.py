"""Exact consistency checks for A2.7. Run with python3 -BS verify_a2.py."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb
from random import Random


def edge(i, j):
    return min(i, j), max(i, j)


def replay(n, order, h):
    """Count survivors after each insertion, without using death positions."""
    neighbors = [set() for _ in range(n)]
    live = set()
    total = disjoint = 0
    for i, (x, y) in enumerate(order):
        witnesses = neighbors[x] & neighbors[y]
        if i < h:
            assert not witnesses
            live.add((x, y))
        for z in witnesses:
            live.discard(edge(x, z))
            live.discard(edge(y, z))
        neighbors[x].add(y)
        neighbors[y].add(x)
        total += len(live)
        disjoint += sum(x not in e and y not in e for e in live)
    degree = Counter(v for e in order[:h] for v in e)
    assert total >= disjoint + h + sum(comb(d, 2) for d in degree.values())
    return total


def expand(n, m, order):
    blocks = [range(i*m, (i+1)*m) for i in range(n)]
    cross = [e for i, j in order for e in product(blocks[i], blocks[j])]
    return cross + [e for block in blocks for e in combinations(block, 2)]


def finite_checks():
    n = 4
    hist = Counter()
    triples = quads = expansions = 0
    for order in permutations(combinations(range(n), 2)):
        pos = {e: i for i, e in enumerate(order)}

        def idx(x, y):
            return pos.get(edge(x, y), len(order))

        death = {(x, y): min(max(idx(x, z), idx(y, z), idx(x, y))
                             for z in range(n) if z != x and z != y)
                 for x, y in order}
        lifts = {m: expand(n, m, order) for m in (2, 3)}
        for h in range(len(order)+1):
            if h and death[order[h-1]] == h-1:
                break
            hist[h] += 1
            q = replay(n, order, h)
            assert sum(death[e]-pos[e] for e in order[:h]) == q
            for x, y, z in product(range(n), repeat=3):
                if idx(x, y) < h:
                    assert h <= death[edge(x, y)] <= max(idx(x, y), idx(y, z), idx(x, z))
                triples += 1
            # Four independent labels may land in repeated template classes.
            # A strict comparison within one birth block succeeds half the time.
            twice = 0
            for x, y, z, w in product(range(n), repeat=4):
                if idx(x, y) < h:
                    a, b = idx(x, y), idx(z, w)
                    twice += (a == b) + 2*(a < b < death[edge(x, y)])
                quads += 1
            assert twice == 4*(2*q-h)
            for m, full in lifts.items():
                lifted = replay(n*m, full, h*m*m)
                assert 2*lifted >= m**4*(2*q-h) + h*m*m
                expansions += 1
    assert hist == {0: 720, 1: 720, 2: 720, 3: 576, 4: 144}
    print("Finite orders through legal prefixes", sum(hist.values()), sorted(hist.items()))
    print("Triple scans", triples, "quadruple scans", quads, "clone expansions", expansions)


def clock(events, mass):
    """Return starts and ends in time order, including repeated pair types."""
    t = Q(0)
    bins = []
    for e in events:
        bins.append((e, t, t+mass[e]))
        t += mass[e]
    assert t == 1
    return bins


def witness(e, start, n):
    x, y = e
    return min(max(start[edge(x, z)], start[edge(y, z)]) for z in range(n))


def rank_deaths(order, mass, support, n):
    # Each pair type occupies a separate interval. Within it, use (u+v) mod 1
    # for the two independent local vertex coordinates. For distinct x,y and
    # each third type z the later leg is fixed and uniform as its vertex varies.
    start = {e: t for e, t, _ in clock(order, mass)}
    return {e: witness(e, start, n) for e in support}


def incident_moments(n, w, tau):
    """Independently integrate the non-disjoint terms of (5) for four labels."""
    deg = [sum(w[edge(x, y)] for y in range(n))/n for x in range(n)]
    second = sum(d*d for d in deg)/n
    total = Q(0)
    for types in product(range(n), repeat=4):
        for x, y in combinations(range(4), 2):
            total += w[edge(types[x], types[y])]
        for x in range(4):
            for y, z in combinations([v for v in range(4) if v != x], 2):
                total += w[edge(types[x], types[y])]*w[edge(types[x], types[z])]
    assert total/n**4 == 6*tau + 12*second
    assert second >= tau*tau


def kernel_check(n, tokens, h, truncate, stats):
    """Each unordered type has two equiprobable conditional birth bins."""
    pairs = list(combinations_with_replacement(range(n), 2))
    mass = {e: Q(1 if e[0] == e[1] else 2, n*n) for e in pairs}
    assert Counter(tokens) == {e: 2 for e in pairs}
    half = {e: m/2 for e, m in mass.items()}
    bins = clock(tokens, half)
    counts = Counter(tokens[:h])
    w = {e: Q(counts[e], 2) for e in pairs}
    support = sorted(counts)
    tau = bins[h][1]
    s = sum((mass[e] for e in support), Q(0))
    assert sum(mass[e]*w[e] for e in pairs) == tau <= s <= Q(1, 2)
    if n == 3:
        incident_moments(n, w, tau)

    a = {e: min(t for f, t, _ in bins if f == e) for e in pairs}
    order = sorted(pairs, key=a.get)
    assert set(order[:len(support)]) == set(support) == {e for e in pairs if a[e] < tau}
    intervals = clock(order, mass)
    starts = {e: lo for e, lo, _ in intervals}
    ends = {e: hi for e, _, hi in intervals}
    assert all(starts[e] >= a[e] for e in pairs)
    death = rank_deaths(order, mass, support, n)

    # U is the old score in units of 4V. Tag one or more originals early in
    # some trials to exercise the nonzero death-time loss in (10).
    U = old_birth = death_loss = Q(0)
    for i, (e, lo, hi) in enumerate(bins[:h]):
        d = tau if truncate and i % 2 == 0 else witness(e, a, n)
        assert hi <= d <= death[e]
        old_birth += half[e]*(lo+hi)/2
        U += half[e]*(d-(lo+hi)/2)
        death_loss += half[e]*(death[e]-d)
        stats["old birth exceeds rank possible"] += int(hi > ends[e])
    assert old_birth == tau*tau/2

    # Reverse law: split at tau and s, then take the deterministic suffix.
    # Integrate its marginal and test every possible third vertex type.
    segments = Counter()
    reverse = Q(0)
    for e in pairs:
        if w[e]:
            segments[0, tau] += mass[e]*w[e]
            reverse += mass[e]*w[e]*(death[e]-tau/2)
            assert death[e] >= s
            x, y = e
            for z in range(n):
                legs = (edge(x, z), edge(y, z))
                assert any(not w[f] for f in legs)
                assert max(starts[f] if not w[f] else 0 for f in legs) >= death[e]
            if w[e] < 1:
                segments[tau, s] += mass[e]*(1-w[e])
        else:
            segments[starts[e], ends[e]] += mass[e]
    t = Q(0)
    for (lo, hi), prob in sorted(segments.items()):
        assert t == lo and hi-lo == prob
        t = hi
    assert t == 1
    assert reverse == U + death_loss

    def support_score(times):
        return sum(mass[e]*times[e] for e in support) - s*s/2

    current = support_score(death)
    best = current
    if n == 3 and support:
        # A restricted maximum over suffix block orders, never a claim about V_S.
        for tail in permutations([e for e in pairs if not w[e]]):
            other = rank_deaths(support + list(tail), mass, support, n)
            best = max(best, support_score(other))
            stats["block orders"] += 1
    parts = [best-current, (s-tau)**2/2,
             sum(mass[e]*(1-w[e])*(death[e]-s) for e in support), death_loss]
    assert min(parts) >= 0 and best-U == sum(parts)
    assert current-reverse == parts[1] + parts[2]
    for i, loss in enumerate(parts):
        stats["positive term " + str(i+1)] += int(loss > 0)
    stats["kernels"] += 1
    stats["empty"] += int(not support)
    stats["binary"] += int(s == tau and s > 0)
    stats["fractional"] += int(s > tau)


def kernel_checks():
    rng = Random(2706)
    stats = Counter()
    for n in (3, 4, 5):
        pairs = list(combinations_with_replacement(range(n), 2))
        cut = [(i, j) for i, j in pairs if i < n//2 <= j]
        cycle = [edge(i, (i+1) % 5) for i in range(5)]
        for j in range(48):
            support = cycle if n == 5 and j % 2 else cut
            count = {e: rng.randrange(3) for e in support}
            if j < 3:
                count = dict.fromkeys(support, j)
            first = [e for e in pairs for _ in range(count.get(e, 0))]
            last = [e for e in pairs for _ in range(2-count.get(e, 0))]
            rng.shuffle(first)
            rng.shuffle(last)
            kernel_check(n, first+last, len(first), j % 3 == 0, stats)
    for key in ["empty", "binary", "fractional", "old birth exceeds rank possible",
                "positive term 1", "positive term 2", "positive term 3", "positive term 4"]:
        assert stats[key] > 0, key
    print("Exact continuous-clock examples", dict(sorted(stats.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    finite_checks()
    kernel_checks()
    print("PASS")
