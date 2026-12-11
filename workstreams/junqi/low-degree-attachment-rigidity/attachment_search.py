"""Exact optimized interactions for designated triangle-free attachments.
Run --write to regenerate the catalogue, else replay it byte-for-byte.
"""
import argparse
from itertools import combinations, combinations_with_replacement, permutations
import json
from pathlib import Path
import subprocess
import tempfile

HERE=Path(__file__).resolve().parent
PRIOR=HERE.parent/"second-order-rigidity"


def core_masks(a,b):
    """Connected cores through side-preserving isomorphism."""
    for mask in range(1,1<<(a*b)):
        rows=tuple((mask>>(i*b))&((1<<b)-1) for i in range(a))
        if min(rows)==0 or tuple(sorted(rows))!=rows:
            continue
        if any(tuple(sorted(sum(((row>>i)&1)<<p[i] for i in range(b)) for row in rows))<rows
               for p in permutations(range(b))):
            continue
        seen={0}
        for _ in range(a+b):
            seen|={a+j for i in range(a) for j in range(b) if i in seen and rows[i]>>j&1}
            seen|={i for i in range(a) for j in range(b) if a+j in seen and rows[i]>>j&1}
        if len(seen)==a+b:
            yield rows


def graphs(a,b,rows,attachments,internal):
    n=a+b+len(attachments)
    original={(i,a+j) for i in range(a) for j in range(b) if rows[i]>>j&1}
    for k,mask in enumerate(attachments):
        original.update((i,a+b+k) for i in range(a+b) if mask>>i&1)
    original.update((a+b+i,a+b+j) for i,j in internal)
    return tuple("".join("o" if tuple(sorted((i,j))) in original else "." for j in range(n))
                 for i in range(n))


def configurations():
    for a,b in [(2,2),(2,3),(3,2),(3,3)]:
        if (a,b)==(3,3):
            cores=[(3,5,6)]  # K_3,3 minus a perfect matching, every row and column touched
        else:
            cores=[r for r in core_masks(a,b) if min(r)!=(1<<b)-1]
        for rows in cores:
            profiles=list(range(1<<a))
            if (a,b) in ((2,2),(2,3),(3,2)):
                profiles.extend(m<<a for m in range(1,1<<b))
            for x,y in combinations_with_replacement(profiles,2):
                for internal in (0,1):
                    if internal and x&y:
                        continue
                    yield a,b,rows,x,y,internal


def typed_graphs(c):
    a,b,rows,x,y,internal=c
    for name,R in [("full",[(1<<b)-1]*a),("defective",rows)]:
        yield name+"_core",graphs(a,b,R,[],[])
        yield name+"_x",graphs(a,b,R,[x],[])
        yield name+"_y",graphs(a,b,R,[y],[])
        yield name+"_both",graphs(a,b,R,[x,y],[(0,1)] if internal else [])
        if internal:
            yield name+"_delete",graphs(a,b,R,[x,y],[])


def graph_identity(g):
    # Distinct score calculations may share these labelled matrices.
    return str(len(g))+"-"+format(sum(1<<i for i,(a,b) in enumerate(combinations(range(len(g)),2))
                                      if g[a][b]=="o"),"x")


def evaluate(g,order):
    n=len(g)
    pairs=list(combinations(range(n),2))
    orig={e for e in pairs if g[e[0]][e[1]]=="o"}
    h=len(orig)
    missing=[e for e in pairs if e not in orig]
    ranks=[missing[k] for k in order]
    assert sorted(ranks)==missing
    adj=[{j for j in range(n) if g[i][j]=="o"} for i in range(n)]
    value=h*(h+1)//2
    for u,v in ranks:
        adj[u].add(v); adj[v].add(u)
        value+=sum(not adj[a]&adj[b] for a,b in orig)
    return value


def run(exe):
    cases=list(configurations())
    all_g={graph_identity(g):g for c in cases for _,g in typed_graphs(c)}
    entries=sorted(all_g.items())
    feed="".join(f"{len(g)} 23\n"+"\n".join(g)+"\n" for _,g in entries)
    output=subprocess.run([str(exe)],input=feed,text=True,capture_output=True,check=True).stdout.splitlines()
    table={}
    for (ident,g),line in zip(entries,output,strict=True):
        v,f,relative,orbits,allstates,*indices=map(int,line.split())
        m=allstates.bit_length()-1
        assert v==f and relative==0 and len(indices)==3*m
        witness=indices[:m]
        assert evaluate(g,witness)==v
        table[ident]={"score":v,"order":witness}
    ledger=[]
    for c in cases:
        a,b,rows,x,y,I=c
        ids={name:graph_identity(g) for name,g in typed_graphs(c)}
        q={name:table[key]["score"] for name,key in ids.items()}
        # Centered dependence of adding precisely the supplied roots on the core holes.
        interaction={}
        for suffix in ["x","y","both"]:
            interaction[suffix]=q["defective_"+suffix]-q["defective_core"]-q["full_"+suffix]+q["full_core"]
        superadd=interaction["both"]-interaction["x"]-interaction["y"]
        row={"a":a,"b":b,"core_rows":rows,"roots":[x,y],"internal":I,"ids":ids,
             "core_hole_effect":interaction,"shared_excess":superadd}
        if I: row["edge_promotion"]=q["defective_both"]-q["defective_delete"]
        ledger.append(row)
    return {"graph_ids":"n-hex(edge bitset in lexicographic zero-based pair order)",
            "orders":"suffix indices among nonoriginal pairs in lexicographic order",
            "graphs":table,"cases":ledger}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--exe",type=Path)
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        exe=Path(folder)/"finite"
        if args.exe: exe=args.exe.resolve()
        else: subprocess.run(["c++","-O3","-std=c++20",str(PRIOR/"finite_orders.cpp"),"-o",str(exe)],check=True)
        data=run(exe)
    path=HERE/"attachment_certificates.json"
    raw=json.dumps(data,separators=(",",":"),sort_keys=True)+"\n"
    if args.write: path.write_text(raw)
    else: assert path.read_text()==raw
    print("Exact attachment comparisons:",len(data["cases"]),"labelled profile records and",
          len(data["graphs"]),"distinct graph optima.")
    for name,pick in [("core-hole attachment effect",lambda c:c["core_hole_effect"]["both"]),
                       ("excess over sum of one-root effects",lambda c:c["shared_excess"]),
                       ("promotion of the exceptional edge",lambda c:c.get("edge_promotion"))]:
        values=[pick(c) for c in data["cases"] if pick(c) is not None]
        print(name,min(values),max(values),"(negative/zero/positive counts)",
              *(sum((v>0)-(v<0)==i for v in values) for i in (-1,0,1)))


if __name__=="__main__":
    if not __debug__: raise SystemExit("run without -O")
    main()
