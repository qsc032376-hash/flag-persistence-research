"""Independent finite graph and coefficient checks. Does not import the producing solver."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations
from math import lcm
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def corner(case, masses, cert):
    ks = case["slots"] if isinstance(case["slots"],list) else [case["slots"]]*len(masses)
    types = [i for i,k in enumerate(ks) for _ in range(k)]
    r = [masses[t]/ks[t] for t in types]
    den = lcm(*(x.denominator for x in r))
    w = [int(x*den) for x in r]
    is_e = [int(case["groups"][t]=="E") for t in types]
    template = set(map(tuple,case["edges"]))
    h = sorted((i,j) for i,j in combinations(range(len(w)),2)
               if tuple(sorted((types[i],types[j]))) in template)
    missing = sorted(set(combinations(range(len(w)),2))-set(h))
    c = list(map(Q,case["direction"]))
    fac = lcm(*(q.denominator for q in c))
    ci = [int(q*fac) for q in c]
    def weight(e):
        a,b = e
        return w[a]*w[b]
    def count(e):
        return sum(is_e[v] for v in e)
    def present(state):
        return set(h)|{f for i,f in enumerate(missing) if state & (1<<i)}
    @lru_cache(None)
    def live_at(state):
        graph = present(state)
        return [(a,b) for a,b in h if not any(tuple(sorted((a,z))) in graph and
                tuple(sorted((b,z))) in graph for z in range(len(w)) if z not in (a,b))]
    def reward(state,f):
        result = [0]*5
        for e in live_at(state):
            if set(e).isdisjoint(f):
                result[count(e+f)] += weight(e)*weight(f)
        return result
    prefix = [0]*5
    for e,f in combinations(h,2):
        if set(e).isdisjoint(f):
            prefix[count(e+f)] += weight(e)*weight(f)
    def dot(v):
        return sum(x*y for x,y in zip(v,ci))
    full = (1<<len(missing))-1
    best = {0:dot(prefix)}
    separated = [0]*len(missing)
    for s in range(full+1):
        for i,f in enumerate(missing):
            if not (1<<i)&s:
                nxt = s|(1<<i)
                val = dot(reward(nxt,f))
                best[nxt] = max(best.get(nxt,0),best[s]+val)
                separated[s.bit_count()] = max(separated[s.bit_count()],val)
    witness = list(map(tuple,cert["suffix"]))
    assert sorted(witness)==missing
    vals = prefix.copy()
    s = 0
    for f in witness:
        s |= 1<<missing.index(f)
        vals = [v+x for v,x in zip(vals,reward(s,f))]
    assert [Q(v,den**4) for v in vals]==list(map(Q,cert["vector"]))
    assert dot(vals)==best[full] and Q(best[full],fac*den**4)==Q(cert["support"])
    # Unordered factor pairs with multiplicities instead of four independent ordered draws.
    pairs = [(a,b) for a in range(len(w)) for b in range(a,len(w))]
    err = [0]*5
    for i,e in enumerate(pairs):
        for f in pairs[:i+1]:
            if len(set(e+f))==4 or (e not in h and f not in h):
                continue
            mult = (2 if e!=f else 1)*(2 if e[0]!=e[1] else 1)*(2 if f[0]!=f[1] else 1)
            err[count(e+f)] += mult*weight(e)*weight(f)
    assert [Q(v,8*den**4) for v in err]==list(map(Q,cert["collision"]))
    if len(missing)<=5:
        def play(order):
            s,total = 0,dot(prefix)
            for i in order:
                s |= 1<<i
                total += dot(reward(s,missing[i]))
            return total
        assert max(play(p) for p in permutations(range(len(missing))))==best[full]
    return Q(dot(prefix)+sum(separated)-best[full],fac*den**4)


def check(case,node,bounds):
    if "split" in node:
        i = node["split"]
        m = Q(node["at"])
        x,y = bounds[i]
        assert x<m<y
        return [res for child,interval in zip(node["children"],((x,m),(m,y)),strict=True)
                for res in check(case,child,bounds[:i]+[interval]+bounds[i+1:])]
    assert [(Q(x),Q(y)) for x,y in node["bounds"]]==bounds
    cert = node["certificate"]
    low,high = ([pair[j] for pair in bounds] for j in (0,1))
    slacks = [corner(case,x,cert[key]) for x,key in [(low,"lower_corner"),(high,"upper_corner")]]
    upper = cert["upper_corner"]
    assert Q(cert["lower"])==Q(cert["lower_corner"]["support"])
    assert Q(cert["upper"])==Q(upper["support"])+sum(Q(x)*Q(y) for x,y in
                                                     zip(case["direction"],upper["collision"]))
    if "tangent_upper" in cert:
        assert Q(cert["tangent_upper"])==Q(cert["upper"])-Q(case["direction"][0])*Q(cert["core_lower_verified"])
        left,right = case["core_biclique"]
        a,b = sum(low[i] for i in left),sum(low[i] for i in right)
        m = case["core_grid"]
        # Independent column-major integration, with real masses and rational antiderivatives.
        prev = {}
        for j in range(m+1):
            for i in range(m+1):
                x,y = a*i/m,b*j/m
                scores = []
                if i:
                    xp = a*(i-1)/m
                    scores.append(prev[i-1,j]+(b-y)*(a*(x*x-xp*xp)/2-(x**3-xp**3)/3))
                if j:
                    yp = b*(j-1)/m
                    scores.append(prev[i,j-1]+(a-x)*(b*(y*y-yp*yp)/2-(y**3-yp**3)/3))
                prev[i,j] = max(scores) if scores else (a*b)**2/2
        assert Q(cert["core_grid_lower"])==prev[m,m]
        assert Q(cert["core_lower_verified"])<=prev[m,m]
    return [max(slacks)]


def main():
    cases = json.loads((HERE/"exception_cases.json").read_text())
    data = json.loads((HERE/"exception_certificates.json").read_text())
    assert set(data)=={case["name"] for case in cases}
    total = 0
    for c in cases:
        gaps = check(c,data[c["name"]],[(Q(x),Q(y)) for x,y in c["bounds"]])
        total += len(gaps)
        print(f"{c['name']}: {len(gaps)} cells, largest stagewise excess {max(gaps)}")
    print(f"Replayed {len(cases)} domains, {total} cells and {2*total} corner certificates.")
    low,high = Q("0.4325"),Q("0.4326")
    left,right = Q(1,5),Q(2,5)
    def g(d):
        return low**2*d-low*d*d/2-d**3/6
    tail = (1-high-right)**3/6
    assert (g(left),g(right),tail)==(Q(65827,2400000),Q(35467,1200000),Q(195458751,250000000000))
    assert min(g(left),g(right),tail)==tail
    print(f"Analytical tangent loss over B-neighbor degrees [1/5,2/5] is at least {tail}.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    main()
