"""Six vertices, eight binary clocks. NOT the archived 240/64/10^6 grid.
Run: python3 replay.py   (Python 3.10+, standard library only, without -O).
"""
from functools import cache
from itertools import combinations
from math import factorial

if not __debug__:
    raise RuntimeError("Run without -O; the checks use assertions.")

K = set(combinations(range(6), 2))
H = sorted({(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (1, 5), (4, 5)})
D = sorted(K - set(H))
FULL, ALL = (1 << len(D)) - 1, (1 << len(H)) - 1
PREFIX = len(H) * (len(H) + 1) // 2
MODES = ("off", "one", "two", "three", "four", "all", "exact")
EXPECTED = [(2728, 18), (2728, 18), (1697, 14), (1343, 13),
            (1341, 13), (1341, 13), (851, 13)]


def bits(s):
    while s:
        b = s & -s
        yield b.bit_length() - 1
        s ^= b


def subsets(s):
    t = s
    while t:
        yield t
        t = (t - 1) & s
    yield 0


def families(I):
    """Downward-closed families of proposed live masks, at one clock vector."""
    J = set(H) | {D[j] for j in bits(I)}
    N = [set() for _ in range(6)]
    for u, v in J:
        N[u].add(v)
        N[v].add(u)
    M = len(K - J)
    size = [len(N[u]) + len(N[v]) - 2 for u, v in H]
    degree = sum(1 << i for i in range(7) if size[i] <= 4)
    true = sum(1 << i for i, (u, v) in enumerate(H) if not N[u] & N[v])

    def overlap(e, f):
        if set(e) & set(f):
            a, b = set(e) ^ set(f)
            return len(N[a] & N[b])
        u, v = e
        x, y = f
        return 2 * int((x in N[u] and y in N[v]) or
                       (y in N[u] and x in N[v]))

    def forced(e):
        u, v = e
        return ({tuple(sorted((u, x))) for x in N[v] - {u}} |
                {tuple(sorted((v, y))) for y in N[u] - {v}})

    # Check overlap formulas against actual forced sets, only for genuinely
    # live edges. Outside that domain the formulas are proposed budgets.
    F = {i: forced(H[i]) for i in bits(true)}
    for i in F:
        assert F[i] <= K - J and len(F[i]) == size[i]
    for i, j in combinations(F, 2):
        assert len(F[i] & F[j]) == overlap(H[i], H[j])

    def budget(R):
        a = sum(size[i] for i in bits(R))
        b = sum(overlap(H[i], H[j]) for i, j in combinations(bits(R), 2))
        if not M:
            return a == 0
        q, r = divmod(a, M)
        return b >= M * q * (q - 1) // 2 + r * q

    off = set(subsets(degree))
    bad = [R for R in off if not budget(R)]
    if I == 1:  # 02 inserted, R = {01,15,23}
        assert D[0] == (0, 2) and [H[i] for i in bits(25)] == [(0, 1), (1, 5), (2, 3)]
        assert 25 in bad and all(budget(R) for R in subsets(25) if R != 25)
    levels = [off]
    for limit in (1, 2, 3, 4, 7):
        levels.append({L for L in off if not any(R & L == R and
                       R.bit_count() <= limit for R in bad)})
    levels.append(set(subsets(true)))
    assert all(B <= A for A, B in zip(levels, levels[1:]))
    assert levels[4] == levels[5]
    return levels


def bellman(T):
    """Memoized backward DP. Retain all feasible submasks; no pruning."""
    @cache
    def value(I, L):
        if I == FULL:
            return 0, ()
        best, path = -1, ()
        for j in bits(FULL ^ I):
            nxt = I | (1 << j)
            for V in subsets(L):
                if V in T[nxt]:
                    score, tail = value(nxt, V)
                    score += V.bit_count()
                    if score > best:
                        best, path = score, ((j, V),) + tail
        return best, path

    score, path = value(0, ALL)
    I, L, total = 0, ALL, 0
    for j, V in path:
        assert not I & (1 << j)
        I |= 1 << j
        assert V & L == V and V in T[I]
        L = V
        total += V.bit_count()
    assert I == FULL and total == score
    return score, path


def enumerate_orders(T):
    """Independent forward check on every order, no memoized suffix optimum."""
    best = -1
    count = ties = 0

    def visit(I, scores):
        nonlocal best, count, ties
        if I == FULL:
            count += 1
            val = max(scores.values())
            if val > best:
                best, ties = val, 1
            elif val == best:
                ties += 1
            return
        for j in bits(FULL ^ I):
            nxt = I | (1 << j)
            out = {}
            for V in T[nxt]:
                prev = max((s for U, s in scores.items() if V & U == V), default=-1)
                if prev >= 0:
                    out[V] = prev + V.bit_count()
            visit(nxt, out)

    visit(0, {ALL: 0})
    assert count == factorial(8)
    return best, ties


def main():
    tables = list(zip(*(families(I) for I in range(FULL + 1))))
    assert all(ALL in T[0] for T in tables)
    assert sum(a != b for a, b in zip(tables[0], tables[-2])) == 67
    assert sum(a != b for a, b in zip(tables[-2], tables[-1])) == 100
    print("mode  states  suffix  total  #optimal orders  path: event/live-count")
    for mode, T, expected in zip(MODES, tables, EXPECTED):
        score, path = bellman(T)
        states = sum(map(len, T))
        assert (states, score) == expected
        best, ties = enumerate_orders(T)
        assert best == score
        if mode in ("off", "all", "exact"):
            assert ties == (2304 if mode == "off" else 1632)
        route = " ".join(f"{D[j][0]}{D[j][1]}/{V.bit_count()}" for j, V in path)
        print(f"{mode:5} {states:6} {score:7} {score + PREFIX:6} {ties:16}  {route}")
    print("PASS: 256 insertion sets; state inclusions; 40320 orders per mode.")


if __name__ == "__main__":
    main()
