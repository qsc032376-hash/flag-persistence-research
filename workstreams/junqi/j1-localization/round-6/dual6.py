"""Death permutations + ordinary matching, checked against suffix DP."""
from itertools import combinations, permutations
from functools import lru_cache
from math import comb


def pair(i, j):
    return (i, j) if i < j else (j, i)


def match(adj):
    mate = {}

    def augment(i, seen):
        for j in adj[i]:
            if j in seen:
                continue
            seen.add(j)
            if j not in mate or augment(mate[j], seen):
                mate[j] = i
                return True
        return False

    for i in adj:
        augment(i, set())
    # Exhibit a cover of the same cardinality.
    left = set(adj)-set(mate.values())
    right = set()
    stack = list(left)
    while stack:
        for j in adj[stack.pop()]:
            if j not in right:
                right.add(j)
                if mate[j] not in left:
                    left.add(mate[j])
                    stack.append(mate[j])
    assert len(adj)-len(left)+len(right) == len(mate)
    assert all(adj[i] <= right for i in left)
    return len(mate)


def price(n, cut, r):
    floor = dict.fromkeys(set(combinations(range(n), 2))-r.keys(), 0)
    pending = []
    for g, deadline in r.items():
        for k in set(range(n))-set(g):
            e, f = [pair(i, k) for i in g]
            if e in r or f in r:
                target = f if e in r else e
                floor[target] = max(floor[target], deadline)
            else:
                if e[0] < cut <= e[1]:
                    e, f = f, e
                assert not e[0] < cut <= e[1] and f[0] < cut <= f[1]
                pending.append((e, f, deadline))
    adj = {}
    for e, f, d in pending:
        for j in range(floor[e]+1, d+1):
            adj.setdefault((e, j), set()).update((f, k) for k in range(floor[f]+1, d+1))
    cost = sum(floor.values())+match(adj)
    same = {i: {j for j in nbr if j[1] == i[1]} for i, nbr in adj.items()}
    relaxed = sum(floor.values())+match(same)
    assert relaxed <= cost
    return cost, relaxed


def direct(n, W):
    @lru_cache(None)
    def best(added):
        now = W | added
        nbr = [set() for _ in range(n)]
        for i, j in now:
            nbr[i].add(j)
            nbr[j].add(i)
        live = sum(not (nbr[i] & nbr[j]) for i, j in W)
        return live+max((best(added | {e}) for e in K-now), default=0) if live else 0

    K = set(combinations(range(n), 2))
    return comb(len(W), 2)+best(frozenset())


def check(n, a, sizes):
    graph_count = trials = mismatches = 0
    cross = [(i, j) for i in range(a) for j in range(a, n)]
    for m in sizes:
        for edges in combinations(cross, m):
            values = []
            for perm in permutations(edges):
                cost, relaxed = price(n, a, {e: j+1 for j, e in enumerate(perm)})
                if relaxed < cost:
                    if not mismatches:
                        print("same-level obstruction", perm, "full", cost, "layer", relaxed)
                    mismatches += 1
                values.append(cost)
                trials += 1
            q = comb(m+1, 2)+m*(comb(n, 2)-m)-min(values)
            assert q == direct(n, frozenset(edges)), (edges, q)
            graph_count += 1
    print(n, a, "prefixes", graph_count, "permutations", trials, "strict relaxations", mismatches)
    return mismatches


assert __debug__
failures = check(5, 2, range(1, 7))
failures += check(6, 3, (3, 4, 5))
print("All exact scores agree")

assert failures == 5316
# Continuous five-interval example in units before rescaling.
# 0=A, 1=C, 2=B2, 3=B3, 4=D. Each row is two time bands.
r = {(1, 4): 1, (0, 2): 2, (0, 3): 3}
bands = [((2, 4), 0, (1, 2), 0), ((3, 4), 0, (1, 3), 0),
         ((0, 1), 0, (1, 2), 1), ((0, 1), 1, (1, 3), 1),
         ((0, 1), 2, (1, 3), 2), ((2, 4), 1, (0, 4), 0),
         ((3, 4), 1, (0, 4), 1), ((3, 4), 2, (0, 4), 2)]
internal = {(0, 1): 3, (2, 4): 2, (3, 4): 3}
holes = {(0, 4): 3, (1, 2): 2, (1, 3): 3}
assert {(e, j) for e, j, f, k in bands} == {
    (e, j) for e, t in internal.items() for j in range(t)}
assert {(f, k) for e, j, f, k in bands} == {
    (f, k) for f, t in holes.items() for k in range(t)}
for e, j, f, k in bands:
    assert max(j, k) < r[tuple(sorted(set(e) ^ set(f)))]
for e in internal:
    for f in holes:
        if set(e).intersection(f):
            t = r.get(tuple(sorted(set(e) ^ set(f))), 0)
            assert t <= 1 or e == (0, 1) or f == (0, 4)
print("Continuous band capacities 8, slice cover at most 7")


# Joint price for every subpromotion, tested against direct subsets.
def reserve(n, a, r):
    E = set(combinations(range(n), 2)) - r.keys()
    I = {e for e in E if not e[0] < a <= e[1]}
    F = E - I
    t = {e: max((j for g, j in r.items() if set(e) & set(g)), default=0) for e in E}
    floor = dict.fromkeys(I, 0)
    pending = []
    for g, d in r.items():
        for k in set(range(n)) - set(g):
            u, v = [pair(i, k) for i in g]
            if u not in I:
                u, v = (v, u)
            if v in r:
                floor[u] = max(floor[u], d)
            else:
                pending.append((u, v, d))
    adj = {(i, j): set() for i in I for j in range(floor[i] + 1, t[i] + 1)}
    for e, f, d in pending:
        for j in range(floor[e] + 1, d + 1):
            adj[e, j].update(((f, k) for k in range(1, d + 1)))
    b = match(adj)
    N = {key: {f for f, j in v} for key, v in adj.items()}
    low = {f: min([t[f]] + [floor[e] for e in I if set(e) & set(f)]) for f in F}
    unary = {f: 1 + sum((t[e] < low[f] for e in E)) for f in F}
    mixed = {s for s in combinations(sorted(F), 2) if t[s[0]] >= low[s[1]] and t[s[1]] >= low[s[0]]}
    m = len(r)
    pay = comb(m + 1, 2) + m * len(E) - sum(floor.values())
    base = pay - b

    def reward(P):
        return sum((unary[f] for f in P)) + sum((u in P and v in P for u, v in mixed))
    extra = reward(F)
    new = {key: v | {(f, -j) for f in N[key] for j in range(unary[f])} | {p for p in mixed if N[key] & set(p)} for key, v in adj.items()}
    joint = pay + extra - match(new)
    full = pay + extra - len(adj)
    assert joint >= max(base, full)
    brute = 0
    for i in range(len(F) + 1):
        for subset in combinations(sorted(F), i):
            P = set(subset)
            rem = {k: v for k, v in adj.items() if not N[k] & P}
            brute = max(brute, pay + reward(P) - (len(adj) - len(rem)) - match(rem))
    assert joint == brute
    return (base, full, joint)

def controls(n, a, sizes):
    trials = stronger = 0
    cross = frozenset(((i, j) for i in range(a) for j in range(a, n)))
    vals = {frozenset(edges): direct(n, frozenset(edges)) for i in range(min(sizes), len(cross) + 1) for edges in combinations(sorted(cross), i)}
    for i in sizes:
        for edges in combinations(sorted(cross), i):
            lim = max((v for mask, v in vals.items() if set(edges) <= mask))
            for perm in permutations(edges):
                x, y, z = reserve(n, a, {g: k + 1 for k, g in enumerate(perm)})
                trials += 1
                assert z <= lim and x <= vals[frozenset(edges)] and (y <= vals[cross])
                if z > max(x, y):
                    if not stronger:
                        print('strict', perm, 'old full joint', x, y, z, 'completions optimum', lim)
                    stronger += 1
    print(n, a, trials, stronger)
controls(5, 2, range(1, 6))

trial = [(0, 9), (3, 8), (1, 5), (1, 6), (2, 9), (0, 4), (2, 4),
         (3, 9), (3, 5), (2, 6), (0, 8), (0, 6), (0, 5), (1, 9),
         (2, 8), (2, 5), (1, 4), (3, 6), (1, 8)]
triple = reserve(10, 4, {g: k+1 for k, g in enumerate(trial)})
assert triple == (329, 326, 330)
print("Reserve test, original, full promotion and joint", triple)
