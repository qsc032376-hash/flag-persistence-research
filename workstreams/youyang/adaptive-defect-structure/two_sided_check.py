"""Exact audit of the two-sided capacity theorem TC (TWO_SIDED_CAPACITY.md).

Finite forms checked on random structured states (no caps of any kind):
 (W)  per-witness capacity: for every witness v and Lambda_v (independent,
      N(Lambda_v) inside T_v = N_U(v) cap Act):
        |Lambda_v| <= g + 2 + sqrt(2 (g+1) t_v) + 2 t_v
 (S)  set capacity: |S| <= g + 2 + sqrt(2 sigma_S) for every S inside Act
 (TC) Res_iso_B = E_B - g_B I_A <= 2 I_A + sqrt(2 (g_B+1) I_A mu_2) + 2 mu_2 + ... (finite slack 2 I_A)
      Res_iso_A = T_A^I - g_A I_B <= 2 I_B + sqrt(2 (g_A+1) I_B mu_1) + 2 mu_1
 (SH) sharpness family T-Lambda: Res_iso_B / sqrt(2 g_B I_A mu_2) -> 1 and Res/mu unbounded.
Usage: python3 two_sided_check.py trials seed"""
import sys, random, math
from lemma_check import rand_internal, kappa


def state(rng):
    p = rng.randint(3, 12); q = rng.randint(3, 12); n = p + q
    A = list(range(p)); B = list(range(p, n))
    M = set()
    for _ in range(rng.randint(1, 4)):  # rectangles, some with macroscopic sides (no caps)
        X = rng.sample(A, rng.randint(1, p)); Y = rng.sample(B, rng.randint(1, q))
        M |= {(u, v) for u in X for v in Y}
    H = {(u, v) for u in A for v in B} - M
    F = {c for c in M if rng.random() < rng.random()}
    U = M - F
    GA = rand_internal(rng, A); GB = rand_internal(rng, B)
    adj = {v: set() for v in range(n)}
    for (u, v) in H | F | GA | GB: adj[u].add(v); adj[v].add(u)
    return p, q, n, A, B, M, H, U, GA, GB, adj


def check(rng):
    p, q, n, A, B, M, H, U, GA, GB, adj = state(rng)
    live = {(u, v) for (u, v) in H if not (adj[u] & adj[v])}
    nbA = {u: {w for w in adj[u] if w < p} for u in A}
    nbB = {v: {z for z in adj[v] if z >= p} for v in B}
    actA = {u for u in A if nbA[u]}; actB = {v for v in B if nbB[v]}
    IA = set(A) - actA; IB = set(B) - actB
    gA = len(actA) - kappa(len(GA)); gB = len(actB) - kappa(len(GB))
    ok = 0
    for side, act, nb, g in ((0, actA, nbA, gA), (1, actB, nbB, gB)):
        # per-witness capacity
        witnesses = B if side == 0 else A
        for w in witnesses:
            Lam = {x for x in act if ((x, w) if side == 0 else (w, x)) in live}
            if not Lam: continue
            T = {x for x in act if ((x, w) if side == 0 else (w, x)) in U}
            for x in Lam:
                assert not (nb[x] & Lam) and nb[x] <= T, "witness structure"
            assert len(Lam) <= g + 2 + math.sqrt(2 * (g + 1) * len(T)) + 2 * len(T) + 1e-9, ("W", side)
            ok += 1
        # set capacity on random subsets
        for _ in range(3):
            S = set(rng.sample(sorted(act), rng.randint(0, len(act)))) if act else set()
            sig = sum(len(nb[x]) for x in S)
            assert len(S) <= g + 2 + math.sqrt(2 * sig) + 1e-9, ("S", side)
    # iso residuals
    EB = sum(1 for (u, v) in live if u in IA and v in actB)
    mu2 = sum(1 for (u, z) in U if u in IA and z in actB)
    assert EB - gB * len(IA) <= 2 * len(IA) + math.sqrt(2 * (gB + 1) * len(IA) * mu2) + 2 * mu2 + 1e-9, "TC B"
    TAI = sum(1 for (u, v) in live if u in actA and v in IB)
    mu1 = sum(1 for (w, v) in U if w in actA and v in IB)
    assert TAI - gA * len(IB) <= 2 * len(IB) + math.sqrt(2 * (gA + 1) * len(IB) * mu1) + 2 * mu1 + 1e-9, "TC A"
    # (AA) both endpoints active
    C = {v for (u, v) in live if u in actA and v in actB}
    TAL = sum(1 for (u, v) in live if u in actA and v in actB)
    mu3 = sum(1 for (w, z) in U if w in actA and z in actB)
    sigC = sum(len(nbB[v]) for v in C)
    kB = len(actB)
    assert sigC <= kB * mu3, "AA sigma(C)"
    assert len(C) <= gB + 2 + math.sqrt(2 * sigC) + 1e-9, "AA |C|"
    assert TAL <= len(C) * (gA + 2) + math.sqrt(2 * (gA + 1) * len(C) * mu3) + 2 * mu3 + 1e-9, "AA T"
    return ok


def sharpness():
    """T-Lambda family: A = A0 (clique) + IA; B = T + Lam + IB; B internal = complete bipartite T-Lam;
    holes IA x T unfilled.  Returns rows (t, l, Res, mu, sqrt(2 gB IA mu))."""
    rows = []
    for t, l in [(1, 8), (1, 32), (1, 128), (2, 128), (1, 512), (4, 512)]:
        a0, ia, ib = 4, 10, 5
        p = a0 + ia; q = t + l + ib; n = p + q
        A0 = range(a0); IAset = range(a0, p); T = range(p, p + t); Lam = range(p + t, p + t + l)
        eB = t * l; kB = t + l; gB = kB - kappa(eB)
        # live pairs: u in IA with v in Lam (witness T unfilled) and v in IB; dead for A0
        # direct simulation of the state (exact live count)
        adj = {v: set() for v in range(n)}
        H = [(u, v) for u in range(p) for v in range(p, n) if not (u in IAset and v in T)]
        for u, v in H: adj[u].add(v); adj[v].add(u)
        for i in A0:
            for j in A0:
                if i < j: adj[i].add(j); adj[j].add(i)
        for x in T:
            for y in Lam: adj[x].add(y); adj[y].add(x)
        EB = sum(1 for (u, v) in H if u in IAset and v >= p + t and not (adj[u] & adj[v]) and adj[v] & set(range(p, n)))
        assert EB == ia * l, (EB, ia * l)
        Res = EB - gB * ia
        mu = ia * t
        bound = math.sqrt(2 * gB * ia * mu) + 2 * mu
        rows.append((t, l, Res, mu, round(Res / mu, 2), round(Res / math.sqrt(2 * gB * ia * mu), 3), Res <= 2 * ia + math.sqrt(2 * (gB + 1) * ia * mu) + 2 * mu))
    return rows


if __name__ == "__main__":
    T, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    w = sum(check(rng) for _ in range(T))
    print(f"# two_sided_check: {T} random cap-free states (seed {seed}), {w} witness sets: W, S, TC-A, TC-B, AA hold")
    print("# sharpness (t, l, Res, mu, Res/mu, Res/sqrt(2 gB IA mu), TC holds):")
    for r in sharpness(): print("#  ", r)
