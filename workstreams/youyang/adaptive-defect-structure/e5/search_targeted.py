"""Targeted witnesses: pick a random unresolved box, solve template weights so that (h, sigma)
hits a random point of the box's (h, sigma) range, then sample many partitions.
Exact verification as in search_focused.py.  Usage: search_targeted.py name tries seed nparts"""
import random, sys, json, gzip
from fractions import Fraction as Fr
import search_focused as SF
from witness import params
from locate import boxes_containing
from e5common import load, cell, N, H0

def main(name, tries, seed, nparts):
    rng = random.Random(seed)
    codes, ax, keys, shape = load(name)
    cur = gzip.decompress(open(f"e5_{name}.codes.gz", "rb").read()).decode()
    todo = [i for i, c in enumerate(cur) if c == '?']
    seen = {}; viol = []; solved = 0
    for _ in range(tries):
        b = cell(rng.choice(todo), ax, keys, shape)
        hl, hr = max(b[2][0], int(H0*N)) if name == "global" else b[2][0], b[2][1]
        if hl > hr: continue
        SF.HC = rng.uniform(hl, hr)/N; SF.SC = rng.uniform(*b[3])/N
        adj = SF.template(rng)
        W = None
        try:
            W = solve(adj, rng)
        except (OverflowError, ZeroDivisionError):
            W = None
        if W is None: continue
        solved += 1
        for _ in range(nparts):
            part = [SF.rpart(rng) for _ in W]
            p = params(adj, W, part)
            if name == "global" and p["h"] < H0: continue
            for bb in boxes_containing(p, name == "focused"):
                if codes[bb] != '?': viol.append(bb)
                elif cur[bb] == '?' and bb not in seen:
                    seen[bb] = dict(adj=adj, w=[str(v) for v in W], part=[[str(v) for v in r] for r in part])
    print(f"{name}: tries {tries}, solved {solved}: new witnesses {len(seen)} of {len(todo)}; PR9 violations {len(viol)}")
    json.dump(dict(seen={str(k): v for k, v in seen.items()}, violations=viol[:50]), open(f"wit_{name}_t{seed}.json", "w"))

def solve(adj, rng):
    # same Newton scheme, but the exact window is the target +- 3e-11 (rounding slack only)
    t = len(adj)
    base = [rng.gauss(0, 1) for _ in range(t)]; base[-1] -= 3
    d = [(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(t)]
    z, s = 0.0, 0.0
    for _ in range(40):
        w = SF.weights(base, d, z, s); h, sg = SF.hs(adj, w)
        F = (h-SF.HC, sg-SF.SC)
        if abs(F[0]) < 1e-13 and abs(F[1]) < 1e-13: break
        e = 1e-7
        h1, s1 = SF.hs(adj, SF.weights(base, d, z+e, s)); h2, s2 = SF.hs(adj, SF.weights(base, d, z, s+e))
        J = [[(h1-h)/e, (h2-h)/e], [(s1-sg)/e, (s2-sg)/e]]
        det = J[0][0]*J[1][1]-J[0][1]*J[1][0]
        if abs(det) < 1e-14: return None
        z -= (F[0]*J[1][1]-F[1]*J[0][1])/det; s -= (J[0][0]*F[1]-J[1][0]*F[0])/det
        if abs(z) > 30 or abs(s) > 30: return None
    w = SF.weights(base, d, z, s)
    if abs(SF.hs(adj, w)[0]-SF.HC) > 1e-9: return None
    den = 10**12
    Wt = [Fr(round(v*den), den) for v in w[:-1]]; Wt.append(1 - sum(Wt))
    if min(Wt) <= 0: return None
    return Wt

if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
