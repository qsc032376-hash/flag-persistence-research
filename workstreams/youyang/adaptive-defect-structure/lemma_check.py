"""Randomised exact audit of the finite combinatorial lemmas of MULTI_RECTANGLE.md.

Each trial builds a bipartite prefix H = K_{A,B} - M, internal graphs G_A, G_B
(random, clique+pendants, grouped near-cliques, matchings, stars), and a set F
of filled holes (U = M - F unfilled).  With current graph G = H u F u G_A u G_B
it checks, in exact integer arithmetic:
  (I)   L = |H cap I_A x I_B| + T_A + E_B                       (decomposition)
  (S)   |S| <= g + 1 + 2 sigma_S/(kappa-2)    for S = Lambda_A and random S
  (WC)  sum phi <= top_{g+1}(phi) + 2/(kappa-2) sum phi*deg      (weighted capacity)
  (TR)  W_A <= sum_{(w,v) in U} |N(w) cap Lambda_A| <= mu*Delta_A (triple bound)
  (P)   L <= (p-kA)(q-kB) - |M cap IxI| + (n+1) + 2W_A/(kA-2) + 2W_B/(kB-2)
        (finite Lemma P; kA,kB = kappa values >= 3)
  (B)   deg(u) <= R_B and live(u) <= R_A for u in Lambda_A; T_A <= lambda_A R_A
  (D)   finite independent-set lemma (delta):  T_A <= |Vbig| alpha + |Z| R_A
Usage: python3 lemma_check.py trials seed
"""
import sys, random, itertools, math


def kappa(e):
    k = 0
    while k * (k - 1) // 2 < e:
        k += 1
    return k


def rand_internal(rng, V):
    V = list(V); rng.shuffle(V); E = set()
    t = rng.randint(0, 5)
    m = len(V)
    if m < 2: return E
    if t == 0:  # random
        d = rng.random()
        for i in range(m):
            for j in range(i + 1, m):
                if rng.random() < d: E.add((V[i], V[j]))
    elif t == 1:  # clique + pendants into a small core T
        c = rng.randint(0, m); C = V[:c]
        for i in range(c):
            for j in range(i + 1, c): E.add((C[i], C[j]))
        if c:
            T = C[:rng.randint(1, c)]
            for u in V[c:]:
                if rng.random() < 0.7:
                    for w in T:
                        if rng.random() < 0.8: E.add((u, w))
    elif t == 2:  # near clique minus independent groups
        s = rng.randint(1, 3)
        grp = {v: i % s for i, v in enumerate(V)}
        for i in range(m):
            for j in range(i + 1, m):
                if grp[V[i]] != grp[V[j]] or rng.random() < 0.2: E.add((V[i], V[j]))
    elif t == 3:  # matching
        for i in range(0, m - 1, 2): E.add((V[i], V[i + 1]))
    elif t == 4:  # star(s)
        cnum = rng.randint(1, 2)
        for v in V[cnum:]:
            E.add((V[rng.randrange(cnum)], v))
    else:  # nothing
        pass
    return {(min(a, b), max(a, b)) for a, b in E}


def trial(rng):
    p = rng.randint(3, 11); q = rng.randint(3, 11); n = p + q
    A = list(range(p)); B = list(range(p, n))
    style = rng.randint(0, 3)
    M = set()
    if style == 0:
        d = rng.choice([0.05, 0.15, 0.3])
        M = {(u, v) for u in A for v in B if rng.random() < d}
    else:  # union of random rectangles (overlapping / nested)
        for _ in range(rng.randint(1, 4)):
            X = rng.sample(A, rng.randint(1, max(1, p // 2)))
            Y = rng.sample(B, rng.randint(1, max(1, q // 2)))
            M |= {(u, v) for u in X for v in Y}
    H = {(u, v) for u in A for v in B} - M
    F = {c for c in M if rng.random() < rng.random()}
    U = M - F
    GA = rand_internal(rng, A); GB = rand_internal(rng, B)
    adj = {v: set() for v in range(n)}
    for (u, v) in H | F | GA | GB:
        adj[u].add(v); adj[v].add(u)
    nbA = {u: {w for w in adj[u] if w < p} for u in A}
    nbB = {v: {z for z in adj[v] if z >= p} for v in B}
    live = {(u, v) for (u, v) in H if not (adj[u] & adj[v])}
    actA = {u for u in A if nbA[u]}; actB = {v for v in B if nbB[v]}
    IA = set(A) - actA; IB = set(B) - actB
    eA, eB = len(GA), len(GB)
    kA, kB = kappa(eA), kappa(eB)
    gA, gB = len(actA) - kA, len(actB) - kB
    assert gA >= 0 and gB >= 0
    Hii = sum(1 for (u, v) in H if u in IA and v in IB)
    Mii = sum(1 for (u, v) in M if u in IA and v in IB)
    TA = sum(1 for (u, v) in live if u in actA)
    EB = sum(1 for (u, v) in live if u in IA and v in actB)
    L = len(live)
    assert L == Hii + TA + EB, "decomposition"
    LamA = {u for (u, v) in live if u in actA}
    LamB = {v for (u, v) in live if v in actB}
    degU = {x: 0 for x in range(n)}
    for (u, v) in U: degU[u] += 1; degU[v] += 1
    RA = max([degU[u] for u in A] + [0]); RB = max([degU[v] for v in B] + [0])
    mu = len(U)
    # (B)
    for (u, v) in live:
        if u in actA:
            assert nbA[u] <= {w for w in A if (w, v) in U}, "N(u) in N_U(v)"
            assert len(nbA[u]) <= RB
    for u in LamA:
        assert sum(1 for (x, v) in live if x == u) <= RA
    assert TA <= len(LamA) * RA
    # capacity lemmas on side A (and B)
    for side, act, nb, e, k, g, Lam in (("A", actA, nbA, eA, kA, gA, LamA), ("B", actB, nbB, eB, kB, gB, LamB)):
        if k >= 3:
            subsets = [Lam] + [set(rng.sample(sorted(act), rng.randint(0, len(act)))) for _ in range(3)]
            for S in subsets:
                sig = sum(len(nb[u]) for u in S)
                assert len(S) * (k - 2) <= (g + 1) * (k - 2) + 2 * sig, ("S", side)
            phi = {u: rng.randint(0, 4) for u in act}
            top = sum(sorted(phi.values(), reverse=True)[:g + 1])
            lhs = sum(phi.values()) * (k - 2)
            rhs = top * (k - 2) + 2 * sum(phi[u] * len(nb[u]) for u in act)
            assert lhs <= rhs, ("WC", side)
    # triples
    WA = sum(len(nbA[u]) for (u, v) in live if u in actA)
    tri = sum(len(nbA[w] & LamA) for (w, v) in U)
    DeltaA = max([len(nbA[w] & LamA) for w in A] + [0])
    assert WA <= tri <= mu * DeltaA, "TR_A"
    WB = sum(len(nbB[v]) for (u, v) in live if v in actB)
    triB = sum(len(nbB[z] & LamB) for (u, z) in U)
    DeltaB = max([len(nbB[z] & LamB) for z in B] + [0])
    assert WB <= triB <= mu * DeltaB, "TR_B"
    # (P)
    checked_P = False
    if kA >= 3 and kB >= 3:
        lhs = L * (kA - 2) * (kB - 2)
        rhs = ((p - kA) * (q - kB) - Mii + n + 1) * (kA - 2) * (kB - 2) + 2 * WA * (kB - 2) + 2 * WB * (kA - 2)
        assert lhs <= rhs, "P"
        checked_P = True
    # (D) independent-set lemma, side A, beta = 1/2
    k = len(actA)
    if k:
        nonedges = k * (k - 1) // 2 - eA
        alpha_bd = 0.5 + math.sqrt(0.25 + 2 * nonedges)
        nu = {u: (k - 1) - len(nbA[u]) for u in actA}
        big = [v for v in B if 2 * len({w for w in actA if (w, v) in U}) >= k]
        assert len(big) * k <= 2 * mu
        for v in B:
            Lv = {u for (u, x) in live if x == v and u in actA}
            for u1 in Lv:
                assert not (nbA[u1] & Lv), "Lambda_v independent"
            assert len(Lv) <= alpha_bd + 1e-9
            Tv = {w for w in actA if (w, v) in U}
            if 2 * len(Tv) < k:
                for u in Lv:
                    assert nu[u] >= k - len(Tv) - 1
        Z = [u for u in actA if 2 * nu[u] >= k - 2]
        if k > 2:
            assert len(Z) * (k - 2) <= 4 * nonedges
        TA_small = sum(1 for (u, v) in live if u in actA and v not in big)
        TA_big = TA - TA_small
        assert TA_big <= len(big) * alpha_bd + 1e-9
        assert TA_small <= len(Z) * RA
    return checked_P


if __name__ == "__main__":
    T, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    cp = sum(trial(rng) for _ in range(T))
    print(f"# lemma_check: {T} trials (seed {seed}) passed; Lemma P exercised in {cp}")
