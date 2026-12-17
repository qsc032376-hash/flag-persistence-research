"""Exact reverse-cover certificates; run with Python 3.10+."""
from itertools import combinations
from functools import cache

def bits(x):
    while x:
        a = x & -x
        yield a
        x ^= a

def solve(n, originals):
    H = sorted(originals)
    A = [a for a in combinations(range(n), 2) if a not in originals]
    index = {a: 1 << i for i, a in enumerate(A)}
    def bit(i, j):
        return index.get(tuple(sorted((i, j))), 0)
    h, r = len(H), len(A)
    M = (1 << h) - 1
    W = [tuple(bit(u, i) | bit(v, i) for i in range(n) if i not in (u, v)) for u, v in H]
    assert all(all(row) for row in W)

    @cache
    def cover(pairs):
        if not pairs:
            return 0
        return 1 + min(cover(tuple(v for v in pairs if not v & a)) for a in bits(pairs[0]))

    @cache
    def cost(L):
        forced, pairs = 0, set()
        for e in bits(L):
            for v in W[e.bit_length()-1]:
                if v & (v-1):
                    pairs.add(v)
                else:
                    forced |= v
        return forced.bit_count() + cover(tuple(sorted(v for v in pairs if not v & forced)))

    @cache
    def lower_remaining(L):
        if L == M:
            return 0
        return min(cost(L | e) + lower_remaining(L | e) for e in bits(M ^ L))

    @cache
    def search(L, X, budget):
        if L == M:
            return ()
        for e in bits(M ^ L):
            U, Y = L | e, X
            rem = lower_remaining(U)
            if cost(U) + rem > budget:
                continue
            row = W[e.bit_length()-1]
            for v in row:
                if not v & (v-1):
                    Y |= v
            def extend(Y):
                if Y.bit_count() > budget - rem:
                    return
                for v in row:
                    if not v & Y:
                        for a in bits(v):
                            yield from extend(Y | a)
                        return
                yield Y
            for Z in extend(Y):
                rest = search(U, Z, budget - Z.bit_count())
                if rest is not None:
                    return (Z,) + rest
        return None

    base = h*(h+1)//2 + h*r
    initial_bound = lower_remaining(0)
    for budget in range(initial_bound, h*r+1):
        chain = search(0, 0, budget)
        if chain is None:
            continue
        reverse_order, last = [], 0
        for X in chain:
            reverse_order.extend(bits(X ^ last))
            last = X
        reverse_order.extend(bits(((1 << r) - 1) ^ last))
        forward = list(reversed(reverse_order))
        placed, score = 0, h*(h+1)//2
        for a in forward:
            placed |= a
            score += sum(all(placed & w != w for w in row) for row in W)
        assert score == base - budget
        return base - initial_bound, score, search.cache_info().currsize, [A[a.bit_length()-1] for a in forward]
    raise AssertionError("No nested chain")

if __name__ == "__main__":
    prefix = {(0, 3), (1, 2), (2, 3)}
    twin_expected = {8:115, 9:172, 10:245}
    isolate_expected = {8:115, 9:181, 10:262}
    for n in range(8, 11):
        for family, H, expected in (
            ("twins", prefix | {(a,i) for a in (0,1) for i in range(4,n)}, twin_expected[n]),
            ("isolates", prefix | {(a,i) for a in (0,1) for i in range(4,8)}, isolate_expected[n]),
        ):
            ub, score, count, order = solve(n, H)
            assert score == expected, (family,n,ub,score,expected)
            print(f"{family}: n={n}, h={len(H)}, r={len(order)}, relaxed_upper={ub}, exact={score}, nested_cache={count}; order={order}", flush=True)

    # The isolated-vertex family has one action block per anchor.
    # Order is fixed inside the eight-vertex core, and each i* fills all
    # pairs from i to the additional isolated vertices.
    tokens = "7* 6* 5* 4* 3* 2* 13 27 26 25 24 1* 67 57 56 47 46 45 37 36 35 34 0* 02 01".split()
    for n in (9,10,11,12,30):
        H = prefix | {(a,i) for a in (0,1) for i in range(4,8)}
        order = list(combinations(range(8,n),2))
        weights = [1]*len(order)
        for z in tokens:
            a = int(z[0])
            nxt = [(a,b) for b in range(8,n)] if z[1]=="*" else [(a,int(z[1]))]
            order.extend(tuple(sorted(e)) for e in nxt)
            weights.extend([1]*len(nxt))
        assert len(order)==len(set(order))==n*(n-1)//2-len(H) and not H.intersection(order)
        J=set(H)
        value=len(H)*(len(H)+1)//2
        def adjacent(a,b): return tuple(sorted((a,b))) in J
        for e in order:
            J.add(e)
            value += sum(not any(adjacent(a,k) and adjacent(b,k) for k in range(n) if k not in (a,b)) for a,b in H)
        want = 11*n*(n-1)//2-18*n-53
        assert value==want
        print(f"closed-form schedule: n={n}, Q={value}")
