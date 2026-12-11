"""Exact joint chronology bounds for quartets with 0 through 4 exceptional endpoints."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import itertools
import json
from math import lcm
from pathlib import Path
import sys

PRIOR = Path(__file__).resolve().parent.parent / "global-structural-theory"
sys.path.insert(0, str(PRIOR))
from weighted_templates import Model, bits


def endpoint_data(case):
    groups = case["groups"]
    if not groups or any(g not in ("C","E") for g in groups):
        raise ValueError("groups must consist of C and E")
    edges = set()
    for a,b in case["edges"]:
        if not (type(a)==type(b)==int and 0<=a<len(groups) and 0<=b<len(groups)) or a==b:
            raise ValueError("invalid original edge")
        edges.add(tuple(sorted((a,b))))
    if any((a,b) in edges and (a,c) in edges and (b,c) in edges
           for a,b,c in itertools.combinations(range(len(groups)),3)):
        raise ValueError("original template contains a triangle")
    slots = case["slots"]
    if type(slots)==int:
        slots = [slots]*len(groups)
    if len(slots)!=len(groups) or any(type(i)!=int or i<1 for i in slots):
        raise ValueError("each type needs at least one slot")
    bounds = [(F(lo),F(hi)) for lo,hi in case["bounds"]]
    if len(bounds)!=len(groups) or any(lo<0 or hi<lo for lo,hi in bounds):
        raise ValueError("invalid mass box")
    return groups,edges,slots,bounds


def discrete(groups, edges, slots, masses, coefficients, limit):
    """Optimize one support direction, keeping a replayable maximizing slot chronology."""
    count = sum(slots)
    n_missing = count*(count-1)//2-sum(slots[a]*slots[b] for a,b in edges)
    if n_missing>limit:
        raise ValueError("too many missing slot edges; increase state_limit to compute this exact DP")
    types = [i for i,k in enumerate(slots) for _ in range(k)]
    slot_edges = {(a,b) for a,b in itertools.combinations(range(len(types)),2)
                  if tuple(sorted((types[a],types[b]))) in edges}
    rational = [masses[i]/slots[i] for i in types]
    denominator = lcm(*(w.denominator for w in rational))
    w = [int(x*denominator) for x in rational]
    exceptional = [int(groups[i]=="E") for i in types]
    model = Model(w,slot_edges,loops=False)
    factor = lcm(*(c.denominator for c in coefficients))
    units = [int(c*factor) for c in coefficients]
    def exceptional_count(e):
        return sum(exceptional[v] for v in e)
    prefix = [0]*5
    for i,e in enumerate(model.h_edges):
        for j in range(i):
            f = model.h_edges[j]
            if set(e).isdisjoint(f):
                prefix[exceptional_count(e+f)] += model.ew[i]*model.ew[j]

    # The five masks encode disjointness and the exceptional-endpoint count.
    masks = []
    for f in model.missing:
        by_degree = [0]*5
        for i,e in enumerate(model.h_edges):
            if set(e).isdisjoint(f):
                by_degree[exceptional_count(e+f)] |= 1<<i
        masks.append(by_degree)

    @lru_cache(None)
    def edge_mass(live):
        return model.live_weight(live)

    def gains(i,live):
        a,b = model.missing[i]
        return [w[a]*w[b]*edge_mass(live & mask) for mask in masks[i]]

    choices = {}
    @lru_cache(None)
    def dp(state):
        if not state:
            return sum(v*c for v,c in zip(prefix,units))
        live = model.live(state)
        best = -1
        for i in bits(state):
            prev = state^(1<<i)
            val = dp(prev)+sum(v*c for v,c in zip(gains(i,live),units))
            if val>best:
                choices[state],best = i,val
        return best

    optimum = dp(model.full)
    state = model.full
    result = prefix.copy()
    order = []
    while state:
        i = choices[state]
        order.append(model.missing[i])
        for j,g in enumerate(gains(i,model.live(state))):
            result[j] += g
        state ^= 1<<i
    result = [F(v,denominator**4) for v in result]
    assert sum(c*v for c,v in zip(coefficients,result)) == F(optimum,factor*denominator**4)
    collision = [0]*5
    for a,b,c,d in itertools.product(range(len(w)),repeat=4):
        if (a,b) not in slot_edges and (b,a) not in slot_edges and (c,d) not in slot_edges and (d,c) not in slot_edges:
            continue
        if len({a,b,c,d})==4:
            continue
        j = exceptional[a]+exceptional[b]+exceptional[c]+exceptional[d]
        collision[j] += w[a]*w[b]*w[c]*w[d]
    return {"vector":[str(v) for v in result],"collision":[str(F(v,8*denominator**4)) for v in collision],
            "support":str(F(optimum,factor*denominator**4)),"suffix":list(reversed(order)),
            "states":dp.cache_info().currsize}


def clique_grid(a,b,m):
    """Optimize the nested-clique chronology on the regular radius grid."""
    if type(m)!=int or m<1:
        raise ValueError("core_grid must be a positive integer")
    den = lcm(a.denominator,b.denominator)
    A,B = int(a*den),int(b*den)
    def integral(i):
        return 3*m*(2*i+1)-2*(3*i*i+3*i+1)
    # Entries use the common denominator 6*m^4*den^4.
    row = [0]*(m+1)
    for i in range(m+1):
        for j in range(m+1):
            options = []
            if i:
                options.append(row[j] + A**3*B*(m-j)*integral(i-1))
            if j:
                options.append(row[j-1] + B**3*A*(m-i)*integral(j-1))
            if options:
                row[j] = max(options)
    return (a*b)**2/2 + F(row[-1],6*m**4*den**4)


def certify(case):
    groups,edges,slots,bounds = endpoint_data(case)
    c = list(map(F,case["direction"]))
    if len(c)!=5 or min(c)<0:
        raise ValueError("support direction needs five nonnegative rational entries")
    low = [lo for lo,_ in bounds]
    high = [hi for _,hi in bounds]
    lower = discrete(groups,edges,slots,low,c,case.get("state_limit",18))
    upper = lower if low==high else discrete(groups,edges,slots,high,c,case.get("state_limit",18))
    eps = list(map(F,upper["collision"]))
    cap = F(upper["support"])+sum(x*y for x,y in zip(c,eps))
    ans = {"lower":lower["support"],"upper":str(cap),"lower_corner":lower,"upper_corner":upper}
    if "core_lower" in case or "core_biclique" in case:
        if c[1]!=1 or any(c[2:]):
            raise ValueError("tangent certificate requires direction (theta,1,0,0,0)")
        original_core = sum((low[i]*low[j] for i,j in edges if groups[i]==groups[j]=="C"),F(0))
        guaranteed = original_core**2/2
        if "core_biclique" in case:
            left,right = map(set,case["core_biclique"])
            if left & right or left | right != {i for i,g in enumerate(groups) if g=="C"}:
                raise ValueError("invalid core biclique partition")
            if {tuple(sorted((a,b))) for a in left for b in right} != {e for e in edges if groups[e[0]]==groups[e[1]]=="C"}:
                raise ValueError("template core is not the claimed biclique")
            a = sum((low[i] for i in left),F(0))
            b = sum((low[i] for i in right),F(0))
            guaranteed = clique_grid(a,b,case.get("core_grid",16))
            ans["core_grid_lower"] = str(guaranteed)
        base = F(case.get("core_lower",guaranteed))
        if base>guaranteed:
            raise ValueError("core_lower exceeds the internal elementary certificate")
        ans["tangent_upper"] = str(cap-c[0]*base)
        ans["core_lower_verified"] = str(base)
    return ans


def subdivide(case, depth):
    """Split the widest coordinate. Every terminal cell, including boundary faces, is retained."""
    b = [(F(x),F(y)) for x,y in case["bounds"]]
    if depth<0:
        raise ValueError("depth must be nonnegative")
    if not depth or all(l==r for l,r in b):
        return {"bounds":[[str(x),str(y)] for x,y in b],"certificate":certify(case)}
    i = max(range(len(b)),key=lambda j:b[j][1]-b[j][0])
    x,y = b[i]
    mid = (x+y)/2
    children = [subdivide(dict(case,bounds=b[:i]+[span]+b[i+1:]),depth-1)
                for span in ((x,mid),(mid,y))]
    return {"split":i,"at":str(mid),"children":children}


def replay(cases):
    return {c["name"]:subdivide(c,c.get("depth",0)) for c in cases}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    parser.add_argument("--check",type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("run without -O")
    cert = json.dumps(replay(json.loads(args.input.read_text())),indent=2,sort_keys=True)+"\n"
    if args.check:
        if cert!=args.check.read_text():
            raise SystemExit("certificate mismatch")
        print("Exact hierarchy replay passed.")
    else:
        print(cert,end="")
