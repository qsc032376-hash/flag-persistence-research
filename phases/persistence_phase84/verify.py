from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random
import csv
from pathlib import Path
ROOT=Path(__file__).parent
rng=Random(84001)

def norm(u,v):return (min(u,v),max(u,v))
def successful(n,H,order):
    A=[0]*n; present=[]; S=[]
    H=set(H)
    for u,v in order:
        A[u]|=1<<v; A[v]|=1<<u
        if (u,v) in H:present.append((u,v))
        for x,y in present:
            if x!=u and x!=v and y!=u and y!=v and not (A[x]&A[y]):
                S.append((tuple(sorted((u,v,x,y))),(x,y),(u,v)))
    return S

def gen(n,typ):
    edges=list(combinations(range(n),2)); rng.shuffle(edges)
    if typ==0:
        A=[0]*n; H=[]
        for u,v in edges:
            if not(A[u]&A[v]) and rng.random()<.83:
                H.append((u,v));A[u]|=1<<v;A[v]|=1<<u
    else:
        g=[2,5,7,9][typ-1]; labels=[rng.randrange(g) for _ in range(n)]
        H=[(u,v) for u,v in edges if ((labels[u]-labels[v])%g in (1,g-1)) and rng.random()<.85]
    U=list(set(edges)-set(H));rng.shuffle(U);rng.shuffle(H)
    return H,H+U

def poly(S,w):return sum((w[i]*w[j]*w[k]*w[l] for (i,j,k,l),e,f in S), F(0))

rows=[]; checks=states=pairs=clonechecks=0
for trial in range(1000):
    n=rng.randint(5,23);H,order=gen(n,trial%5); HS=set(H)
    deg=[0]*n; A=[set() for _ in range(n)]
    for u,v in H:deg[u]+=1;deg[v]+=1;A[u].add(v);A[v].add(u)
    S=successful(n,H,order);pairs+=len(S);states+=len(order)
    R=[0]*n
    for vs,e,f in S:
        for v in vs:R[v]+=1
    assert sum(R)==4*len(S)
    # each matching of four distinct vertices is counted at most once
    assert len({(vs,tuple(sorted((e,f)))) for vs,e,f in S})==len(S)
    h=len(H);D=max(deg)
    for v in range(n):
        d=deg[v]; dv=sorted((deg[u] for u in range(n) if u!=v and u not in A[v]),reverse=True)
        pref=[0]
        for x in dv:pref.append(pref[-1]+x)
        first=d*comb(n-2,2)-2*comb(d,3)
        star=sum(min(h-d,pref[n-1-k]) for k in range(d+1,n))
        cap=first+star
        assert R[v]<=cap, (trial,v,R[v],cap)
        assert cap<=first+sum(min(h,D*(n-1-k)) for k in range(d+1,n))
        dn,hn,Dn=F(d,n),F(h,n*n),F(D,n)
        if D:
            I=(hn*(1-dn)-hn*hn/(2*Dn)) if dn<=1-hn/Dn else Dn*(1-dn)**2/2
            assert F(R[v],n**3)<= F(dn,2)+I
            # cubic correction with finite rounding, d^3/3 - d^2/n + 2d/(3n^2)
            assert F(R[v],n**3)<= F(dn,2)+I-dn**3/3+dn**2/n
        checks+=1
    # rational reweighting certificate
    p=F(len(S),n**4); a=[F(x,n**3) for x in R]; mu=4*p
    assert all(0<=x<=F(1,2) for x in a)
    z=[x-mu for x in a]; var=sum(x*x for x in z)/n
    w=[(1+x/2)/n for x in z]
    assert sum(w)==1 and min(w)>=0
    pw=poly(S,w)
    assert pw>=p+F(1,4)*var
    if trial<60:
        # Explicit finite clone verification: template edge blocks, then internal edges.
        # Keep every one of the successful template pairs with four distinct classes.
        nn=rng.randint(4,7); HH,oo=gen(nn,trial%5); SS=successful(nn,HH,oo)
        counts=[rng.randint(1,3) for _ in range(nn)]
        classes=[]; at=0
        for c in counts:classes.append(list(range(at,at+c)));at+=c
        blocks={e:[norm(u,v) for u in classes[e[0]] for v in classes[e[1]]] for e in oo}
        HH2=[f for e in HH for f in blocks[e]]
        oo2=[f for e in oo for f in blocks[e]]+[f for cl in classes for f in combinations(cl,2)]
        SS2=successful(at,HH2,oo2)
        lower=sum(counts[i]*counts[j]*counts[k]*counts[l] for (i,j,k,l),e,f in SS)
        assert len(SS2)>=lower
        clonechecks+=1
    rows.append([trial,n,h,D,len(S),float(var),float(pw-p)])
with (ROOT/'tests.csv').open('w',newline='') as f:
    writer=csv.writer(f);writer.writerow(['trial','n','prefix_edges','max_degree','disjoint_pairs','marginal_variance','reweight_gain']);writer.writerows(rows)

B=F('0.0437272')
with (ROOT/'degree_thresholds.csv').open('w',newline='') as f:
    writer=csv.writer(f);writer.writerow(['max_degree_cap','low_degree_cap','limiting_marginal_upper','gap_below_4B'])
    for D,d in [(F(2,5),F(2,25)),(F(21,50),F(3,50)),(F(9,20),F(11,500)),(F(23,50),F(89,10000))]:
        r=3*D/8+(1-D)*d/2-d**3/3
        assert r<4*B
        assert (1-D)/2-d*d>0
        writer.writerow([str(D),str(d),str(r),str(4*B-r)])
# Exact algebra for the universal variance constant
M=F(1,2); lam=F(1,2)
const=lam-M*(F(3,2)*lam**2+M*lam**3+M**2*lam**4/4)
assert const==F(143,512) and const>F(1,4)
# Odd-girth peeling verification on random cycle blowups (and subgraphs).
def bipartite(adj,V):
    col={}
    for x in V:
        if x in col:continue
        col[x]=0; stack=[x]
        while stack:
            u=stack.pop()
            for v in adj[u]&V:
                if v in col:
                    if col[v]==col[u]:return False
                else:col[v]=1-col[u];stack.append(v)
    return True
for trial in range(600):
    n=rng.randint(7,60);g=rng.choice([7,9,11,13]);l=[rng.randrange(g) for _ in range(n)]
    adj=[set() for _ in range(n)]
    for u,v in combinations(range(n),2):
        if (l[u]-l[v])%g in (1,g-1) and rng.random()<.9:
            adj[u].add(v);adj[v].add(u)
    h=sum(map(len,adj))//2;V=set(range(n))
    while V:
        u=min(V,key=lambda v:len(adj[v]&V))
        if g*len(adj[u]&V)>2*len(V):break
        V.remove(u)
    m=len(V);assert bipartite(adj,V)
    assert F(h)<=F(m*m,4)+F(n*(n+1)-m*(m+1),g)
print('Random triangle-free prefix filtrations:',len(rows))
print('Edge-event states:',states,'successful disjoint pairs:',pairs,'vertex marginal checks:',checks)
print('Exact rational reweighting checks:',len(rows),'explicit clone checks:',clonechecks)
print('Variance gain constant:',const)
print('Odd-girth peeling tests: 600; degree threshold certificates: 4')
print('All assertions passed.')
