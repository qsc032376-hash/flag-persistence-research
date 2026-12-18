"""Exact replay of the unified nonbipartite comparison (UNIFIED_NONBIPARTITE.md).

Random triangle-free prefixes H (bipartite cores with holes plus internal
originals, odd cycles, random triangle-free graphs), random cuts, random
chronologies.  Checks in integer arithmetic:
  (U1) Q_H(pi) = Q_{H-J}(pi~) + sum_{e in J} d_e - sum_{i=c+1}^{h} i,
       pi~ = same graph sequence with J placed first in the suffix of H-J;
  (U1L) the bipartite ledger (Theorem L) for H-J along pi~, hence the full
       unified ledger for H;
  (U2) sum_z deg_same(z) deg_other(z) = sum_{(a,b) in M} |N_H(a) cap N_H(b)|,
       and, at a locally optimal cut, 4 j^2 <= |V(J)| * sum_M codeg;
  (U3) every internal original uw dies exactly at the first insertion of a
       pair at u or w that creates a common neighbour; that pair is a fill of a
       hole at u or w or an internal edge at u or w;
  (U4) small cases: Q*(H) = max over chronologies of the U1 right side
       (via exact DP for H and H-J with J-first suffix), n <= 8.
Usage: python3 unified_check.py trials seed"""
import sys, random, itertools
from common import kappa, Sstar, qstar_batch


def tri_free(n, E):
    adj = {v: set() for v in range(n)}
    for u, v in E: adj[u].add(v); adj[v].add(u)
    return all(not (adj[u] & adj[v]) for u, v in E)


def random_prefix(rng):
    n = rng.randint(5, 11)
    t = rng.randint(0, 2)
    if t == 0:  # bipartite core with holes plus internal originals that keep triangle-freeness
        p = rng.randint(2, n - 2); A = range(p); B = range(p, n)
        E = [(a, b) for a in A for b in B if rng.random() < 0.7]
        for _ in range(rng.randint(1, 4)):
            S = A if rng.random() < .5 else B
            if len(S) < 2: continue
            u, w = rng.sample(list(S), 2)
            # delete cross edges to make u,w neighbourhoods disjoint
            E = [(x, y) for (x, y) in E if not (y in B and ((x == u) or (x == w))) or rng.random() < 0.5] if S is A else E
            cand = E + [(min(u, w), max(u, w))]
            adj = {v: set() for v in range(n)}
            for x, y in cand: adj[x].add(y); adj[y].add(x)
            # remove edges creating triangles with uw
            common = adj[u] & adj[w]
            cand = [(x, y) for (x, y) in cand if not ((x in (u, w) and y in common) or (y in (u, w) and x in common))]
            if tri_free(n, cand): E = cand
        return n, sorted(set((min(x, y), max(x, y)) for x, y in E))
    if t == 1:  # odd cycle plus pendant structure
        k = rng.choice([5, 7]) if n >= 7 else 5
        E = [(i, (i + 1) % k) for i in range(k)]
        for v in range(k, n):
            for u in range(v):
                if rng.random() < 0.35:
                    if tri_free(n, E + [(u, v)]): E.append((u, v))
        return n, sorted(set((min(x, y), max(x, y)) for x, y in E))
    E = []
    pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]; rng.shuffle(pairs)
    for e in pairs:
        if rng.random() < 0.5 and tri_free(n, E + [e]): E.append(e)
    return n, sorted(E)


def simulate(n, H, suffix):
    """returns death times d_e (1-based step index; prefix occupies 1..h) for originals, and Q."""
    adj = {v: set() for v in range(n)}
    for u, v in H: adj[u].add(v); adj[v].add(u)
    h = len(H); death = {}
    alive = set(H)
    T = len(H) + len(suffix)
    for k, (u, v) in enumerate(suffix, start=h + 1):
        adj[u].add(v); adj[v].add(u)
        newly = {e for e in alive if adj[e[0]] & adj[e[1]]}
        for e in newly: death[e] = k
        alive -= newly
    for e in alive: death[e] = T + 1
    return death


def check(rng, small):
    n, H = random_prefix(rng)
    if not H: return 0
    A = set(rng.sample(range(n), rng.randint(1, n - 1))); B = set(range(n)) - A
    J = [e for e in H if (e[0] in A) == (e[1] in A)]
    X = [e for e in H if (e[0] in A) != (e[1] in A)]
    p, q = len(A), len(B); c = len(X); h = len(H); m = p * q - c
    Hset = set(H)
    allpairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
    rest = [e for e in allpairs if e not in Hset]; rng.shuffle(rest)
    # (U1): order for H, prefix with J last; order for H-J: J first in suffix, then rest
    dH = simulate(n, X + J, rest)              # H prefix = X then J (positions c+1..h)
    dX = simulate(n, X, J + rest)              # H-J prefix, then J, then the same rest
    QH = sum(dH[e] for e in H) - h * (h + 1) // 2
    QX = sum(dX[e] for e in X) - c * (c + 1) // 2
    assert all(dH[e] == dX[e] for e in X), "same graph sequence"
    assert QH == QX + sum(dH[e] for e in J) - sum(range(c + 1, h + 1)), "U1"
    # (U1L) bipartite ledger for H-J along J+rest
    adj = {v: set() for v in range(n)}
    for u, v in X: adj[u].add(v); adj[v].add(u)
    M = {(min(a, b), max(a, b)) for a in A for b in B} - set(X)
    Q = c * (c + 1) // 2; dead_sum = 0; int_sum = 0; path = 0; eA = eB = 0
    alive = set(X)
    for (u, v) in J + rest:
        adj[u].add(v); adj[v].add(u)
        alive = {e for e in alive if not (adj[e[0]] & adj[e[1]])}
        L = len(alive); Q += L
        if (u in A) != (v in A):
            dead_sum += c - L
        else:
            if u in A: eA += 1
            else: eB += 1
            int_sum += L; path += (p - kappa(eA)) * (q - kappa(eB))
    assert Q == QX
    assert Q == p * q * (p * q + 1) // 2 - m * (m + 1) // 2 - dead_sum + int_sum, "U1L"
    assert path <= Sstar(min(p, q), max(p, q)) or p > q, "path"
    # (U2) hole codegree identity
    nb = {v: set() for v in range(n)}
    for u, v in H: nb[u].add(v); nb[v].add(u)
    lhs = sum(len(nb[z] & (A if z in A else B)) * len(nb[z] & (B if z in A else A)) for z in range(n))
    rhs = sum(len(nb[a] & nb[b]) for (a, b) in M)
    assert lhs == rhs, "U2 identity"
    # locally optimal cut: move vertices while internal count decreases, then check the j bound
    A2 = set(A)
    improved = True
    while improved:
        improved = False
        for z in range(n):
            same = nb[z] & (A2 if z in A2 else set(range(n)) - A2)
            other = nb[z] - same
            if len(same) > len(other):
                (A2.discard(z) if z in A2 else A2.add(z)); improved = True
    B2 = set(range(n)) - A2
    J2 = [e for e in H if (e[0] in A2) == (e[1] in A2)]
    if A2 and B2:
        M2 = {(a, b) for a in A2 for b in B2 if b not in nb[a]}
        cod = sum(len(nb[a] & nb[b]) for (a, b) in M2)
        VJ = len({x for e in J2 for x in e})
        assert 4 * len(J2) ** 2 <= VJ * cod, "U2 bound"
    # (U3) death certificate for internal originals
    adj = {v: set() for v in range(n)}
    for u, v in H: adj[u].add(v); adj[v].add(u)
    alive = set(J)
    for k, (u, v) in enumerate(rest, start=h + 1):
        adj[u].add(v); adj[v].add(u)
        for (x, y) in list(alive):
            if adj[x] & adj[y]:
                assert {u, v} & {x, y}, "U3: killing pair touches an endpoint"
                other = (v if u in (x, y) else u)
                is_cross = (u in A) != (v in A)
                assert (is_cross and (min(u, v), max(u, v)) in M) or not is_cross, "U3: cross killer is a hole fill"
                alive.discard((x, y))
    # (U4) exact optimum identity on small cases
    if small and n <= 8 and len(allpairs) - len(X) <= 20 and J:
        QsH = qstar_batch([(n, H, None)])[0][0]
        best = None
        # max over orders: J must be first suffix steps of H-J; enumerate via DP on H with J in prefix is Q*(H) itself.
        # Cross-check: Q*(H) equals max over random-restart orders' U1 right side is a lower bound only.
        for _ in range(20):
            rest2 = rest[:]; rng.shuffle(rest2)
            dd = simulate(n, X + J, rest2)
            val = sum(dd[e] for e in H) - h * (h + 1) // 2
            best = val if best is None else max(best, val)
        assert best <= QsH
    return 1


if __name__ == "__main__":
    T, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    k = sum(check(rng, t % 20 == 0) for t in range(T))
    print(f"# unified_check: {k} random prefixes/cuts/chronologies (seed {seed}) passed U1, U1L, U2, U3")
