from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import csv,random
P=Path(__file__).parent

def setup(a,b,c,e):
    p=a+c;n=p+b+e
    A=set(range(a));C=set(range(a,p));B=set(range(p,p+b));E=set(range(p+b,n))
    edge=lambda u,v:tuple(sorted((u,v)))
    H={edge(u,v) for u in A|C for v in B}|{edge(u,v) for u in A for v in E}
    M={edge(u,v) for u in C for v in E}
    return n,A,B,C,E,H,M

def exact(n,H):
    U=tuple(set(combinations(range(n),2))-H);N=len(U)
    @lru_cache(None)
    def f(mask):
        G=H|{U[i] for i in range(N) if mask>>i&1}
        adj=[set() for _ in range(n)]
        for u,v in G:adj[u].add(v);adj[v].add(u)
        live=sum(not(adj[u]&adj[v]) for u,v in H)
        if mask==(1<<N)-1:return live
        return live+max(f(mask|1<<i) for i,(u,v) in enumerate(U) if not(mask>>i&1) and adj[u]&adj[v])
    return len(H)*(len(H)-1)//2+f(0)

def score(n,order,h):
    adj=[set() for _ in range(n)];G=set();s=0
    for i,(u,v) in enumerate(order):
        assert bool(adj[u]&adj[v])==(i>=h)
        adj[u].add(v);adj[v].add(u);G.add((u,v));s+=sum(not(adj[x]&adj[y]) for x,y in G)
    return s

def lb(a,b,c,e):
    p=a+c;l=c*e;R=comb(e+1,2)
    return l*(l+1)//2+a*c*e*(e+1)//2+c*comb(e+1,3)-p*R

def random_test(a,b,c,e,rng):
    n,A,B,C,E,H,M=setup(a,b,c,e);v=min(B);es=sorted(E)
    I=set(combinations(sorted(E|{v}),2));adj=[set() for _ in range(n)]
    for x,y in H:adj[x].add(y);adj[y].add(x)
    remain=I|M;block=[]
    while remain:
        f=rng.choice(sorted((x,y) for x,y in remain if adj[x]&adj[y]));remain.remove(f);block.append(f);x,y=f;adj[x].add(y);adj[y].add(x)
    Kblock=[]
    for j,y in enumerate(es):Kblock.extend(tuple(sorted((x,y))) for x in [v]+es[:j])
    rest=sorted(set(combinations(range(n),2))-H-M-I)
    K=sorted(H|M)+Kblock+rest;Porder=sorted(H)+block+rest
    diff=score(n,K,len(H|M))-score(n,Porder,len(H))
    assert diff>=lb(a,b,c,e),(a,b,c,e,diff,lb(a,b,c,e))

if __name__=='__main__':
    rows=list(csv.DictReader((P/'results.csv').open()));cases=0
    for r in rows:
        n,a,b,c,e=[int(r[k]) for k in ('n','a','b','c','e')]
        if n>7:continue
        n,A,B,C,E,H,M=setup(a,b,c,e)
        assert exact(n,H)==int(r['p4_opt']);assert exact(n,H|M)==int(r['complete_opt']);cases+=1
    print(f'Independent Python set-based exact DP: {cases}/{cases} cases, both optima matched.')
    rng=random.Random(1919)
    for _ in range(400):random_test(*(rng.randint(1,5) for _ in range(4)),rng)
    print('Restricted-block inequality: 400/400 random legal interleavings, direct triangle scan.')
    print('Random testing is not proof of unrestricted optimality.')
