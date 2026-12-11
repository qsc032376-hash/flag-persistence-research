"""Exact finite interleaving search with explicit witnesses for each comparison."""
import argparse
import itertools as it
import json
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def from_rows(name,p,q,rows):
    g = [["."]*(p+q) for _ in range(p+q)]
    for i in range(p):
        for j in range(q):
            g[i][p+j] = g[p+j][i] = "f" if rows[i]>>(q-1-j)&1 else "o"
    return name,["".join(r) for r in g]


def cases():
    # Full named rectangles with integer side sizes <= 8, keeping side order p<=q.
    for n in range(4,9):
        for p in range(2,n//2+1):
            q=n-p
            for x in range(1,p):
                for y in range(1,q):
                    yield from_rows(f"rect-{p}-{q}-{x}-{y}",p,q,[((1<<y)-1)<<(q-y)]*x+[0]*(p-x))
    for p,q,x,y in [(4,5,1,1),(4,5,1,2),(4,5,2,1),(4,5,2,2),(4,5,3,1),
                      (4,6,1,1),(4,6,2,1),(5,5,1,1),(5,5,2,1)]:
        yield from_rows(f"rect-{p}-{q}-{x}-{y}",p,q,[((1<<y)-1)<<(q-y)]*x+[0]*(p-x))
    # Every connected incomplete 3-by-4 support modulo arbitrary within-side permutations.
    p,q=3,4
    for rows in it.combinations_with_replacement(range((1<<q)-1),p):
        if not any(rows) or rows[0]&rows[1]&rows[2]:
            continue
        if any(tuple(sorted(sum((row>>i&1)<<perm[i] for i in range(q)) for row in rows))<rows
               for perm in it.permutations(range(q))):
            continue
        case = from_rows("3x4-"+"-".join(map(str,rows)),p,q,rows)
        g=case[1]
        seen={0}
        for _ in g:
            seen|={j for i in seen for j in range(len(g)) if g[i][j]=="o"}
        if len(seen)==p+q:
            yield case
    # Additional Ferrers/intersecting/disjoint holes on larger supports.
    for p,q,rows in [(4,4,[0,1,3,7]),(4,4,[0,1,1,3]),(4,4,[0,1,2,3]),
                     (4,4,[0,1,2,4]),(4,4,[0,3,5,6]),(4,5,[0,1,2,3]),
                     (4,5,[0,1,1,3])]:
        yield from_rows("multi-"+"-".join(map(str,[p,q]+rows)),p,q,rows)
    # Nonbipartite originals: C5 plus pendant vertices. Filling edges is allowed
    # only when their joint installation creates no original triangle.
    for fills in [[(2,5)],[(2,5),(3,6)]]:
        n=7
        g=[["."]*n for _ in range(n)]
        for i,j in [(0,1),(1,2),(2,3),(3,4),(4,0),(0,5),(1,6)]:
            g[i][j]=g[j][i]="o"
        for i,j in fills:
            g[i][j]=g[j][i]="f"
        yield "cycle-exceptions-"+str(len(fills)),["".join(r) for r in g]


def verify_witness(g,order):
    n=len(g)
    h={e for e in it.combinations(range(n),2) if g[e[0]][e[1]]=="o"}
    missing=sorted(set(it.combinations(range(n),2))-h)
    order=[missing[i] for i in order]
    assert sorted(order)==missing
    fills=[e for e in order if g[e[0]][e[1]]=="f"]
    internals=[e for e in order if e not in fills]
    def run(path):
        adj=[set() for _ in range(n)]
        for i,j in h: adj[i].add(j);adj[j].add(i)
        counts={}
        for e in path:
            i,j=e;adj[i].add(j);adj[j].add(i)
            counts[e]=sum(not adj[a]&adj[b] for a,b in h)
        return counts
    orig,front=run(order),run(fills+internals)
    G=sum(orig[e]-front[e] for e in internals)
    loss=sum(len(h)-orig[e] for e in fills)
    assert G>=0 and loss>=0 and G-loss==sum(orig.values())-sum(front.values())
    return {"score":len(h)*(len(h)+1)//2+sum(orig.values()),"G":G,"fill_loss":loss,
            "suffix":[list(e) for e in order]}


def generate(exe):
    entries=list(cases())
    feed="".join(f"{len(g)} 25\n"+"\n".join(g)+"\n" for _,g in entries)
    output=subprocess.run([str(exe)],input=feed,text=True,check=True,capture_output=True).stdout.splitlines()
    data=[]
    for (name,g),line in zip(entries,output,strict=True):
        a,f,z,states,full,*orders=map(int,line.split())
        m=(full-1).bit_count()
        opts=[verify_witness(g,orders[i*m:(i+1)*m]) for i in range(3)]
        assert opts[0]["score"]==a and opts[1]["score"]==f
        assert opts[1]["fill_loss"]==opts[1]["G"]==0
        assert opts[2]["G"]-opts[2]["fill_loss"]==z
        row={"name":name,"graph":g,"arbitrary":a,"fill_first":f,"max_relative_gain":z,
             "orbit_states":states,"labelled_states":full}
        # The check command reconstructs all three witnesses, including omitted duplicates.
        if a>f or name in ["rect-2-2-1-1","rect-2-3-1-1","rect-3-4-1-1",
                             "rect-4-6-1-1","multi-4-5-0-1-2-3","cycle-exceptions-2"]:
            row["witnesses"]=dict(zip(["arbitrary","fill_first","relative"],opts))
        data.append(row)
    return data


def trace_rectangle(record,mode):
    """Expose the four-class state of every actual and projected insertion in a witness."""
    if not record["name"].startswith("rect-"):
        raise ValueError("the four-class trace takes a single rectangle")
    _,p,q,x,y=record["name"].split("-")
    p,q,x,y=map(int,(p,q,x,y))
    X,C,Y,U=(range(0,x),range(x,p),range(p,p+y),range(p+y,p+q))
    g=record["graph"]
    path=list(map(tuple,record["witnesses"][mode]["suffix"]))
    h=sum(row.count("o") for row in g)//2
    adj=[{j for j,mark in enumerate(row) if mark=="o"} for row in g]
    projected=[ns.copy() for ns in adj]
    for i in X:
        for j in Y:
            projected[i].add(j)
            projected[j].add(i)
    steps=[]
    for i,j in path:
        adj[i].add(j)
        adj[j].add(i)
        fill=g[i][j]=="f"
        if not fill:
            projected[i].add(j)
            projected[j].add(i)
        def live(mat,A,B):
            return sum(not mat[u]&mat[v] for u in A for v in B)
        kinds=[(X,U),(C,Y),(C,U)]
        counts=[live(adj,*kind) for kind in kinds]
        short=h-sum(counts) if fill else 0
        extra=0 if fill else sum(counts)-sum(live(projected,*kind) for kind in kinds)
        steps.append({"insert":[i,j],"live_XU_CY_CU":counts,
                      "internally_active_X_C_Y_U":[sum(any((v<p)==(u<p) for v in adj[u])
                                                           for u in pop) for pop in (X,C,Y,U)],
                      "filled_degree_X":[sum(v in adj[u] for v in Y) for u in X],
                      "filled_degree_Y":[sum(u in adj[v] for u in X) for v in Y],
                      "extra_at_internal":extra,"shortfall_at_fill":short})
    assert sum(d["extra_at_internal"] for d in steps)==record["witnesses"][mode]["G"]
    assert sum(d["shortfall_at_fill"] for d in steps)==record["witnesses"][mode]["fill_loss"]
    return steps


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write",action="store_true")
    ap.add_argument("--exe",type=Path)
    ap.add_argument("--trace",metavar="NAME",help="print a stored single-rectangle chronology")
    ap.add_argument("--mode",choices=["arbitrary","fill_first","relative"],default="relative")
    args=ap.parse_args()
    if args.trace:
        records=json.loads((HERE/"rectangle_certificates.json").read_text())
        entry=next((r for r in records if r["name"]==args.trace and "witnesses" in r),None)
        if entry is None:
            ap.error("choose a named rectangle with stored witnesses")
        print(json.dumps(trace_rectangle(entry,args.mode),indent=2))
        return
    with tempfile.TemporaryDirectory() as temp:
        exe=Path(temp)/"finite"
        if args.exe: exe=args.exe.resolve()
        else: subprocess.run(["c++","-O3","-std=c++20",str(HERE/"finite_orders.cpp"),"-o",str(exe)],check=True)
        data=generate(exe)
    path=HERE/"rectangle_certificates.json"
    out=json.dumps(data,sort_keys=True,separators=(",",":"))+"\n"
    if args.write: path.write_text(out)
    else: assert out==path.read_text()
    for cat in ["rect-","3x4-","multi-","cycle-"]:
        rows=[c for c in data if c["name"].startswith(cat)]
        print(cat,len(rows),"cases;",sum(c["arbitrary"]>c["fill_first"] for c in rows),
              "strict optimum gains;",sum(c["max_relative_gain"]>0 for c in rows),
              "positive projected gains; max optimum gain",max(c["arbitrary"]-c["fill_first"] for c in rows))
    print("Largest state space",max(c["labelled_states"] for c in data))
    print("Total exact orbit states",sum(c["orbit_states"] for c in data))


if __name__=="__main__":
    if not __debug__: raise SystemExit("run without -O")
    main()
