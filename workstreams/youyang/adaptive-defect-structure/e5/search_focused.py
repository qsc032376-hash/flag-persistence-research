"""Realizable witnesses for the focused ledger (h, sigma pinned to the LX window).
Template: random dense bipartite (or general triangle-free) template plus an isolated class.
Two scalar parameters (isolated mass z, mixing s along a random direction) are solved by
Newton in floats so that (h, sigma) hits the window centre; weights are then rationalised
(denominator 10^12) and every hit is verified exactly with Fractions."""
import random, sys, json
from fractions import Fraction as Fr
from witness import params, triangle_free
from locate import boxes_containing
from e5common import load

HC = (0.24007 + 0.24013)/2; SC = (0.007576368 + 0.007636368)/2

def hs(adj, w):
    t = len(w); f = [sum(w[j] for j in range(t) if adj[i][j]) for i in range(t)]
    h = sum(w[i]*f[i] for i in range(t))/2; return h, h - sum(w[i]*f[i]**2 for i in range(t))

def template(rng):
    if rng.random() < 0.8:
        ta, tb = rng.randint(1, 4), rng.randint(1, 4); t = ta+tb
        adj = [[0]*t for _ in range(t)]
        dens = rng.choice([1.0, 0.95, 0.9, 0.8, 0.7])
        for i in range(ta):
            for j in range(ta, t):
                if rng.random() < dens: adj[i][j] = adj[j][i] = 1
    else:
        t = rng.randint(3, 7)
        adj = [[0]*t for _ in range(t)]
        for i in range(t):
            for j in range(i+1, t):
                if rng.random() < 0.7:
                    adj[i][j] = adj[j][i] = 1
                    if not triangle_free(adj): adj[i][j] = adj[j][i] = 0
    # append an isolated class
    t = len(adj); adj = [r + [0] for r in adj] + [[0]*(t+1)]
    return adj

import math
def weights(base, d, z, s):
    v = [math.exp(min(50, b + z*d1 + s*d2)) for b, (d1, d2) in zip(base, d)]; tot = sum(v)
    return [vi/tot for vi in v]

def solve(adj, rng):
    t = len(adj)
    base = [rng.gauss(0, 1) for _ in range(t)]; base[-1] -= 3
    d = [(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(t)]
    z, s = 0.0, 0.0
    for _ in range(40):
        w = weights(base, d, z, s); h, sg = hs(adj, w)
        F = (h-HC, sg-SC)
        if abs(F[0]) < 1e-13 and abs(F[1]) < 1e-13: break
        e = 1e-7
        h1, s1 = hs(adj, weights(base, d, z+e, s)); h2, s2 = hs(adj, weights(base, d, z, s+e))
        J = [[(h1-h)/e, (h2-h)/e], [(s1-sg)/e, (s2-sg)/e]]
        det = J[0][0]*J[1][1]-J[0][1]*J[1][0]
        if abs(det) < 1e-14: return None
        dz = (F[0]*J[1][1]-F[1]*J[0][1])/det; ds = (J[0][0]*F[1]-J[1][0]*F[0])/det
        z -= dz; s -= ds
        if abs(z) > 30 or abs(s) > 30: return None
    w = weights(base, d, z, s)
    den = 10**12
    W = [Fr(round(v*den), den) for v in w[:-1]]; W.append(1 - sum(W))
    if min(W) <= 0: return None
    if min(W) < 0: return None
    h, sg = hs(adj, W)
    if not (Fr(24007, 100000) <= h <= Fr(24013, 100000) and Fr(7576368, 10**9) <= sg <= Fr(7636368, 10**9)):
        return None
    return W

def rpart(rng):
    r = rng.random()
    if r < 0.4: return [[1, 0, 0], [0, 1, 0], [0, 0, 1]][rng.randrange(3)]
    v = [rng.random() if rng.random() < 0.7 else 0 for _ in range(3)]
    if sum(v) == 0: v[0] = 1
    q = [Fr(round(1000*a/sum(v)), 1000) for a in v]; q[2] = 1 - q[0] - q[1]
    return q if q[2] >= 0 else [1, 0, 0]

if __name__ == "__main__":
    tries = int(sys.argv[1]); seed = int(sys.argv[2]); nparts = int(sys.argv[3])
    rng = random.Random(seed)
    codes, ax, keys, shape = load("focused")
    seen = {}; viol = []; solved = 0
    for _ in range(tries):
        adj = template(rng); W = solve(adj, rng)
        if W is None: continue
        solved += 1
        for _ in range(nparts):
            part = [rpart(rng) for _ in W]
            p = params(adj, W, part)
            for b in boxes_containing(p, True):
                if codes[b] != '?': viol.append(b)
                elif b not in seen:
                    seen[b] = dict(adj=adj, w=[str(v) for v in W], part=[[str(v) for v in r] for r in part])
    print(f"tries {tries}, solved {solved}: witnessed {len(seen)} of 57765 focused boxes; PR9 violations {len(viol)}")
    json.dump(dict(seen={str(k): v for k, v in seen.items()}, violations=viol[:50]), open(f"wit_focused_{seed}.json", "w"))
