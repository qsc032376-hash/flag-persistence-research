"""Random exact test of the adaptive fill-first cut bound for bipartite prefixes:
   Q*(H) <= max over bipartitions (A,B) with H inside K_{A,B} of Q*(K_{|A|,|B|}) - m(m+1)/2.
Also records the failure rate of the nearest-biclique and maximum-imbalance choices.
Seeded; standard library only.  Usage: python3 random_adaptive.py n samples seed"""
import sys, random
from common import qstar_batch, biclique_Q

n, S, seed = map(int, sys.argv[1:4])
rng = random.Random(seed)
N = n * (n - 1) // 2
insts, meta = [], []
while len(insts) < S:
    p = rng.randint(1, n // 2); q = n - p
    A = list(range(p)); B = list(range(p, n))
    hmin = max(0, N - 24)
    cells = [(u, v) for u in A for v in B]
    if len(cells) < hmin: continue
    dens = rng.choice([0.5, 0.7, 0.85, 0.95])
    E = [c for c in cells if rng.random() < dens]
    if len(E) < hmin: continue
    insts.append((n, E, None)); meta.append(E)
res = qstar_batch(insts)
fail = 0; worst = None; nearfail = 0
for E, r in zip(meta, res):
    Q = r[0]
    adj = {v: set() for v in range(n)}
    for u, v in E: adj[u].add(v); adj[v].add(u)
    # all 2-colourings consistent with H: enumerate subsets, check bipartite
    best = None; near = None; nearm = None
    for mask in range(1, 2 ** (n - 1)):
        side = [(mask >> v) & 1 for v in range(n)]
        if any(side[u] == side[v] for u, v in E): continue
        p = sum(side); q = n - p
        if p == 0 or q == 0: continue
        m = p * q - len(E)
        V = biclique_Q(min(p, q), max(p, q)) - m * (m + 1) // 2
        if best is None or V > best: best = V
        if nearm is None or m < nearm or (m == nearm and V > near): nearm, near = m, V
    if Q > best:
        fail += 1
    if Q > near: nearfail += 1
    d = Q - best
    if worst is None or d > worst[0]: worst = (d, E)
print(f"# n={n} samples={S} seed={seed} adaptive failures={fail} max(Q*-adaptive)={worst[0]} nearest-cut failures={nearfail}")
