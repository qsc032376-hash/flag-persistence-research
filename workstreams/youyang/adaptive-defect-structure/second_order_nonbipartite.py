"""Exact checks for LXXIV (SECOND_ORDER_NONBIPARTITE.md).

(1) Embedding identity (Theorem E): for any triangle-free H, any G subset of H and any
    suffix order pi of the non-edges of H,
      Q_H(pi) = Q_{H-G}(G,pi) + g(g+1)/2 + sum_{f in pi} #{alive G-originals after f}.
    Checked on random graphs and orders.
(2) Fill-kill game (Theorem F, discrete form): exact minimum loss over ALL orders
    (subset DP) is >= kappa * D'(D'+1)/2.
(3) Rational evaluation of the face constants (Theorem C) from the certified
    enclosures of alpha_* and B_*.
Usage: python3 second_order_nonbipartite.py"""
import itertools, random
from fractions import Fraction as Fr


def Q_order(n, H, suffix):
    adj = [set() for _ in range(n)]
    for u, v in H: adj[u].add(v); adj[v].add(u)
    alive = {frozenset(e) for e in H}
    h = len(H); tot = h * (h + 1) // 2; trace = []
    for u, v in suffix:
        for w in adj[u] & adj[v]:
            alive.discard(frozenset((u, w))); alive.discard(frozenset((v, w)))
        adj[u].add(v); adj[v].add(u)
        tot += len(alive); trace.append(set(alive))
    return tot, trace


def tf_random(n, p, rng):
    E = []
    adj = [set() for _ in range(n)]
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]; rng.shuffle(pairs)
    for i, j in pairs:
        if rng.random() < p and not (adj[i] & adj[j]):
            E.append((i, j)); adj[i].add(j); adj[j].add(i)
    return E


def check_embedding(trials=3000, seed=11):
    rng = random.Random(seed)
    for _ in range(trials):
        n = rng.randint(4, 10); H = tf_random(n, 0.5, rng)
        if not H: continue
        G = [e for e in H if rng.random() < 0.35]; Hm = [e for e in H if e not in G]
        Hs = set(H)
        rest = [(i, j) for i in range(n) for j in range(i + 1, n) if (i, j) not in Hs]; rng.shuffle(rest)
        qH, tr = Q_order(n, H, rest)
        Gp = list(G); rng.shuffle(Gp)
        qHm, _ = Q_order(n, Hm, Gp + rest)
        g = len(G); Gs = {frozenset(e) for e in G}
        assert qH == qHm + g * (g + 1) // 2 + sum(len(s & Gs) for s in tr), "embedding identity"
    print(f"# E: embedding identity exact on {trials} random (H, G, order) triples")


def fill_game(k, R, cols):
    """roots 0..k-1, root graph R (set of frozensets), cols = list of owner sets.
    returns exact min loss, kappa, D'"""
    nb = [set() for _ in range(k)]
    for e in R:
        u, v = tuple(e); nb[u].add(v); nb[v].add(u)
    ev = [(z, w) for w, O in enumerate(cols) for z in range(k) if z not in O]
    orig = [(z, w) for w, O in enumerate(cols) for z in O]
    kills = []
    for (z, w) in ev:
        m = 0
        for i, (y, ww) in enumerate(orig):
            if ww == w and y in nb[z]: m |= 1 << i
        kills.append(m)
    E = len(ev); INF = 10 ** 9
    dp = [INF] * (1 << E); dp[0] = 0
    deadmask = [0] * (1 << E)
    for S in range(1 << E):
        if dp[S] == INF: continue
        for j in range(E):
            if S >> j & 1: continue
            T = S | 1 << j; dm = deadmask[S] | kills[j]; deadmask[T] = dm
            c = dp[S] + bin(dm).count("1")
            if c < dp[T]: dp[T] = c
    noniso = {z for z in range(k) if nb[z]}
    Dp = sum(1 for (y, w) in orig if y in noniso)
    kappa = None
    for O in cols:
        Oc = [z for z in O if z in noniso]
        for r in range(1, len(Oc) + 1):
            for U in itertools.combinations(Oc, r):
                NU = set().union(*(nb[z] for z in U))
                val = Fr(len(NU), len(U))
                kappa = val if kappa is None or val < kappa else kappa
    return dp[(1 << E) - 1], kappa, Dp


def check_fill_game(trials=250, seed=3):
    rng = random.Random(seed); tested = 0; tight = 0
    while tested < trials:
        k = rng.randint(3, 6)
        R = set()
        adj = [set() for _ in range(k)]
        for i, j in itertools.combinations(range(k), 2):
            if rng.random() < 0.5 and not (adj[i] & adj[j]):
                R.add(frozenset((i, j))); adj[i].add(j); adj[j].add(i)
        cols = []
        for _ in range(rng.randint(1, 4)):
            O = set()
            for z in rng.sample(range(k), k):
                if rng.random() < 0.6 and not (adj[z] & O): O.add(z)
            cols.append(O)
        E = sum(k - len(O) for O in cols)
        if E > 17 or E == 0: continue
        loss, kappa, Dp = fill_game(k, R, cols)
        if kappa is None: continue
        bound = kappa * Dp * (Dp + 1) / 2
        assert loss >= bound, ("fill-game bound", k, R, cols, loss, bound)
        tight += (loss == bound); tested += 1
    # the uniform C5 with one root per class and one column per maximum independent set
    C5 = {frozenset((i, (i + 1) % 5)) for i in range(5)}
    loss, kappa, Dp = fill_game(5, C5, [{i, (i + 2) % 5} for i in range(3)])
    assert kappa == Fr(3, 2)
    print(f"# F: discrete fill-kill game: exact minimum >= kappa*D'(D'+1)/2 on {tested} random instances "
          f"({tight} tight); C5 pair columns: loss {loss}, kappa {kappa}, D' {Dp}")


def constants():
    alo, ahi = Fr("0.4325840424700965"), Fr("0.4325840424700966")
    Blo, Bhi = Fr("0.0437272942214410"), Fr("0.0437272942214411")
    # face coefficient for uniform C_{2k+1}: a/2 - (k+1) a^2 / (2(2k+1))
    rows = []
    for k in (2, 3, 4, 10, 100):
        c = Fr(k + 1, 2 * (2 * k + 1))
        face_hi = ahi / 2 - c * alo ** 2
        face_lo = alo / 2 - c * ahi ** 2
        loss_lo = 6 * Blo - face_hi
        rows.append((2 * k + 1, float(face_lo), float(face_hi), float(loss_lo)))
    gap_indep = 6 * Blo - ahi / 2
    assert gap_indep > 0
    print(f"# C: 6B* - a/2 >= {float(gap_indep):.12f} (independent face loss; PR #7)")
    for (L, flo, fhi, lo) in rows:
        assert lo > float(gap_indep)
        print(f"# C: uniform C{L}: face P2 max in [{flo:.12f}, {fhi:.12f}], whole-graph face loss >= {lo:.12f}")
    # limit k -> inf : a/2 - a^2/4
    print(f"# C: odd-cycle limit: extra face loss >= a^2/4 >= {float(alo**2/4):.12f}")


if __name__ == "__main__":
    check_embedding(); check_fill_game(); constants()
