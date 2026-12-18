"""Independent forward optimization, graph relabeling, and retimed exceptional-edge witness checks."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,permutations,product
from pathlib import Path
import json,subprocess,tempfile

HERE=Path(__file__).resolve().parent


@lru_cache(None)
def normalize(n,mask):
    edges=[e for i,e in enumerate(combinations(range(n),2)) if mask>>i&1]
    deg=[sum(v in e for e in edges) for v in range(n)]
    groups=[[i for i in range(n) if deg[i]==v] for v in sorted(set(deg))]
    groups=[list(permutations(g)) for g in groups]
    score=None
    for parts in product(*groups):
        order=sum(parts,())
        # Use the original bit choice, with explicit rearrangement of the full vertex list.
        pi={v:i for i,v in enumerate(order)}
        code=sum(1<<((n*(n-1)-(n-i)*(n-i-1))//2+j-i-1)
                 for i,j in (sorted((pi[x],pi[y])) for x,y in edges))
        score=code if score is None else min(code,score)
    return n,score


def finite_orders():
    log=json.loads((HERE/"attachment_certificates.json").read_text())
    atlas=json.loads((HERE/"attachment_atlas_certificates.json").read_text())
    q={};keys={}
    for table in (log["graphs"],atlas["optimal_orders"]):
        for ident,m in table.items():
            n,s=ident.split("-")
            representative=normalize(int(n),int(s,16))
            keys[ident]=representative
            score=m["Q"] if "Q" in m else m["score"]
            assert q.setdefault(representative,score)==score
    reps=sorted(q)
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/"independent"
        subprocess.run(["c++","-std=c++20","-O3",str(HERE/"independent_optima.cpp"),"-o",str(exe)],check=True)
        data="".join(f"{n} {m}\n" for n,m in reps)
        values=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True).stdout.split()
    assert list(map(int,values))==[q[t] for t in reps]
    for c in log["cases"]:
        vr={k:q[keys[v]] for k,v in c["ids"].items()}
        for roots in ("x","y","both"):
            assert c["core_hole_effect"][roots]==vr["defective_"+roots]-vr["full_"+roots]+vr["full_core"]-vr["defective_core"]
        assert c["shared_excess"]==c["core_hole_effect"]["both"]-c["core_hole_effect"]["x"]-c["core_hole_effect"]["y"]
        if c["internal"]:
            assert c["edge_promotion"]==vr["defective_both"]-vr["defective_delete"]
    # Independently classify all marked atlas tests, using explicit shore choices
    # and connectivity of an actual retained edge set.
    classified={}
    for ident in atlas["optimal_orders"]:
        n,word=ident.split("-"); n=int(n)
        if n<5: continue
        ordered=list(combinations(range(n),2))
        fullmask=int(word,16)
        actual={edge for i,edge in enumerate(ordered) if fullmask>>i&1}
        def induced_mask(vs,edges):
            return sum(1<<i for i,(x,y) in enumerate(combinations(vs,2)) if (x,y) in edges)
        for m in range(4,n):
            for vs in combinations(range(n),m):
                both=actual & set(combinations(vs,2))
                adj=[{y if x==u else x for x,y in both if u in (x,y)} for u in vs]
                side=adj[0]
                opposite=set(vs)-side
                if not side or both!={tuple(sorted((x,y))) for x in side for y in opposite}: continue
                for k in range(1,len(both)):
                    for removed in combinations(both,k):
                        retained=both-set(removed)
                        reached={vs[0]}
                        for _ in range(m): reached.update(w for e in retained if reached.intersection(e) for w in e)
                        if len(reached)!=m: continue
                        dropped=sum(1<<ordered.index(e) for e in removed)
                        extra=(q[normalize(n,fullmask^dropped)]-q[n,fullmask]
                               +q[normalize(m,induced_mask(vs,both))]-q[normalize(m,induced_mask(vs,retained))])
                        classified.setdefault(f"{m}+{n-m}",[]).append(extra)
    assert set(classified)==set(atlas["comparisons"])
    for key,vals in classified.items():
        old=atlas["comparisons"][key]
        assert (len(vals),min(vals),max(vals),vals.count(0),sum(v>0 for v in vals))==tuple(
            old[tag] for tag in ("tested","min","max","zero","positive"))
    return len(reps),len(log["cases"]),sum(map(len,classified.values()))


def trace():
    # Genuine disjoint neighborhoods of size 2, two roots per class, complete-minus-
    # matching ordinary core. This test checks the general finite support interval.
    A,B,E1,E2=set(range(6)),set(range(6,12)),set(range(12,14)),set(range(14,16))
    S1,S2={0,1},{2,3}
    W=A-S1-S2
    def cross(X,Y):
        return sorted(tuple(sorted((a,b))) for a in X for b in Y)
    def inner(X): return list(combinations(sorted(X),2))
    holes=[(a,a+6) for a in A]
    core=set(cross(A,B))-set(holes)
    attached=set(cross(S1,E1)+cross(S2,E2))
    marked=set(cross(E1,E2))
    original=core|attached
    path=holes+cross(E1,W)+[tuple(sorted((z,w))) for z in sorted(E2) for w in sorted(W)]
    path+=inner(E1)+inner(E2)
    cut=len(path)
    path+=cross(E1,S2)+cross(E2,S1)
    path+=sorted(set(combinations(range(16),2))-set(path)-original-marked)
    def scores(orig,other):
        adj=[set() for _ in range(16)]
        for x,y in orig: adj[x].add(y); adj[y].add(x)
        outputs=[]
        for x,y in other:
            adj[x].add(y);adj[y].add(x)
            retained={e for e in orig if not adj[e[0]]&adj[e[1]]}
            outputs.append(retained)
        return outputs
    old=scores(original,path)
    new=scores(original|marked,path)
    assert all((v&original)==u for v,u in zip(new,old))
    h,i,p=len(original),len(marked),len(attached)
    lifted=h*i+i*(i+1)//2+sum(len(s&marked) for s in new)
    middle=scores(original,path[:cut]+sorted(marked)+path[cut:])
    assert sum(map(len,middle))-sum(map(len,old))==(h-p)*i
    assert list(map(len,middle[cut:cut+i]))==[h-p]*i
    assert all(not s for s in scores(original,path+sorted(marked))[-i:])
    return lifted-h*i,lifted-(h-p)*i,lifted


def main():
    q,c,marked=finite_orders()
    print("Independent labeled-state optimum checked on",q,"unlabelled graphs and",c,"attachment records.")
    print("Independently reclassified",marked,"marked atlas completions.")
    lo,hi,defer=trace()
    print("Finite retiming bounds",lo,hi,"and exact defer-to-end gain",defer)
    # The earlier four-class schedule and the one-shore completion bounds in raw units.
    a,c,e,v=map(F,(2,1,7,16)); p=a+c;q=e+v;h=p*v+c*e
    attainable=h*h/2+p*v*e**2/2+c*e**3/6+e*v*v*(a+c/2)+a*v*c*c/2+a*v**3/6
    upper=(p*q)**2/2+q*p**3/6+p*q**3/6
    q=F(71,10);h=p*q-14
    old=(p*q)**2/2+p*q**3/6-h*(p+q)**2/2+h*h/2
    assert attainable-upper==F(79,2) and old==F(60109,1000)
    print("Weighted core-repair margins",attainable-upper,old,"in raw mass units.")


if __name__=="__main__":
    if not __debug__: raise SystemExit("run without -O")
    main()
