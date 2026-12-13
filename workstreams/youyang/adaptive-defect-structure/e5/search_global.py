"""Random realizable witnesses for the global ledger: blow-ups of random triangle-free templates
(bipartite with holes, general triangle-free, odd cycles) with random X/Y/E partitions.
Float search, then exact Fraction verification of every newly witnessed box."""
import random, sys, json
BIP = 0.35
DENS = [1.0, 0.95, 0.85, 0.7, 0.5]
from fractions import Fraction as Fr
from witness import params, triangle_free
from locate import boxes_containing
from e5common import load

def rand_template(rng):
    kind = rng.random()
    if kind < BIP:                      # bipartite with holes
        ta, tb = rng.randint(1, 4), rng.randint(1, 4); t = ta+tb
        adj = [[0]*t for _ in range(t)]
        dens = rng.choice(DENS)
        for i in range(ta):
            for j in range(ta, t):
                if rng.random() < dens: adj[i][j] = adj[j][i] = 1
        return adj
    if kind < 0.5:                      # odd cycle C5 / C7, maybe with pendant classes
        L = rng.choice([5, 5, 7])
        adj = [[1 if (j-i) % L in (1, L-1) else 0 for j in range(L)] for i in range(L)]
        return adj
    t = rng.randint(2, 7)               # random triangle-free template
    while True:
        adj = [[0]*t for _ in range(t)]
        p = rng.random()
        for i in range(t):
            for j in range(i+1, t):
                if rng.random() < p:
                    adj[i][j] = adj[j][i] = 1
                    if not triangle_free(adj): adj[i][j] = adj[j][i] = 0
        return adj

def rand_simplex(rng, k, sparse=0.3):
    v = [rng.expovariate(1.0) if rng.random() > sparse else 0.0 for _ in range(k)]
    if sum(v) == 0: v[rng.randrange(k)] = 1.0
    s = sum(v); return [z/s for z in v]

def rationalize(v, den=10**6):
    r = [Fr(round(z*den), den) for z in v]
    r[-1] = 1 - sum(r[:-1])
    return r if r[-1] >= 0 else None

def search(samples, seed):
    rng = random.Random(seed)
    codes, ax, keys, shape = load("global")
    score = open("e5_global_score.codes", "rb").read().decode()
    target = {i for i, c in enumerate(score) if c == '?'}
    seen = {}; viol = []
    for it in range(samples):
        adj = rand_template(rng); t = len(adj)
        w = rationalize(rand_simplex(rng, t, 0.0))
        if w is None or min(w) <= 0: continue
        part = []
        for i in range(t):
            pr = rand_simplex(rng, 3, 0.6) if rng.random() < 0.7 else [[1, 0, 0], [0, 1, 0], [0, 0, 1]][rng.randrange(3)]
            q = rationalize(pr, 1000)
            if q is None: break
            part.append(q)
        if len(part) < t: continue
        p = params(adj, w, part)
        for b in boxes_containing(p, False):
            if codes[b] != '?':
                viol.append((b, codes[b], adj, [str(z) for z in w], [[str(z) for z in r] for r in part]))
            elif b in target and b not in seen:
                seen[b] = dict(adj=adj, w=[str(z) for z in w], part=[[str(z) for z in r] for r in part],
                               h=str(p["h"]), sigma=str(p["sigma"]))
    return seen, viol, target

if __name__ == "__main__":
    n = int(sys.argv[1]); seed = int(sys.argv[2])
    if len(sys.argv) > 3:
        BIP = float(sys.argv[3]); DENS = [1.0, 0.97, 0.93, 0.9, 0.85, 0.8]
    seen, viol, target = search(n, seed)
    print(f"samples {n}: witnessed {len(seen)} of {len(target)} remaining global boxes; PR9 violations {len(viol)}")
    json.dump(dict(seen={str(k): v for k, v in seen.items()}, violations=viol[:50]),
              open(f"wit_global_{seed}.json", "w"))
