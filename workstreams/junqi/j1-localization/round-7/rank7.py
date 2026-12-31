"""Exact finite controls for H38. No search packages."""
from functools import lru_cache
from itertools import combinations, permutations, product
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Enable assertions")

stats = [0]*6
example = None


def sub(mask):
    m = mask
    while True:
        yield m
        if not m:
            return
        m = (m-1) & mask


def analyze(seq, cover, incident, choices, live, opt):
    global example
    m = len(seq)
    stats[2] += 1

    def curve(mask, order):
        result = [mask.bit_count()]
        for g in order:
            mask |= cover[g]
            result.append(mask.bit_count())
        return [a-result[0] for a in result]

    def caps(order):
        s = ans = 0
        for g in order:
            s |= incident[g]
            ans += s.bit_count()
        return ans

    assert sum(curve(0, seq)) == opt
    past = 0
    for i in range(m):
        if i:
            past |= cover[seq[i-1]]
        for j in range(i+1, m+1):
            stats[3] += 1
            w = seq[i:j]
            n = len(w)
            d = curve(past, w)
            l = [0]
            for t in range(1, n+1):
                while len(l) > 1:
                    a, b = l[-2:]
                    if (d[b]-d[a])*(t-b) < (d[t]-d[b])*(b-a):
                        break
                    l.pop()
                l.append(t)
            weight = []
            for a, b in zip(l, l[1:]):
                weight += [Q(d[b]-d[a], b-a)]*(b-a)
            assert sum(weight) == d[-1]
            for cut in range(1, n):
                assert sum(curve(past, w[cut:]+w[:cut])) >= sum(d)
            def maskseq(y):
                return tuple(g for k, g in enumerate(w) if (1 << k) & y)
            masks = list(sub((1 << n)-1))
            ds = [curve(past, maskseq(y))[-1] for y in reversed(masks)]
            for y in masks:
                stats[4] += 1
                assert sum(t for k, t in enumerate(weight) if y >> k & 1) <= ds[y]
            for lam in set(weight) | {Q(0), Q(d[-1]+1)}:
                mcost = min(v-lam*k for k, v in enumerate(d))
                tilted = [ds[y]-lam*y.bit_count() for y in range(1 << n)]
                assert min(tilted) == mcost
                first, last = (1 << n)-1, 0
                for y in masks:
                    if tilted[y] != mcost:
                        continue
                    first &= y
                    last |= y
                    a = maskseq(y)
                    if a == w[:len(a)]:
                        continue
                    stats[5] += 1
                    b = maskseq(~y)
                    new = seq[:i]+a+b+seq[j:]
                    assert sum(curve(0, new)) == opt
                    if caps(new) < caps(seq) and example is None:
                        example = (live, seq, cover, i, j, y, lam, new, opt, caps(seq), caps(new))
                assert first & (first+1) == last & (last+1) == 0
            if i == 0 and j == m:
                positive = 0
                for v in cover:
                    positive |= v
                for x in sub(positive):
                    forced = [k for k, g in enumerate(w)
                              if all(c & x for c in choices[g])]
                    assert x.bit_count() <= sum(weight[k] for k in forced)


def graph(n, W, given=None):
    stats[0] += 1
    E = sorted(set(combinations(range(n), 2))-set(W))
    m = len(W)
    legs = []
    incident = []
    for g in W:
        pairs = []
        for z in sorted(set(range(n))-set(g)):
            pairs.append(tuple(E.index(tuple(sorted((i, z)))) for i in g
                               if tuple(sorted((i, z))) in E))
        legs.append(pairs)
        incident.append(sum(1 << i for i, e in enumerate(E) if set(g) & set(e)))

    @lru_cache(None)
    def best(mask):
        alive = sum(not any(all(mask >> i & 1 for i in pair) for pair in row)
                    for row in legs)
        if not alive:
            return 0
        return alive+max((best(mask | (1 << i)) for i in range(len(E))
                          if not (mask >> i & 1)), default=0)

    opt = m*(len(E)+1)-best(0)
    # Enumerate every orientation. Compute its optimal descending permutation.
    options = [sorted({sum(1 << i for i in set(sel)) for sel in product(*row)})
               for row in legs]
    found = False
    if given:
        assert len(given) == len(options)
        assert all(a in row for a,row in zip(given, options))
    for cover in ([given] if given else product(*options)):
        for seq in permutations(range(m)):
            p = [0]*len(E)
            for k, g in enumerate(reversed(seq), 1):
                for i in range(len(E)):
                    if cover[g] >> i & 1:
                        p[i] = k
            assert sum(p) >= opt
            if sum(p) > opt:
                continue
            found = True
            stats[1] += 1
            choices = []
            for g in range(m):
                choices.append([a for a in options[g] if all(p[i] >= m-seq.index(g)
                                for i in range(len(E)) if a >> i & 1)])
            analyze(seq, cover, incident, choices, W, opt)
    assert found


for m in range(1, 5):
    for W in combinations(combinations(range(4), 2), m):
        if all(not set(combinations(t, 2)) <= set(W) for t in combinations(range(4), 3)):
            graph(4, W)
for W in [((0, 1), (1, 2), (2, 3), (3, 4)),
          ((0, 1), (1, 2), (2, 3), (3, 4), (0, 4)),
          ((0, 3), (0, 4), (1, 3), (1, 4), (2, 4)),
          ((0, 1), (2, 3), (2, 4))]:
    graph(5, W)
assert example is None
print("exhaustive orientations on the first 44 graphs", *stats)
path = tuple((i,i+1) for i in range(5))
graph(6, path, (85, 209, 657, 660, 708))
assert example and example[-3:] == (27, 45, 44)
print("graphs, optimum orientation-order pairs, checked, windows, subsets, neutral moves including path control")
print(*stats)
print("first cap decrease", example)
