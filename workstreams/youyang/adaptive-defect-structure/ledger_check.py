"""Exact replay of the finite ledger (Theorem L of MULTI_RECTANGLE.md) on random
chronologies.  For H = K_{p,q} - M and a random order pi (prefix H, then a random
interleaving of all fills and internal edges, or structured orders) it checks
  (L1) Q_H(pi) = pq(pq+1)/2 - m(m+1)/2 - sum_fills Dead_f + sum_int L_i
  (L2) L_i = (p-kA)(q-kB) - |M cap IxI| - S_i + T_A + E_B   with S_i >= 0
  (L3) sum_int (p-kA)(q-kB) <= S*(p,q)  and  Q_H(pi) <= Q*(H) (exact DP, small cases)
Usage: python3 ledger_check.py trials seed"""
import sys, random
from common import kappa, Sstar, qstar_batch, bip_edges


def run(rng, with_dp):
    p = rng.randint(2, 4 if with_dp else 8); q = rng.randint(p, 5 if with_dp else 9); n = p + q
    A = list(range(p)); B = list(range(p, n))
    M = {(u, v) for u in A for v in B if rng.random() < rng.choice([0.1, 0.25])}
    if with_dp and len(M) > 4:
        M = set(list(M)[:4])
    H = [(u, v) for u in A for v in B if (u, v) not in M]
    fills = sorted(M)
    internal = [(u, w) for i, u in enumerate(A) for w in A[i + 1:]] + [(v, z) for i, v in enumerate(B) for z in B[i + 1:]]
    style = rng.randint(0, 2)
    suffix = [("f", e) for e in fills] + [("i", e) for e in internal]
    if style == 0:
        rng.shuffle(suffix)
    elif style == 1:   # fills first, internal random
        rng.shuffle(internal); suffix = [("f", e) for e in fills] + [("i", e) for e in internal]
    else:              # fills delayed to random late positions
        rng.shuffle(internal); suffix = [("i", e) for e in internal]
        for e in fills: suffix.insert(rng.randint(len(suffix) // 2, len(suffix)), ("f", e))
    adj = {v: set() for v in range(n)}
    for u, v in H: adj[u].add(v); adj[v].add(u)
    h, m = len(H), len(M)
    Hs = set(H)
    def live():
        return [(u, v) for (u, v) in H if not (adj[u] & adj[v])]
    Q = h * (h + 1) // 2
    dead_sum = 0; int_sum = 0; path_sum = 0
    eA = eB = 0
    for kind, (u, v) in suffix:
        adj[u].add(v); adj[v].add(u)
        if kind == "i":
            if u < p: eA += 1
            else: eB += 1
        Lst = live(); L = len(Lst)
        Q += L
        if kind == "f":
            dead_sum += h - L
        else:
            kA, kB = kappa(eA), kappa(eB)
            actA = {x for x in A if any(w < p for w in adj[x])}
            actB = {x for x in B if any(z >= p for z in adj[x])}
            IA, IB = set(A) - actA, set(B) - actB
            gA, gB = len(actA) - kA, len(actB) - kB
            assert gA >= 0 and gB >= 0
            S = gA * len(IB) + gB * len(IA) + gA * gB
            assert S == (p - kA) * (q - kB) - len(IA) * len(IB)
            Mii = sum(1 for (x, y) in M if x in IA and y in IB)
            TA = sum(1 for (x, y) in Lst if x in actA)
            EB = sum(1 for (x, y) in Lst if x in IA and y in actB)
            assert L == (p - kA) * (q - kB) - Mii - S + TA + EB, "L2"
            int_sum += L; path_sum += (p - kA) * (q - kB)
    rhs = p * q * (p * q + 1) // 2 - m * (m + 1) // 2 - dead_sum + int_sum
    assert Q == rhs, "L1"
    assert path_sum <= Sstar(p, q), "L3 path"
    if with_dp:
        Qs = qstar_batch([(n, H, None)])[0][0]
        assert Q <= Qs, "L3 dp"
    return True


if __name__ == "__main__":
    T, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    for t in range(T):
        run(rng, with_dp=(t % 10 == 0))
    print(f"# ledger_check: {T} random chronologies (seed {seed}) passed; {T//10} also compared with exact Q*")
