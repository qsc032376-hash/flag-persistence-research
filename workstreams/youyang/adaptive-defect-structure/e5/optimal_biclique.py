"""Boxes of the global ledger containing the exact optimal biclique K_{a*,1-a*} with some partition.
a* is only known in the certified enclosure [ALO, AHI]; containment is proved with exact rational
interval arithmetic over the whole enclosure, so the irrational optimum itself lies in the box.
Partition: fractions p (of A) and q (of B) into X, Y, E on a rational grid."""
from fractions import Fraction as Fr
import itertools, json, os
from e5common import N, load, index_of
import cover_joint_budgets as C

ALO, AHI = Fr("0.4325840424700965"), Fr("0.4325840424700966")

def I(v): return (v, v)
def add(*xs): return (sum(x[0] for x in xs), sum(x[1] for x in xs))
def sub(a, b): return (a[0]-b[1], a[1]-b[0])
def mul(a, b):
    ps = [a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1]]; return (min(ps), max(ps))
def div(a, b):
    assert b[0] > 0; return mul(a, (1/b[1], 1/b[0]))

def param_intervals(p, q):
    a = (ALO, AHI); b = (1-AHI, 1-ALO)
    al = [mul(a, I(t)) for t in p]; be = [mul(b, I(t)) for t in q]
    x = add(al[0], be[0]); y = add(al[1], be[1]); e = add(al[2], be[2])
    h = mul(a, b); sg = I(Fr(0))
    D = add(mul(al[0], al[1]), mul(be[0], be[1]))
    P = sub(add(mul(al[2], b), mul(be[2], a)), mul(al[2], be[2]))
    if e[0] > 0 and D[0] > 0:
        s2 = add(mul(mul(al[0], al[1]), mul(be[2], be[2])), mul(mul(be[0], be[1]), mul(al[2], al[2])))
        kap = div(s2, mul(mul(e, e), D))
    elif e[1] == 0 or D[1] == 0:
        kap = I(Fr(0))
    else:
        return None
    if x[1] > y[0]:
        if x[0] < y[1]: return None   # ambiguous orientation; skip
        x, y = y, x
    return dict(x=x, y=y, h=h, sigma=sg, D=D, P=P, kappa=kap)

def box_of(pi):
    ax = C.axes(False); keys = list(ax); shape = [len(ax[k]) for k in keys]; ii = []
    for k in keys:
        lo, hi = pi[k][0]*N, pi[k][1]*N
        c = [j for j, (l, r) in enumerate(ax[k]) if l <= lo and hi <= r]
        if not c: return None
        ii.append(c[0])
    return index_of(ii, shape)

def simplex(den):
    for i in range(den+1):
        for j in range(den+1-i):
            yield (Fr(i, den), Fr(j, den), Fr(den-i-j, den))

def boxes(name, den=24):
    if name != "global": return {}
    cache = f"optimal_biclique_{den}.json"
    if os.path.exists(cache):
        return {int(k): v for k, v in json.load(open(cache)).items()}
    out = {}
    S = list(simplex(den))
    for p in S:
        for q in S:
            pi = param_intervals(p, q)
            if pi is None: continue
            b = box_of(pi)
            if b is not None and b not in out:
                out[b] = dict(p=[str(t) for t in p], q=[str(t) for t in q])
    json.dump({str(k): v for k, v in out.items()}, open(cache, "w"))
    return out

if __name__ == "__main__":
    import time; t = time.time()
    O = boxes("global")
    codes, ax, keys, shape = load("global")
    from collections import Counter
    print(len(O), "boxes contain the exact optimal biclique;", Counter(codes[b] for b in O), f"{time.time()-t:.1f}s")
