"""J3 exact checks of the inversion penalty for Betti persistence (BETTI_LOCAL_ENTRY.md, Theorem J3.1).

For an order pi of the edges of K_n (one edge per step, clique complex), P(pi) = sum_i beta_1(G_i; F).
An insertion is *free* if its endpoints have no common neighbour at that moment.  pi_up stably moves
all free edges to the front.  Claims checked here, over GF(2) and GF(3):
  (a) adjacent swap identity: for a non-free t immediately followed by a free f,
        P(..f,t..) - P(..t,f..) = [f joins one component] + (beta_1(G) - beta_1(G+t)) >= [f cycle-creating];
  (b) P(pi_up) - P(pi) >= Inv(pi) := sum over cycle-creating free f of #{non-free t before f};
  (c) Inv(pi) >= l(l-n+1)_+  (the bound (1) of BETTI_BRIDGE), l = #non-free among the first h steps.
Usage: python3 inversion_penalty_check.py"""
import itertools, random

def rank_mod(rows, p):
    rows = [r[:] for r in rows]; rk = 0; ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p-2, p)
        rows[rk] = [(v*inv) % p for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(a - f*b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def beta1(n, E, p):
    """first Betti number of the clique complex of the graph with edge set E (list of pairs)"""
    idx = {e: i for i, e in enumerate(E)}; adj = [set() for _ in range(n)]
    for u, v in E: adj[u].add(v); adj[v].add(u)
    # components
    comp = list(range(n))
    def find(a):
        while comp[a] != a: comp[a] = comp[comp[a]]; a = comp[a]
        return a
    for u, v in E: comp[find(u)] = find(v)
    c = len({find(v) for v in range(n)})
    tris = [(a, b, d) for a, b in E for d in adj[a] & adj[b] if b < d and a < b]
    rows = []
    for a, b, d in tris:
        r = [0]*len(E)
        r[idx[(a, b)]] = 1; r[idx[(b, d)]] = 1; r[idx[(a, d)]] = p-1   # boundary [a,b]+[b,d]-[a,d]
        rows.append(r)
    rk = rank_mod(rows, p) if rows else 0
    return len(E) - (n - c) - rk

def P_of(n, order, p):
    E = []; tot = 0
    for e in order:
        E.append(e); tot += beta1(n, E, p)
    return tot

def classify(n, order):
    adj = [set() for _ in range(n)]; comp = list(range(n)); kinds = []
    def find(a):
        while comp[a] != a: a = comp[a]
        return a
    for u, v in order:
        free = not (adj[u] & adj[v])
        cyc = find(u) == find(v)
        kinds.append((free, cyc))
        adj[u].add(v); adj[v].add(u); comp[find(u)] = find(v)
    return kinds

def check(n, samples, p, rng):
    edges = [(i, j) for i in range(n) for j in range(i+1, n)]
    worst = None; stronger = 0; swaps = 0
    for _ in range(samples):
        order = edges[:]; rng.shuffle(order)
        kinds = classify(n, order)
        up = [e for e, k in zip(order, kinds) if k[0]] + [e for e, k in zip(order, kinds) if not k[0]]
        Pp, Pu = P_of(n, order, p), P_of(n, up, p)
        inv = 0; nf = 0
        for (free, cyc) in kinds:
            if not free: nf += 1
            elif cyc: inv += nf
        h = sum(k[0] for k in kinds)
        l = sum(1 for k in kinds[:h] if not k[0])
        assert Pu - Pp >= inv, ("(b) fails", order)
        assert inv >= l*max(0, l-n+1), "(c) fails"
        stronger += inv > l*max(0, l-n+1)
        # (a): every adjacent (non-free, free) pair
        for i in range(len(order)-1):
            if not kinds[i][0] and kinds[i+1][0]:
                sw = order[:i] + [order[i+1], order[i]] + order[i+2:]
                G = order[:i]
                d = P_of(n, sw, p) - Pp
                expect = (1 if kinds[i+1][1] else 0) + (beta1(n, G, p) - beta1(n, G + [order[i]], p))
                assert d == expect, ("(a) identity fails", order, i)
                swaps += 1
    return stronger, swaps

if __name__ == "__main__":
    rng = random.Random(7)
    for n, s in ((4, 2000), (5, 3000), (6, 1000), (7, 300), (8, 60)):
        for p in (2, 3):
            st, sw = check(n, s, p, rng)
            print(f"n={n} GF({p}): {s} random orders, {sw} adjacent swaps: (a),(b),(c) hold; Inv strictly stronger than l(l-n+1)_+ in {st}")
    print("== J3 inversion checks pass")
