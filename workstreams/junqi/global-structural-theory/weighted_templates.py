"""Rational bounds for the prefix-only score of weighted triangle-free blow-ups."""
import argparse
import itertools
import json
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path


def pair(a, b):
    return (min(a, b), max(a, b))


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def rational_weights(raw):
    v = list(map(F, raw))
    if not v or min(v) < 0 or sum(v) == 0:
        raise ValueError("weights must be nonnegative, with a positive sum")
    d = lcm(*(x.denominator for x in v))
    w = [int(x*d) for x in v]
    div = gcd(*w)
    return [x // div for x in w]


class Model:
    def __init__(self, weights, original, before=(), loops=True):
        self.w = weights
        self.n = len(weights)
        self.h_edges = sorted(original)
        self.h = sum(weights[i]*weights[j] for i,j in self.h_edges)
        types = (itertools.combinations_with_replacement if loops else itertools.combinations)
        self.missing = [f for f in types(range(self.n), 2) if f not in original]
        index = {f:i for i,f in enumerate(self.missing)}
        self.full = (1 << len(self.missing)) - 1
        self.priors = [0]*len(self.missing)
        for earlier, later in before:
            self.priors[index[later]] |= 1 << index[earlier]
        placed = 0
        while placed != self.full:
            allowed = [i for i in bits(self.full ^ placed) if not self.priors[i] & ~placed]
            if not allowed:
                raise ValueError("cyclic block precedence")
            for i in allowed:
                placed |= 1 << i
        self.require = []
        for a,b in self.h_edges:
            witnesses = []
            for z in range(self.n):
                if not loops and z in (a,b):
                    continue
                req = 0
                for f in (pair(a,z), pair(b,z)):
                    if f in index:
                        req |= 1 << index[f]
                if not req:
                    raise ValueError("triangle in original support")
                witnesses.append(req)
            self.require.append(tuple(set(witnesses)))
        self.ew = [weights[a]*weights[b] for a,b in self.h_edges]
        self.slots2 = [weights[a]*weights[b]*(1 if a == b else 2) for a,b in self.missing]

    def live(self, mask):
        return sum(1 << i for i,row in enumerate(self.require)
                   if not any(mask & r == r for r in row))

    def live_weight(self, mask):
        return sum(self.ew[i] for i in bits(mask))


def max_compatible(model, protected):
    """Maximize doubled suffix mass with a subset of representative edges protected."""
    forbidden = 0
    conflict = [0]*len(model.missing)
    for e in bits(protected):
        for req in model.require[e]:
            if req.bit_count() == 1:
                forbidden |= req
            else:
                i,j = bits(req)
                conflict[i] |= 1 << j
                conflict[j] |= 1 << i
    weights = model.slots2

    @lru_cache(None)
    def search(remaining):
        isolated = 0
        chosen, degree = -1, 0
        for i in bits(remaining):
            d = (conflict[i] & remaining).bit_count()
            if not d:
                isolated |= 1 << i
            elif d > degree:
                chosen, degree = i, d
        if isolated:
            return sum(weights[i] for i in bits(isolated)) + search(remaining ^ isolated)
        if chosen < 0:
            return 0
        rest = remaining ^ (1 << chosen)
        return max(search(rest), weights[chosen] + search(rest & ~conflict[chosen]))

    return search(model.full & ~forbidden)


def capacity_rows(model):
    rows = {0:model.h}
    for live in range(1 << len(model.h_edges)):
        x = max_compatible(model, live)
        rows[x] = max(rows.get(x, 0), model.live_weight(live))
    return rows


def concave_hull(rows):
    hull = []
    for x,y in sorted(rows.items()):
        while len(hull) >= 2:
            (u,v),(a,b) = hull[-2:]
            if (b-v)*(x-a) > (y-b)*(a-u):
                break
            hull.pop()
        hull.append((x,y))
    return hull


def block_lower(model, exact_limit):
    cached_live = lru_cache(None)(model.live)

    def gain(current, new, i):
        a,b = model.missing[i]
        after = model.live_weight(new)
        killed = current ^ new
        if a == b:
            extra = F(model.live_weight(killed), 3)
        else:
            left = sum(model.ew[e] for e in bits(killed) if a in model.h_edges[e])
            right = model.live_weight(killed) - left
            sm,lg = sorted((left,right))
            extra = F(lg,2) + (F(sm*sm,6*lg) if lg else 0)
        return F(model.slots2[i],2)*(after + extra)

    exact = len(model.missing) <= exact_limit
    moves = {}

    @lru_cache(None)
    def score(mask):
        current = cached_live(mask)
        if not current:
            return F(0)
        best = None
        candidates = []
        for i in bits(model.full ^ mask):
            if model.priors[i] & ~mask:
                continue
            nxt = mask | (1 << i)
            new = cached_live(nxt)
            earned = gain(current, new, i)
            if exact:
                result = earned + score(nxt)
                if best is None or result > best:
                    best, moves[mask] = result, i
            else:
                candidates.append((model.live_weight(new), earned, -i))
        if not exact:
            _,earned,neg_i = max(candidates)
            i = -neg_i
            moves[mask] = i
            best = earned + score(mask | (1 << i))
        return best

    value = F(model.h**2,2) + score(0)
    order = []
    mask = 0
    while mask != model.full:
        if mask in moves:
            i = moves[mask]
        else:
            i = next(i for i in bits(model.full ^ mask) if not model.priors[i] & ~mask)
        order.append(model.missing[i])
        mask |= 1 << i
    return value / sum(model.w)**4, order, exact


def legal_block_order(model, order):
    present = set(model.h_edges)
    for a,b in order:
        if not any(z not in (a,b) and pair(a,z) in present and pair(b,z) in present
                   for z in range(model.n)):
            return False
        present.add((a,b))
    return True


def hierarchy(weights, original, before, counts, mask_limit):
    """Exact weighted disjoint-pair optimum on a stratified finite sample."""
    types = [i for i,c in enumerate(counts) for _ in range(c)]
    if any(c < 1 for c in counts):
        raise ValueError("every positive class needs at least one slot")
    if any(counts[a] < 2 for rel in before for a,b in rel if a == b):
        raise ValueError("a loop participating in precedence needs at least two slots")
    w = rational_weights([F(weights[i], counts[i]) for i in types])
    edges, suffix = set(), {}
    for i,j in itertools.combinations(range(len(types)),2):
        f = pair(types[i],types[j])
        if f in original:
            edges.add((i,j))
        else:
            suffix.setdefault(f,[]).append((i,j))
    prec = [(i,j) for a,b in before for i in suffix[a] for j in suffix[b]]
    model = Model(w, edges, prec, loops=False)
    if len(model.missing) > mask_limit:
        raise ValueError("stratified sample exceeds hierarchy_limit; raise it to request the full DP")
    disjoint = [sum(1 << k for k,e in enumerate(model.h_edges) if a not in e and b not in e)
                for a,b in model.missing]
    prefix = sum(model.ew[i]*model.ew[j] for i,j in itertools.combinations(range(len(edges)),2)
                 if set(model.h_edges[i]).isdisjoint(model.h_edges[j]))

    @lru_cache(None)
    def dp(mask):
        if not mask:
            return prefix
        live = model.live(mask)
        best = -1
        for i in bits(mask):
            prev = mask ^ (1 << i)
            if model.priors[i] & ~prev:
                continue
            prior = dp(prev)
            if prior >= 0:
                a,b = model.missing[i]
                best = max(best, prior+w[a]*w[b]*model.live_weight(live & disjoint[i]))
        return best

    mass = sum(w)
    value = F(dp(model.full), mass**4)
    # Numerator counting eligible ordered tuples with a repeated slot.
    h2 = 2*model.h
    any_original = 2*h2*mass**2-h2**2
    distinct = 0
    # Subtract eligible injective tuples using inclusion-exclusion on the two edge events.
    for i,(a,b) in enumerate(model.h_edges):
        others = mass-w[a]-w[b]
        distinct += 4*model.ew[i]*(others**2-sum(v*v for j,v in enumerate(w) if j not in (a,b)))
        distinct -= 4*model.ew[i]*sum(model.ew[j] for j,e in enumerate(model.h_edges)
                                        if a not in e and b not in e)
    assert 0 <= distinct <= any_original
    error = F(any_original-distinct,8*mass**4)
    return value, value+error, error


def parse_case(config):
    w = rational_weights(config["weights"])
    def edge(p):
        a,b = p
        if not all(type(v) == int and 0 <= v < len(w) for v in (a,b)):
            raise ValueError("invalid type index")
        return pair(a,b)
    template = {edge(p) for p in config["edges"]}
    original = {edge(p) for p in config.get("original",config["edges"])}
    if not original <= template or any(a == b for a,b in template):
        raise ValueError("original blocks must be loop-free template edges")
    for i,j,k in itertools.combinations(range(len(w)),3):
        if {(i,j),(i,k),(j,k)} <= template:
            raise ValueError("input template must be triangle-free")
    keep = [i for i,v in enumerate(w) if v]
    remap = {v:i for i,v in enumerate(keep)}
    def relabel(e):
        return tuple(remap[x] for x in e)
    relations = []
    for a,b in config.get("before", []):
        a,b = edge(a),edge(b)
        if a in original or b in original:
            raise ValueError("precedence applies to suffix blocks only")
        if all(i in remap for i in a+b):
            relations.append((relabel(a),relabel(b)))
    edges = {relabel(e) for e in original if all(i in remap for i in e)}
    return keep, [w[i] for i in keep], edges, relations


@lru_cache(None)
def static_value(t):
    """Certified left value of the published static envelope above t=1/4."""
    if t <= F(1,4):
        return t
    def density(k):
        v = F(k,64)
        return (v**4-v*v+2*v)/(2*(1+v*v)**2)
    lo,hi = 64,128
    while density(hi) < t:
        lo,hi = hi,2*hi
    while hi-lo > 1:
        mid = (lo+hi)//2
        if density(mid) <= t:
            lo = mid
        else:
            hi = mid
    v = F(lo,64)
    return v/(1+v*v)**2


def shape_integral(h, shape, cells):
    """shape is the concave live fraction as a function of used suffix fraction."""
    if not h:
        return F(0)
    if cells < 1:
        raise ValueError("cells must be positive")
    cut = F(1,4)
    points = sorted(set([h, cut, F(1,2)] +
                        [cut+(F(1,2)-cut)*i/cells for i in range(1,cells)] +
                        [h+(cut-h)*i/cells for i in range(1,cells)]))
    segment = 1
    upper = 0
    scale = 10**14
    for t,next_t in zip(points,points[1:]):
        x = (t-h)/(F(1,2)-h)
        while x > shape[segment][0]:
            segment += 1
        (a,b),(c,d) = shape[segment-1:segment+1]
        live = h*(b+(d-b)*(x-a)/(c-a))
        if t >= cut:
            live = min(live, static_value(t))
        area = (next_t-t)*live*scale
        upper += -(-area.numerator//area.denominator)
    return h*h/2+F(upper,scale)


@lru_cache(None)
def global_static_upper(cells):
    # E(t)=t up to Mantel density, decreasing thereafter.
    return F(1,32) + sum(static_value(F(1,4)+F(i,4*cells)) for i in range(cells))/(4*cells)


def density_box(model, ratio):
    """Upper bound on edge density throughout the relative-weight ratio box."""
    top,bot = ratio.numerator, ratio.denominator
    # Rescale [1,R] to [2*bot,2*top]; middle factor is bot+top.
    sides = [2*bot,bot+top,2*top]
    high = F(0)
    # Use a list of indices even when ratio=1 to distinguish the middle factor.
    for indices in itertools.product(range(3),repeat=model.n):
        w = [v*sides[j] for v,j in zip(model.w,indices)]
        denominator = sum(w)**2-(top-bot)**2*sum(v*v for v,j in zip(model.w,indices) if j==1)
        num = sum(w[a]*w[b] for a,b in model.h_edges)
        high = max(high,F(num,denominator))
    return min(high,F(1,4))


def ratio_certificate(model, rows, ratio, cells):
    if ratio < 1:
        raise ValueError("ratio must be at least one")
    if not model.h:
        return {"ratio":str(ratio),"density_cap":"0","upper":"0"}
    def tilt(z):
        return ratio**2*z/(1-z+ratio**2*z)
    max_slots = sum(model.w)**2-2*model.h
    uniform = {}
    for x,y in rows.items():
        u,v = tilt(F(x,max_slots)),tilt(F(y,model.h))
        uniform[u] = max(uniform.get(u,0),v)
    hull = concave_hull(uniform)
    hbar = density_box(model,ratio)
    raw_area = hbar*hbar/2 + hbar*(F(1,2)-hbar)*sum((x-a)*(v+b)/2 for
                                                      (a,b),(x,v) in zip(hull,hull[1:]))
    bound = min(raw_area,shape_integral(hbar,hull,cells))
    return {"ratio":str(ratio),"density_cap":str(hbar),"upper":str(bound),
            "shape":[[str(u),str(v)] for u,v in hull]}


def weight_box(config, bounds, depth, target):
    """Bisect a rational projective box, retaining every open leaf."""
    intervals = [(F(lo), F(hi)) for lo,hi in bounds]
    if len(intervals) != len(config["weights"]) or any(lo < 0 or hi < lo for lo,hi in intervals):
        raise ValueError("invalid weight box")
    if depth < 0 or not any(hi for _,hi in intervals):
        raise ValueError("empty box or negative depth")
    if config.get("before"):
        raise ValueError("boundary box certificates require unrestricted suffixes")
    leaf = {k:v for k,v in config.items() if k not in {"ratios","ratio","slots","tv_radius","weight_box"}}
    leaf["exact_block_limit"] = 0
    leaf["static_cells"] = config.get("static_cells",128)
    mid = [(lo+hi)/2 for lo,hi in intervals]
    active = [(lo,hi,m) for (lo,hi),m in zip(intervals,mid) if hi]
    leaf["weights"] = mid
    if all(lo for lo,_,_ in active):
        leaf["ratio"] = max(hi/m for _,hi,m in active)/min(lo/m for lo,_,m in active)
    leaf["tv_radius"] = min(F(1),sum(hi-lo for lo,hi in intervals)/(2*sum(mid)))
    answer = solve(leaf)
    upper = F(answer["tv_upper"])
    if "ratio_cell" in answer:
        upper = min(upper,F(answer["ratio_cell"]["upper"]))
    if upper < target or not depth or all(lo==hi for lo,hi in intervals):
        return {"bounds":[[str(a),str(b)] for a,b in intervals],"upper":str(upper),
                "strictly_below_target":upper<target}
    j = max(range(len(mid)),key=lambda i:intervals[i][1]-intervals[i][0])
    lo,hi = intervals[j]
    children = [weight_box(config,intervals[:j]+[r]+intervals[j+1:],depth-1,target)
                for r in ((lo,mid[j]),(mid[j],hi))]
    return {"split_type":j,"at":str(mid[j]),"children":children,
            "upper":str(max(F(c["upper"]) for c in children)),
            "strictly_below_target":all(c["strictly_below_target"] for c in children)}


def solve(config):
    keep,w,edges,before = parse_case(config)
    model = Model(w,edges,before)
    rows = capacity_rows(model)
    hull = concave_hull(rows)
    area = F(model.h**2,2) + sum(F((x-u)*(y+v),4) for (u,v),(x,y) in zip(hull,hull[1:]))
    upper = area / sum(w)**4
    lower,order,exact = block_lower(model,config.get("exact_block_limit",12))
    output = {"name":config.get("name",""), "active_labels":keep, "integer_masses":w,
              "hull_2slots_live":hull, "block_lower":str(lower), "static_upper":str(upper),
              "best_block_order_proved":exact, "block_order_legal":legal_block_order(model,order), "block_order":[(keep[a],keep[b]) for a,b in order]}
    if config.get("static_cells"):
        ref = ratio_certificate(model,rows,F(1),config["static_cells"])
        output["combined_upper"] = ref["upper"]
        upper = min(upper,F(ref["upper"]))
    if "ratio" in config:
        output["ratio_cell"] = ratio_certificate(model,rows,F(config["ratio"]),
                                                 config.get("static_cells",128))
    if "slots" in config:
        raw = config["slots"]
        counts = [raw]*len(keep) if type(raw) == int else [raw[i] for i in keep]
        lo,hi,err = hierarchy(w,edges,before,counts,config.get("hierarchy_limit",18))
        output["stratified"] = {"slots":counts, "lower":str(lo),"upper":str(hi),"width":str(err)}
        lower,upper = max(lo,lower),min(hi,upper)
    assert lower <= upper
    output.update(lower=str(lower),upper=str(upper))
    saturated = all(any(z not in (a,b) and pair(a,z) in edges and pair(b,z) in edges
                        for z in range(len(w))) for a,b in model.missing)
    all_order_upper = min(F(upper),global_static_upper(config.get("static_cells") or 128)) if saturated else global_static_upper(config.get("static_cells") or 128)
    output["homological"] = {"arbitrary_lower":str(lower),"arbitrary_upper":str(all_order_upper),
                             "normal_upper":str(upper),"saturated_prefix":saturated}
    if saturated:
        output["homological"]["normal_lower"] = str(lower)
    elif output["block_order_legal"]:
        output["homological"]["normal_lower"] = output["block_lower"]
    if "tv_radius" in config:
        rad = F(config["tv_radius"])
        if not 0 <= rad <= 1:
            raise ValueError("tv_radius must be in [0,1]")
        if before:
            raise ValueError("TV certificates currently support unrestricted suffixes only")
        output["tv_upper"] = str(upper+(1-(1-rad)**4)/8)
    if "weight_box" in config:
        box = config["weight_box"]
        output["box_cover"] = weight_box(config,box["bounds"],box.get("depth",2),F(box["target"]))
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    parser.add_argument("--check",type=Path,help="replay and compare a stored JSON certificate")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O so assertions remain active")
    data = json.loads(args.input.read_text())
    values = [solve(c) for c in data] if isinstance(data,list) else solve(data)
    if args.check and json.loads(json.dumps(values)) != json.loads(args.check.read_text()):
        raise SystemExit("certificate mismatch")
    print(json.dumps(values,indent=2,sort_keys=True))
