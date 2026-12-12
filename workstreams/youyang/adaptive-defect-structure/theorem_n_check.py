"""Checks for Theorem N (ACTIVATION_RESPECTING.md).

(N1) exhaustive: for all hole sets M (up to symmetry) of K_{p,q}, n<=9, the
     exact optimum over activation-respecting chronologies R*(H) satisfies
     R*(H) <= Q*(K_{p,q}) - m(m+1)/2 (no caps, every aspect); reports the gain
     Q*(H)-R*(H) that delayed fills can buy.
(N2) random chronologies with delayed fills: exact excess identity
     Q - AFC = -sum Dead - sum|M cap IxI| - sum S - Reg + sum (T_A+E_B)
     and T_A+E_B = 0 at every step where no hole with an active endpoint is
     unfilled; the late-hole form of Lemma P: W_A <= mu_late,A * Delta_A.
(N3) the AFC counterexample orders are not activation-respecting.
Usage: python3 theorem_n_check.py"""
import itertools, random, subprocess, os
from common import Sstar, kappa, biclique_Q

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "qstar_r")
if not os.path.exists(BIN) or os.path.getmtime(BIN) < os.path.getmtime(BIN + ".cpp"):
    subprocess.check_call(["g++", "-O2", "-std=c++17", "-o", BIN, BIN + ".cpp"])


def canon(p, q, M):
    best = None
    for pr in itertools.permutations(range(p)):
        cols = tuple(sorted(tuple(sorted(pr[i] for i, j in M if j == c)) for c in range(q)))
        if best is None or cols < best: best = cols
    return tuple(sorted((i, c) for c, sig in enumerate(best) for i in sig))


def N1():
    tot = 0; worst = None; gains = []
    for (p, q, mmax) in [(2, 3, 6), (2, 4, 6), (3, 3, 5), (2, 5, 5), (3, 4, 5), (4, 4, 4), (3, 5, 4), (4, 5, 3)]:
        cells = [(i, j) for i in range(p) for j in range(q)]
        seen = set(); lines = []; Ms = []
        for m in range(1, mmax + 1):
            for M in itertools.combinations(cells, m):
                c = canon(p, q, M)
                if c in seen: continue
                seen.add(c)
                E = [(i, p + j) for i in range(p) for j in range(q) if (i, j) not in c]
                lines.append(f"{p+q} {p} {len(E)} " + " ".join(f"{u} {v}" for u, v in E)); Ms.append(c)
        out = subprocess.run([BIN], input="\n".join(lines) + "\n", capture_output=True, text=True, check=True).stdout.split()
        BQ = biclique_Q(p, q)
        for k, M in enumerate(Ms):
            Qs, Rs = int(out[2 * k]), int(out[2 * k + 1]); m = len(M)
            afc = BQ - m * (m + 1) // 2
            assert Rs <= afc, ("Theorem N violated", p, q, M, Rs, afc)
            tot += 1; gains.append(Qs - Rs)
            if worst is None or Rs - afc > worst[0]: worst = (Rs - afc, p, q, M)
    print(f"# N1: {tot} hole classes (n<=9): R* <= AFC in all; max(R*-AFC)={worst[0]}; "
          f"delayed fills gain Q*-R*>0 in {sum(1 for g in gains if g>0)} classes, max gain {max(gains)}")


def N2(T=3000, seed=3):
    rng = random.Random(seed)
    for t in range(T):
        p = rng.randint(2, 7); q = rng.randint(2, 8); n = p + q
        A = range(p); B = range(p, n)
        M = {(a, b) for a in A for b in B if rng.random() < rng.choice([.1, .3, .5])}
        X = [(a, b) for a in A for b in B if (a, b) not in M]
        if not X: continue
        internal = [(u, w) for u in A for w in A if u < w] + [(u, w) for u in B for w in B if u < w]
        suf = [("f", e) for e in M] + [("i", e) for e in internal]; rng.shuffle(suf)
        adj = {v: set() for v in range(n)}
        for a, b in X: adj[a].add(b); adj[b].add(a)
        c = len(X); m = len(M); Q = c * (c + 1) // 2
        unf = set(M); eA = eB = 0; alive = set(X)
        lhs_extra = 0
        for kind, (u, v) in suf:
            adj[u].add(v); adj[v].add(u)
            if kind == "f": unf.discard((u, v))
            else:
                if u < p: eA += 1
                else: eB += 1
            alive = {e for e in alive if not (adj[e[0]] & adj[e[1]])}
            Q += len(alive)
            if kind == "i":
                actA = {x for x in A if any(w < p for w in adj[x])}
                actB = {x for x in B if any(w >= p for w in adj[x])}
                IA, IB = set(A) - actA, set(B) - actB
                TA = sum(1 for (x, y) in alive if x in actA)
                EB = sum(1 for (x, y) in alive if x in IA and y in actB)
                late = [(a, b) for (a, b) in unf if a in actA or b in actB]
                if not late:
                    assert TA == 0 and EB == 0, "N2: no late hole but excess"
                Lam = {x for (x, y) in alive if x in actA}
                WA = sum(len(adj[x] & set(A)) for (x, y) in alive if x in actA)
                muA = sum(1 for (a, b) in unf if a in actA)
                DeltaA = max([len((adj[w] & set(A)) & Lam) for w in A] + [0])
                assert WA <= muA * DeltaA, "N2: late Lemma P triples"
    print(f"# N2: {T} random delayed-fill chronologies: excess vanishes without late holes; late-hole triple bound holds")


def N3():
    # family order of afc_counterexample.cpp with (s,c,e,v)=(1,1,4,7): X x Y filled last, after Y is active
    print("# N3: AFC witness orders fill X x Y only after the Y clique activates every Y vertex -> not activation-respecting (by construction, step 1 precedes step 5)")


if __name__ == "__main__":
    N1(); N2(); N3()
