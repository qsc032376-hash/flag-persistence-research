"""All triangle-free attachment/completion tests on up to seven vertices, with isomorphic pairs identified."""
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path
import argparse,json,subprocess,tempfile
from attachment_search import evaluate

HERE=Path(__file__).resolve().parent


@lru_cache(None)
def pairs(n):
    return list(combinations(range(n),2))


@lru_cache(None)
def canonical(n,mask):
    edges=[e for i,e in enumerate(pairs(n)) if mask>>i&1]
    deg=[sum(v in e for e in edges) for v in range(n)]
    groups=[[i for i in range(n) if deg[i]==k] for k in sorted(set(deg))]
    code={e:1<<i for i,e in enumerate(pairs(n))}
    best=None
    for order in product(*(permutations(g) for g in groups)):
        relabel={v:j for j,v in enumerate(x for g in order for x in g)}
        value=sum(code[tuple(sorted((relabel[a],relabel[b])))] for a,b in edges)
        best=value if best is None or value<best else best
    return best


def bits(s):
    while s:
        low=s&-s
        yield low.bit_length()-1
        s^=low


def submasks(s):
    u=s
    while u:
        yield u
        u=(u-1)&s


def atlas():
    out={1:[0]}
    for n in range(2,8):
        maskset=set()
        d={e:1<<i for i,e in enumerate(pairs(n))}
        for small in out[n-1]:
            edges=[pairs(n-1)[i] for i in bits(small)]
            base=sum(d[e] for e in edges)
            for near in range(1<<(n-1)):
                if any((near>>a)&(near>>b)&1 for a,b in edges): continue
                m=base+sum(d[i,n-1] for i in bits(near))
                maskset.add(canonical(n,m))
        out[n]=sorted(maskset)
    return out


def matrix(n,mask):
    edges={pairs(n)[i] for i in bits(mask)}
    return tuple("".join("o" if tuple(sorted((i,j))) in edges else "." for j in range(n)) for i in range(n))


def induce(n,mask,vs):
    d={e:1<<i for i,e in enumerate(pairs(n))}
    return sum(1<<i for i,(u,v) in enumerate(pairs(len(vs))) if mask&d[vs[u],vs[v]])


def bipartite_complete(n,m):
    # A spanning nonempty complete bipartite graph has two shores given by any vertex's neighborhood.
    g=matrix(n,m)
    R={v for v in range(n) if g[0][v]=="o"}
    return R and all((g[a][b]=="o")==((a in R)!=(b in R)) for a,b in pairs(n))


def connected(n,mask):
    g=matrix(n,mask)
    vs={0}
    for _ in range(n):
        vs|={b for a in vs for b in range(n) if g[a][b]=="o"}
    return len(vs)==n


def run(exe):
    kinds=atlas()
    reps=[(n,m) for n in range(2,8) for m in kinds[n]]
    data="".join(f"{n} 21\n"+"\n".join(matrix(n,m))+"\n" for n,m in reps)
    lines=subprocess.run([str(exe)],input=data,text=True,check=True,capture_output=True).stdout.splitlines()
    q={}
    witnesses={}
    for (n,m),line in zip(reps,lines,strict=True):
        value,f,delta,orbits,states,*orders=map(int,line.split())
        assert value==f and delta==0
        order=orders[:states.bit_length()-1]
        assert evaluate(matrix(n,m),order)==value
        q[n,m]=value
        witnesses[f"{n}-{m:x}"]={"Q":value,"suffix":order}
    records={}
    for n,total in reps:
        if n<5: continue
        for size in range(4,n):
            for core in combinations(range(n),size):
                core_top=induce(n,total,core)
                if not bipartite_complete(size,core_top): continue
                edge_to_joint={k:pairs(n).index((core[u],core[v])) for k,(u,v) in enumerate(pairs(size))}
                for defects in submasks(core_top):
                    smaller=core_top^defects
                    if not connected(size,smaller): continue
                    holes=sum(1<<edge_to_joint[k] for k in bits(defects))
                    joint=total^holes
                    ids=[(size,canonical(size,x)) for x in (smaller,core_top)]
                    ids += [(n,canonical(n,x)) for x in (joint,total)]
                    d=q[ids[2]]-q[ids[0]]-q[ids[3]]+q[ids[1]]
                    key=f"{size}+{n-size}"
                    row=records.setdefault(key,{"tested":0,"positive":0,"zero":0,"min":100,"max":-100})
                    row["tested"]+=1
                    row["positive"]+=int(d>0)
                    row["zero"]+=int(d==0)
                    for tag,update in [("min",d<row["min"]),("max",d>row["max"])]:
                        if update:
                            row[tag]=d
                            row[tag+"_witness"]={"n":n,"full_edge_bits":total,"core":core,"omitted_edge_bits":holes,
                                                 "scores_def_full_core_def_full_joint":[q[i] for i in ids]}
    return {"triangle_free_counts":[len(kinds[n]) for n in range(1,8)],"optimal_orders":witnesses,"comparisons":records}


def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--write",action="store_true")
    ap.add_argument("--exe",type=Path); args=ap.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        exe=Path(folder)/"finite"
        if args.exe: exe=args.exe.resolve()
        else: subprocess.run(["c++","-O3","-std=c++20",str(HERE.parent/"second-order-rigidity"/"finite_orders.cpp"),"-o",str(exe)],check=True)
        data=run(exe)
    path=HERE/"attachment_atlas_certificates.json"
    out=json.dumps(data,separators=(",",":"),sort_keys=True)+"\n"
    if args.write: path.write_text(out)
    else: assert out==path.read_text()
    print("Unlabelled triangle-free counts",data["triangle_free_counts"])
    for key,row in sorted(data["comparisons"].items()):
        print(key,"tests",row["tested"],"range",row["min"],row["max"],"positive",row["positive"],"zero",row["zero"])


if __name__=="__main__":
    if not __debug__: raise SystemExit("run without -O")
    main()
