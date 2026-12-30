"""Round III attachment checks. All computations are integers or fractions."""
from fractions import Fraction as F
from itertools import combinations, permutations
from functools import lru_cache

if not __debug__:
    raise RuntimeError("enable assertions")


def focus():
    lo, hi = F(".24007"), F(".24013")
    s0, s1 = F(".007576368"), F(".007636368")
    delta, r = F(".000112"), F(".45965")
    pl, pu = F(".484095"), (hi-s0)/(2*hi)+F("1e-8")
    assert pl < (lo-s1)/(2*lo) and delta < s0 and pl > r
    v, w = delta/(pl-r), delta/r
    rho = delta/pl
    e0, ep, cp = 1-2*lo/pu, 1-(2*lo-v-rho)/pu, (2*hi+w)/pl
    b0, a = (hi+w)/pl, (lo-v-rho)/(2*lo-v+w-rho)
    d0 = cp**2/4-lo
    assert 0 < e0 < ep < F(".019") and F(".4") < r-ep
    assert F(".42") < F(".432585") < a < F(".5")
    assert v*(1-cp/(2*pl))+v*v/(4*pl**2) <= 0 and d0 >= 0
    margin = r-e0-F(".9")*b0-(rho+v/10+ep*(b0-r+2*ep))/pl
    assert margin > F(".0001") and r-ep < F(".9")*b0
    u = F(".04372729422144104837")-F(".2116")*(a-F(".432585"))**2
    c0 = (2-a)/8
    price, split = F("3.86"), F(".2")
    assert F(".5")-lo+v < price*(pl-split)
    assert ep < split < r and 2*(r-ep) < 2*price
    for f in (split, r):
        charge = cp**3*a/8+cp**2*(1-2*a)*f/2-(f-ep)**3/3+d0*(cp+f)
        assert price*f*(pl-f) > charge
    assert 0 < 4*u < c0 < F(1, 3)
    c = 1-ep
    upper = c**4*u+ep*c**3*c0+(1-c**4)/12-ep*c**3/3+price*delta
    assert upper < F(".043714") < F(".04372729422144104836")-F(".000013")
    print("H16 Focus 2,3 weighted MAD/2 <=", delta, "cap slack > .0001")
    print("exact upper", upper, "< .043714")
    base = F(".48416")
    x, j, g = F(".2401")/base, F(".00001"), F(".00005")
    for row, t, p in ((2, F(".0003"), F(".48436")), (3, F(".001"), F(".48436")),
                      (2, F(".0006"), F(".4847")), (3, F(".00125"), F(".4847"))):
        idle = 1-2*x-t-5*g
        assert idle > 0 and 0 < p-t < base < x
        y = ((x-j)*base+j*(p-t))/x
        law = [(j, p), (x-j, base), (x, y), (t, j), (idle, 0), (5*g, 2*g)]
        assert all(0 < f < p for f in (base, y, j, 2*g))
        assert sum(m for m, f in law) == 1
        h = sum(m*f for m, f in law)/2
        sigma = h-sum(m*f*f for m, f in law)
        gap = 2*p*h-h+sigma
        chart_d = p*(1-p)-(p-t)*y-t*j
        assert lo < h < hi and s0 < sigma < s1
        center = (h-sigma)/(2*h)
        mad = sum(m*f*abs(f-center) for m,f in law)/2
        assert mad == sum(m*f*max(center-f, 0) for m,f in law)
        assert 0 < mad < delta and mad <= gap
        if p == F(".48436"):
            assert F(".000048") < gap < delta
        else:
            assert gap > F(".0002")
        assert F(15, 32) < p < F(1, 2)
        assert F(row-2, 64) < chart_d < F(row-1, 64)
        assert h-4*h*h-sigma-F(432585, 567415)*(p-2*h)**2 > F("2e-8")
        print("interior witness", row, "h", h, "sigma", sigma,
              "Delta", gap, "D", chart_d, "weighted MAD/2", mad)


def pairs(vertices):
    return tuple(combinations(sorted(vertices), 2))


def edge(i, j):
    return min(i, j), max(i, j)


def lives(installed, originals, vertices):
    return {g for g in installed & originals
            if not any(edge(g[0], k) in installed and edge(g[1], k) in installed
                       for k in vertices if k not in g)}


def intervals(order, originals, vertices):
    """Independent first-death computation by ranks, 0-based."""
    rank = {g: i for i, g in enumerate(order)}
    return {g: (rank[g], min([len(order)]+[
        max(rank[edge(g[0], k)], rank[edge(g[1], k)])
        for k in vertices if k not in g])) for g in originals}


def g4(U, H):
    i, j, k, l = U
    count = sum(edge(i, j) in H or edge(k, l) in H
                for j, k, l in ((j, k, l), (k, j, l), (l, j, k)))
    return min(2, count)-int(any(all(edge(x, y) in H for y in U if y != x)
                                 for x in U))


@lru_cache(None)
def paths(m, core_order, h, N, scale):
    """Root path optimum, multiplied by #roots for uniform rational prices."""
    C = frozenset(range(m))
    graphs = [set(core_order[:t]) for t in range(len(core_order)+1)]
    K = [lives(graph, graphs[h], C) for graph in graphs]

    def reward(t, P, contact):
        witnessed = sum(i in P and j in P for i, j in K[t])
        spokes = sum(not any(edge(i, j) in graphs[t] for j in P if j != i)
                     for i in P & N)
        if contact:
            return scale*(len(K[t])-witnessed+spokes)
        return scale*spokes-witnessed

    @lru_cache(None)
    def walk(t, P):
        choices = []
        for i in (N-P or C-P):
            Q = P | {i}
            choices.append(reward(t, Q, True)+walk(t, Q))
        if N <= P and t < len(core_order):
            choices.append(reward(t+1, P, False)+walk(t+1, P))
        return max(choices) if choices else 0

    return walk(h, frozenset())


def check(order, h, m):
    V = set().union(*order)
    n = len(V)
    assert V == set(range(n)) and sorted(order) == list(pairs(V))
    C = set(range(m))
    E = V-C
    co = tuple(g for g in order if g[1] < m)
    H = set(order[:h])
    HC = H & set(co)
    k = len(HC)
    assert lives(H, H, V) == H
    intervals_all = intervals(order, H, V)
    intervals_c = intervals(co, HC, C)
    assert all(x < y for x, y in intervals_all.values())
    q = sum(y-x for x, y in intervals_all.values())
    qc = sum(y-x for x, y in intervals_c.values())
    installed, contacts = set(), {z: set() for z in E}
    total = J = L = witness_sum = one = 0
    seen = {}
    for d in order:
        installed.add(d)
        i, j = d
        if i in C and j in E:
            contacts[j].add(i)
        alive = lives(installed, H, V)
        total += len(alive)
        for g in alive:
            U = frozenset(d+g)
            r = len(U & E)
            J += int(r > 0)
            one += int(r == 1)
            if len(U) == 4:
                seen[U] = seen.get(U, 0)+1
        if j in C:
            K = lives(installed & set(co), HC, C)
            for g in K:
                count = sum(set(g) <= P for P in contacts.values())
                assert (count == 0) == (g in alive)
                witness_sum += count
                L += int(count > 0)
    assert all(s <= g4(U, H) for U, s in seen.items())
    assert total == q == qc+J-L
    assert F(q, n**4) == F(m, n)**4*F(qc, m**4)+F(J-L, n**4)
    costs = 0
    key = None
    for z in sorted(E):
        N = frozenset(i for i in C if edge(i, z) in H)
        key = (m, co, k, N, len(E))
        costs += paths(*key)
    assert len(E)*L >= witness_sum
    assert len(E)*one-witness_sum <= costs
    if not E:
        assert J == L == costs == witness_sum == 0
    return key, J-L, L, witness_sum, seen


def light():
    n = 0
    opt = {}
    for order in permutations(pairs(range(4))):
        for h in range(5):
            H = set(order[:h])
            if lives(H, H, range(4)) != H:
                break
            n += 1
            check(order, h, 4)
            key, gain, *_ = check(order, h, 3)
            opt[key] = max(gain, opt.get(key, gain))
            check(order, h, 2)
    assert all(paths(*key) == best for key, best in opt.items())
    print("L11", 3*n, "K4 order/prefix/partition checks (0,1,2 external labels)")
    print("L12", n, "zero-exception regressions")
    print("L13", n, "one-root histories,", len(opt), "exact DP optima vs enumeration")
    _, gain, loss, *_ = check(((0, 1), (1, 2), (0, 3), (0, 2), (1, 3), (2, 3)), 2, 3)
    assert gain == 2 and loss == 0
    print("M03 no-injection example J=2 L=0 in count units")
    collisions = 0
    for active in permutations(((0, 3), (1, 3), (0, 4), (1, 4), (0, 2), (1, 2))):
        order = ((0, 1),)+active+((2, 3), (2, 4), (3, 4))
        _, _, L, W, _ = check(order, 1, 3)
        collisions += int(W > L)
    assert collisions > 0
    print("L14", n, "K4 and 720 K5 two-root histories,", collisions, "K5 overcharges")
    H = tuple((i, j) for i in range(3) for j in (3, 4))
    start = H+((0, 5), (3, 5), (0, 6), (3, 6), (1, 2), (0, 1))
    order = start+tuple(d for d in pairs(range(7)) if d not in start)
    _, _, L, W, _ = check(order, len(H), 5)
    assert (L, W) == (1, 2)
    print("L14 K3,2 plus two isolates, union loss", L, "witness claims", W)
    shared_discount()


def shared_discount():
    """Test the two disjoint support losses before passing to continuous masses."""
    A = set(range(3))
    E = (4, 5)
    H = tuple((i, j) for i in range(3) for j in (3, 4, 5))
    runs = 0
    for suffix in permutations(d for d in pairs(range(6)) if d not in H):
        _, _, _, _, seen = check(H+suffix, len(H), 4)
        T = {}
        for z in E:
            active = set()
            for d in suffix:
                if z in d:
                    break
                if set(d) <= A:
                    active.update(d)
            T[z] = active
            if len(active) < 2:
                assert not seen.get(frozenset(A | {z}))
        assert min(map(len, T.values())) == len(T[4] & T[5])
        for i in T[4] & T[5]:
            assert not seen.get(frozenset((i, 3, 4, 5)))
        runs += 1
    print("M01/M02", runs, "K3,3 suffixes with two roots, triple and pair losses")


if __name__ == "__main__":
    focus()
    light()
