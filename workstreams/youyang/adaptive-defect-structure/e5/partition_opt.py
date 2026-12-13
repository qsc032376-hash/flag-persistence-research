"""Partition optimiser for unresolved boxes: for a template blow-up whose (h, sigma) lies in the
box, optimise the X/Y/E partition (softmax logits per class) so that (x,y,D,P,kappa) lands
inside the box (shrunk by 2% for rounding slack); rationalise and verify exactly.
Usage: partition_opt.py name seed start step attempts"""
import sys, json, gzip, random, math
import numpy as np
from scipy.optimize import minimize
from fractions import Fraction as Fr
import search_focused as SF
from search_targeted import solve
from witness import params
from locate import boxes_containing
from e5common import load, cell, N, H0

def fparams(A, w, P):
    # A: adjacency (t x t) numpy, w: weights (t), P: partition fractions (t x 3)
    m = w[:, None]*P
    x, y, e = m[:, 0].sum(), m[:, 1].sum(), m[:, 2].sum()
    f = A @ w; h = (w*f).sum()/2
    c = m[:, 0] @ A @ m[:, 1]
    k = (m[:, 0] @ A @ m[:, 0] + m[:, 1] @ A @ m[:, 1])/2
    D = x*y - c; Pm = h - c - k
    if e > 1e-12 and D > 1e-12:
        mult = (A*m[:, 2][None, :]) @ A.T          # mult[i,j] = sum_l A[i,l] m[l,E] A[j,l]
        s2 = m[:, 0] @ (mult**2) @ m[:, 1]
        kap = s2/(e*e*D)
    else:
        kap = 0.0
    if x > y: x, y = y, x
    return np.array([x, y, D, Pm, kap])

def make_obj(A, w, lo, hi):
    def obj(z):
        Z = z.reshape(-1, 3); Z = Z - Z.max(axis=1, keepdims=True)
        P = np.exp(Z); P /= P.sum(axis=1, keepdims=True)
        v = fparams(A, w, P)
        sc = np.maximum(hi - lo, 1e-9)
        return float((((np.maximum(lo - v, 0) + np.maximum(v - hi, 0))/sc)**2).sum())
    return obj

def attempt(name, box, rng, pool):
    b = [(l/N, r/N) for l, r in box]
    lo = np.array([b[0][0], b[1][0], b[4][0], b[5][0], b[6][0]]); hi = np.array([b[0][1], b[1][1], b[4][1], b[5][1], b[6][1]])
    pad = 0.02*(hi-lo); lo2, hi2 = lo+pad, hi-pad
    if name == "focused" and pool:
        adj, W = rng.choice(pool)
    else:
        hl = max(box[2][0], int(H0*N)) if name == "global" else box[2][0]
        SF.HC = rng.uniform(hl, box[2][1])/N; SF.SC = rng.uniform(*box[3])/N
        adj = SF.template(rng)
        try: W = solve(adj, rng)
        except (OverflowError, ZeroDivisionError): W = None
        if W is None: return None
    A = np.array(adj, dtype=float); w = np.array([float(v) for v in W])
    obj = make_obj(A, w, lo2, hi2)
    z0 = np.array([rng.gauss(0, 2) for _ in range(3*len(W))])
    res = minimize(obj, z0, method="L-BFGS-B", options=dict(maxiter=300))
    if res.fun > 1e-14: return None
    Z = res.x.reshape(-1, 3); Z = Z - Z.max(axis=1, keepdims=True); P = np.exp(Z); P /= P.sum(axis=1, keepdims=True)
    part = []
    for row in P:
        q = [Fr(round(row[0]*10**9), 10**9), Fr(round(row[1]*10**9), 10**9)]; q.append(1 - q[0] - q[1])
        if q[2] < 0: return None
        part.append(q)
    p = params(adj, W, part)
    if name == "global" and p["h"] < H0: return None
    return adj, W, part, p

def build_pool(rng, n):
    pool = []
    SF.HC = (0.24007+0.24013)/2; SF.SC = (0.007576368+0.007636368)/2
    while len(pool) < n:
        adj = SF.template(rng)
        try: W = SF.solve(adj, rng)
        except (OverflowError, ZeroDivisionError): W = None
        if W is not None: pool.append((adj, W))
    return pool

if __name__ == "__main__":
    name, seed, start, step, attempts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = random.Random(seed)
    codes, ax, keys, shape = load(name)
    cur = gzip.decompress(open(f"e5_{name}.codes.gz", "rb").read()).decode()
    todo = [i for i, c in enumerate(cur) if c == '?'][start::step]
    pool = build_pool(rng, 300) if name == "focused" else []
    seen = {}
    for n_i, i in enumerate(todo):
        if i in seen: continue
        box = cell(i, ax, keys, shape)
        for _ in range(attempts):
            r = attempt(name, box, rng, pool)
            if r is None: continue
            adj, W, part, p = r
            hit = boxes_containing(p, name == "focused")
            for bb in hit:
                assert codes[bb] == '?', ("PR9 violation", bb)
                if cur[bb] == '?' and bb not in seen:
                    seen[bb] = dict(adj=adj, w=[str(v) for v in W], part=[[str(v) for v in r] for r in part])
            if i in hit: break
        if n_i % 100 == 0:
            print(n_i, len(todo), len(seen), flush=True)
            json.dump(dict(seen={str(k): v for k, v in seen.items()}), open(f"wit_{name}_p{seed}.json", "w"))
    print(f"{name}: boxes tried {len(todo)}, witnesses {len(seen)}")
    json.dump(dict(seen={str(k): v for k, v in seen.items()}), open(f"wit_{name}_p{seed}.json", "w"))
