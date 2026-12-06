"""Exact full-block snapshot lifting and a macroscopic incompatibility example."""
from itertools import combinations
from random import Random
from pathlib import Path
import csv
import networkx as nx

def edges(n): return list(combinations(range(n),2))

def solve(n,H,targets,weights,lam):
    H=set(H); R=[e for e in edges(n) if e not in H]; M=len(R)
    idx={e:i for i,e in enumerate(R)}
    W={e:[sum(1<<idx[f] for f in [tuple(sorted((e[0],z))),tuple(sorted((e[1],z)))] if f in idx) for z in range(n) if z not in e] for e in H}
    assert all(t for ww in W.values() for t in ww)
    c=[0]*(1<<M)
    for s in range(1,1<<M):
        b=s&-s;c[s]=c[s^b]+weights[R[b.bit_length()-1]]
    dp=[0]*(1<<M)
    for A,l in zip(targets,lam):
        # maximize over submasks of the later state
        for i in range(M):
            b=1<<i
            for s in range(1<<M):
                if s&b: dp[s]=max(dp[s],dp[s^b])
        ww=[t for e in A for t in W[e]]
        for s in range(1<<M):
            dp[s]=dp[s]+l*c[s] if dp[s]>=0 and all(s&t!=t for t in ww) else -1
    return max(dp),1<<M

def lift(H,targets,sizes,lam):
    n=len(sizes); labels=[i for i,a in enumerate(sizes) for _ in range(a)]
    F=set(H); A=[set(t) for t in targets]
    def expand(E):return {e for e in edges(len(labels)) if tuple(sorted((labels[e[0]],labels[e[1]]))) in E}
    cross,states=solve(n,F,A,{e:sizes[e[0]]*sizes[e[1]] for e in edges(n)},lam)
    internal=sum(l*sum(a*(a-1)//2 for i,a in enumerate(sizes) if not any(i in e for e in T)) for T,l in zip(A,lam))
    return cross+internal,expand(F),[expand(T) for T in A],states

def path_example():
    H={(0,1),(0,4),(1,2),(2,3)};A={(0,1),(0,4),(2,3)};B=A-{(2,3)}
    rows=[]
    for l in range(1,11):
        for m in range(1,11):
            cross,_=solve(5,H,[A,B],{e:1 for e in edges(5)},[l,m])
            assert cross==2*l+3*m-min(l,m)
            for r in [1,2,3,5,10,20,100]:
                v,_,_,_=lift(H,[A,B],[r]*5,[l,m])
                assert v==(2*l+3*m-min(l,m))*r*r+m*r*(r-1)
                rows.append([r,l,m,2*r*r,4*r*r-r,v,min(l,m)*r*r])
    return rows

def main():
    rng=Random(1707); rows=[]; work=0
    graphs=[g for g in nx.graph_atlas_g() if 2<=len(g)<=5 and g.number_of_edges()>0 and not any(nx.triangles(g).values())]
    for _ in range(100):
        while True:
            g=rng.choice(graphs);n=len(g);H={tuple(sorted(e)) for e in g.edges()};a=[rng.randint(1,2) for _ in range(n)]
            if sum(a)>7:continue
            h=sum(a[i]*a[j] for i,j in H);M=sum(a)*(sum(a)-1)//2-h
            if M<=15:break
        targets=[set(H)]
        for j in range(rng.randint(1,2)):
            targets.append({e for e in targets[-1] if rng.random()<.65})
        lam=[rng.randint(1,5) for t in targets]
        pred,HH,TT,_=lift(H,targets,a,lam)
        exact,states=solve(sum(a),HH,TT,{e:1 for e in edges(sum(a))},lam)
        assert pred==exact
        work+=states*len(lam)
        rows.append([n,str(sorted(H)),str(a),str([sorted(t) for t in targets]),str(lam),pred,exact,states])
    with open('macro_lifting.csv','w') as f:
        w=csv.writer(f);w.writerow(['template_n','prefix','sizes','targets','stage_weights','lifted','full_exact','suffix_masks']);w.writerows(rows)
    p=path_example()
    with open('macro_path.csv','w') as f:
        w=csv.writer(f);w.writerow(['r','lambda','mu','capacity_A','capacity_B','joint','gap']);w.writerows(p)
    print('independent full-graph lifting checks',len(rows),'stage-mask evaluations',work,'path exact weight/scale checks',len(p),'failures 0')
if __name__=='__main__':main()
