"""Integer promotion, weighted incidence, and analytic box checks."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from functools import lru_cache

if not __debug__:
    raise RuntimeError("assertions required")


def check_example():
    N = 2**26 - 1
    p = Q(2**25, 64*N)
    tau = Q(2**13, 8*N)
    h = Q(".440")*Q(".559")-Q(".010")**2-p+2*Q(".001")*Q(".010")
    assert p >= Q(1, 128) and tau < Q(".0000153")
    assert Q(".238") < h < Q(".239")
    for d in range(1, 27):
        assert 2**d * 2**(26-d) == 64*(tau*N)**2
    gap = Q(1,128)**2/2-Q("1e-7")/2-(1+Q(".751"))*Q(".0000153")/2
    assert gap > Q(".000017")
    print("block h", h, "p", p, "tau", tau, "closed box lower gap", gap)
    # Dimension four verifies both the affine bound and actual row sums.
    V = range(1, 16)
    missing = {x: {y for y in V if (x & y).bit_count() % 2} for x in V}
    assert all(len(row) == 8 for row in missing.values())
    for size in range(1, 16):
        for X in combinations(V, size):
            assert len(X)*len(set.intersection(*(missing[x] for x in X))) <= 16


def check(n):
    A, B = {0, 1}, {2, 3}
    K = list(combinations(range(n), 2))
    N = len(K)
    ab = {e for e in K if e[0] in A and e[1] in B}
    internal = {(0,1), (2,3)}
    tris = [set(combinations(t,2)) for t in combinations(range(n), 3)]
    tested = mixed = saved = 0

    @lru_cache(None)
    def live(W, seen):
        return frozenset(g for g in W if not any(g in t and t <= seen for t in tris))

    @lru_cache(None)
    def cover(pairs, costs):
        costs = dict(costs)
        @lru_cache(None)
        def solve(rows):
            if not rows:
                return 0, ()
            def use(u):
                p, v = solve(tuple(e for e in rows if u not in e))
                return p+costs[u], v+(u,)
            return min(use(u) for u in rows[0])
        return solve(pairs)

    sizes = range(5) if n == 4 else (5, 6)
    for h in sizes:
        for prefix in combinations(K, h):
            W = frozenset(prefix)
            if any(t <= W for t in tris):
                continue
            P = ab-W
            if not P:
                continue
            I = internal & W
            for E in permutations(sorted(set(K)-W)):
                tested += 1
                seen, q = W, h*(h+1)//2
                costs = {g: (0 if g in ab else h) for g in W-I}
                time = {g: 0 for g in W}
                for k, e in enumerate(E, 1):
                    seen = seen | {e}
                    time[e] = k
                    x = live(W, seen)
                    q += len(x)
                    for g in x-I:
                        costs[g] += 1
                    if e not in P:
                        costs[e] = len(x)
                conflicts = set()
                for t in tris:
                    if len(t & P) != 1 or t & I:
                        continue
                    e, f = sorted(t-P)
                    def hit(g, v):
                        return g in W and time[v] <= costs[g]-(0 if g in ab else h)
                    if hit(e, f) or hit(f, e):
                        conflicts.add((e,f))
                        assert (e in ab and f in internal or f in ab and e in internal
                                or e[1] == f[1] == 4 and e[0] < 2 <= f[0])
                M, paid = cover(tuple(sorted(conflicts)), tuple(sorted(costs.items())))
                postponed = I | (set(paid)-ab)
                new = (W-postponed) | P
                assert not any(t <= new for t in tris)
                score = len(new)*(len(new)+1)//2
                seen = frozenset(new)
                for e in [z for z in E if z not in postponed | P] + sorted(postponed):
                    seen = seen | {e}
                    score += len(live(frozenset(new), seen))
                assert len(seen) == N
                assert score-q >= len(P)*(len(P)+1)//2 - N*len(I) - M
                mixed += bool(I and conflicts)
                saved += sum(costs[a]+costs[b] for a,b in conflicts) > M
    print("n", n, "orders", tested, "internal removal with conflicts", mixed,
          "strict cost saving vs paying both arms", saved)


check_example()
check(4)
check(5)
