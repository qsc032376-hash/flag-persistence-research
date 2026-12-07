"""Replay the weighted-template catalogue and exact small-instance cross-checks."""
import argparse
import itertools as it
import json
from fractions import Fraction as F
from pathlib import Path
from weighted_templates import Model, bits, max_compatible, hierarchy, solve

HERE = Path(__file__).resolve().parent
TARGET = F("0.0437272")


def canonical(n, edges):
    return min(tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in edges))
               for p in it.permutations(range(n)))


def connected_catalogue():
    graphs = {()}
    for n in range(1,7):
        yield n,sorted(graphs)
        if n == 6:
            return
        larger = set()
        for edges in graphs:
            for mask in range(1,1<<n):
                if any((mask>>a)&(mask>>b)&1 for a,b in edges):
                    continue
                larger.add(canonical(n+1, edges+tuple((v,n) for v in bits(mask))))
        graphs = larger


def kind(vertices, edges):
    ed = {(a,b) for a,b in edges if a in vertices and b in vertices}
    if not ed:
        return "zero"
    a,_ = min(ed)
    s = {v for v in vertices if tuple(sorted((a,v))) in ed}
    other = vertices-s
    if all(tuple(sorted((u,v))) in ed for u in s for v in other) and len(ed)==len(s)*len(other):
        return "biclique"
    return "open"


def bruteforce_checks():
    checks = 0
    for n,graphs in connected_catalogue():
        if n > 4:
            break
        for edges in graphs:
            w = list(range(1,n+1))
            model = Model(w,set(edges))
            by_state = [(model.live(s),sum(model.slots2[i] for i in bits(s))) for s in range(model.full+1)]
            for protected in range(1 << len(edges)):
                assert max_compatible(model,protected) == max(x for live,x in by_state
                                                             if protected & ~live == 0)
                checks += 1
            suffix_model = Model(w,set(edges),loops=False)
            best = 0
            for suffix in it.permutations(suffix_model.missing):
                value = 0
                present = set()
                for f in tuple(edges)+suffix:
                    present.add(f)
                    for a,b in present.intersection(edges):
                        if f[0] in (a,b) or f[1] in (a,b):
                            continue
                        if not any(tuple(sorted((a,z))) in present and tuple(sorted((b,z))) in present
                                   for z in range(n) if z not in (a,b)):
                            value += w[a]*w[b]*w[f[0]]*w[f[1]]
                best = max(best,value)
            lo,hi,err = hierarchy(w,set(edges),[],[1]*n,12)
            assert lo == F(best,sum(w)**4) and hi == lo+err
            total = 0
            for x in it.product(range(n),repeat=4):
                a,b,c,d = x
                if len(set(x)) < 4 and (tuple(sorted((a,b))) in edges or tuple(sorted((c,d))) in edges):
                    total += w[a]*w[b]*w[c]*w[d]
            assert err == F(total,8*sum(w)**4)
            checks += 2
    return checks


def run():
    catalogue = []
    counts = []
    for n,graphs in connected_catalogue():
        counts.append(len(graphs))
        for i,edges in enumerate(graphs):
            result = solve({"weights":[1]*n,"edges":edges,"static_cells":128,"ratio":"6/5"})
            faces = {k:[] for k in ("zero","biclique","open")}
            for mask in range(1,1<<n):
                faces[kind(set(bits(mask)),edges)].append(mask)
            catalogue.append({"n":n,"id":i+1,"edges":edges,"equal_lower":result["lower"],
                              "equal_upper":result["upper"],"ratio_6_5_upper":result["ratio_cell"]["upper"],
                              "support_masks_by_induced_type":faces})
    assert counts == [1,1,1,3,6,19]
    def path(n):
        return [(i,i+1) for i in range(n-1)]
    def cycle(n):
        return path(n)+[(0,n-1)]
    examples = [
        {"name":"P5","weights":[1]*5,"edges":path(5),"ratio":2},
        {"name":"C5","weights":[1]*5,"edges":cycle(5),"ratio":"3/2"},
        {"name":"C7","weights":[1]*7,"edges":cycle(7),"ratio":6},
        {"name":"P7-asymmetric","weights":[1,3,2,4,3,2,1],"edges":path(7),"ratio":"5/4"},
        {"name":"C8-asymmetric","weights":[3,2,4,1,2,3,4,2],"edges":cycle(8),"ratio":"6/5"},
        {"name":"Mobius-ladder-8","weights":[2,1,2,1,2,1,2,1],
         "edges":cycle(8)+[(i,i+4) for i in range(4)],"ratio":"11/10"},
        {"name":"C5-boundary","weights":[1,4,0,0,4],"edges":cycle(5),"slots":[2,1,0,0,1]},
        {"name":"P3-ordered","weights":[1,2,3],"edges":path(3),"slots":[2,1,1],
         "before":[[[0,0],[0,2]]]},
        {"name":"P5-box","weights":[3,2,1,3,2],"edges":path(5),
         "weight_box":{"bounds":[[2,3],[2,3],[1,2],[2,3],[1,3]],"depth":2,"target":str(TARGET)}}]
    for example in examples:
        example["static_cells"]=256
    results = [solve(c) for c in examples]
    assert all(F(r["ratio_cell"]["upper"])<TARGET for r in results[:3])
    assert not results[7]["block_order"] or results[7]["block_order_legal"]
    return {"catalogue":catalogue,"connected_counts":counts,"worked_inputs":examples,
            "worked_certificates":results,"direct_cross_checks":bruteforce_checks()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true",help="regenerate the checked-in file")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("run without -O")
    path = HERE/"weighted_template_certificates.json"
    output = json.dumps(run(),indent=2,sort_keys=True)+"\n"
    if args.write:
        path.write_text(output)
    elif path.read_text()!=output:
        raise SystemExit("certificate mismatch")
    data = json.loads(output)
    print("Passed",data["direct_cross_checks"],"independent checks;",
          len(data["catalogue"]),"connected templates;",len(data["worked_inputs"]),"worked cases.")
