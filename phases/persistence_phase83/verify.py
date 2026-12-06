from fractions import Fraction as F
from itertools import combinations
from random import Random
from pathlib import Path
import csv
P=Path(__file__).parent
rng=Random(8300)
def e(u,v): return tuple(sorted((u,v)))
def live(n,order,H):
    adj=[set() for _ in range(n)]; seen=set(); result=[]; last={}
    for i,(u,v) in enumerate(order):
        adj[u].add(v);adj[v].add(u);seen.add((u,v))
        L={f for f in H & seen if not (adj[f[0]] & adj[f[1]])}
        result.append(L)
        for f in L:last[f]=i
    return result,last

def test_completion(weights,edges,prob,eta):
    cl=[i for i,w in enumerate(weights) for _ in range(w)]; n=len(cl)
    K=set(combinations(range(n),2)); J={f for f in K if e(cl[f[0]],cl[f[1]]) in edges}
    H={f for f in J if rng.random()>prob}; D=J-H
    md=[sum(v in f for f in D) for v in range(n)]
    good={v for v in range(n) if md[v]<=eta}; goodH={f for f in H if set(f)<=good}
    prefix=list(H); suffix=list(K-H);rng.shuffle(prefix);rng.shuffle(suffix);order=prefix+suffix
    L,last=live(n,order,H);pos={f:i for i,f in enumerate(order)}
    R=set(); pairs=0
    for u in range(n):
        for j in range(len(weights)):
            witness=[v for v in range(n) if v!=u and e(u,v) in goodH and e(cl[v],j) in edges]
            if not witness: continue
            v=max(witness,key=lambda v:last[e(u,v)])
            add={e(u,z) for z in range(n) if z!=u and cl[z]==j and e(u,z) not in J and pos[e(u,z)]<=last[e(u,v)]}
            assert all(e(v,z) in D for z in range(n) if z!=u and e(u,z) in add)
            assert len(add)<=md[v]<=eta
            R|=add;pairs+=1
    new=prefix+sorted(D)+[f for f in suffix if f not in D|R]+[f for f in suffix if f in R]
    assert len(new)==len(K) and set(new)==K
    Ln,_=live(n,new,J);pn={f:i for i,f in enumerate(new)}
    for i,f in enumerate(order):
        if f not in R: assert L[i]&goodH <= Ln[pn[f]]
    old=sum(map(len,L)); score=sum(map(len,Ln));bad=len(H-goodH)
    assert old-score<=bad*len(K)+len(H)*len(R)
    assert len(R)<=pairs*eta
    maxdeg=max((sum(v in f for f in H) for v in range(n)),default=0)
    assert bad*eta<=2*len(D)*maxdeg
    # Specialized C5 bound with per-class missing degree caps, no trimming.
    if len(weights)==5 and edges=={e(i,(i+1)%5) for i in range(5)} and len(good)==n:
        caps=[max(md[v] for v in range(n) if cl[v]==i) for i in range(5)]
        assert len(R)<=sum(weights[i]*(max(caps[(i-1)%5],caps[(i+1)%5])+caps[(i-1)%5]+caps[(i+1)%5]) for i in range(5))
    return len(order),len(R),old,score

templates=[(2,{(0,1)}),(5,{e(i,(i+1)%5) for i in range(5)}),(7,{e(i,(i+1)%7) for i in range(7)}),(8,{e(i,(i+d)%8) for i in range(8) for d in (3,4,5)}),(4,{(0,1),(1,2),(2,3)})]
states=0; trials=0; postponed=0; losses=0
with open(P/'completion_tests.csv','w') as f:
    writer=csv.writer(f);writer.writerow(['template','n','missing_probability','eta','states','postponed','original_score','completed_score'])
    for k,edges in templates:
        for _ in range(160):
            weights=[rng.randint(1,4) for i in range(k)]; n=sum(weights);prob=rng.choice([.05,.15,.3,.6]);eta=rng.choice([1,2,3,n]);s,r,o,c=test_completion(weights,edges,prob,eta)
            states+=s;trials+=1;postponed+=r;losses+=o>c;writer.writerow([k,n,prob,eta,s,r,o,c])
# Core peeling finite bound and degree-profile identities.
for _ in range(2000):
    weights=[rng.randint(1,20) for i in range(5)];m=sum(weights);w=[F(v,m) for v in weights];d=[w[(i-1)%5]+w[(i+1)%5] for i in range(5)];tau=min(d);h=sum(w[i]*w[(i+1)%5] for i in range(5));sl=[v-tau for v in d];
    assert all(w[i]==(d[i]+d[(i-1)%5]+d[(i+1)%5]-d[(i-2)%5]-d[(i+2)%5])/2 for i in range(5))
    assert h<=1-4*tau+5*tau*tau
    assert all(wi<=1-2*tau for wi in w)
    assert 2*sum(w[i]*(sl[(i-1)%5]+sl[(i+1)%5]) for i in range(5))<=2*(2-4*tau)*(2-5*tau)
# Check degree peeling bound on triangle-free subgraphs of C5 or bipartite templates.
for _ in range(1000):
    k,edges=rng.choice(templates); weights=[rng.randint(1,6) for _ in range(k)]; cl=[i for i,w in enumerate(weights) for _ in range(w)]; n=len(cl);H={f for f in combinations(range(n),2) if e(cl[f[0]],cl[f[1]]) in edges and rng.random()>.2};U=set(range(n));tau=F(3,8)
    while U:
        deg={v:sum(v in f and set(f)<=U for f in H) for v in U};v=min(deg,key=deg.get)
        if deg[v]>tau*len(U):break
        U.remove(v)
    m=len(U);hm=sum(set(f)<=U for f in H)
    assert len(H)-hm<=tau*F(n*(n+1)-m*(m+1),2)
    assert hm<=F(m*m,4)
# Recomputed K=8 certificate, exact arithmetic.
rows=list(csv.reader(open(P/'equal_grid8.csv'))); assert len(rows)==15*8**2
assert [int(row[0]) for row in rows]==list(range(1,15*8**2+1))
U=F(1,50)+F(sum(int(row[1]) for row in rows),1250*8**4)
assert U==F(105221,2560000)
tau=F(399,1000); upper=U*(5*(1-2*tau))**4; repair=2*(1-4*tau+5*tau*tau)*(2-4*tau)*(2-5*tau); total=upper+repair
assert total==F(11156192624821,256000000000000) < F(437272,10000000)
assert (F(1945,10000)-F(3,16))/(F(13,64)-F(3,16))==F(56,125)
assert (F(1945,10000)-F(3,16))/(F(1,4)-F(3,16))==F(14,125)
print('Completion trials',trials,'original edge-event states',states,'postponed edges',postponed,'instances with lower completed score',losses)
print('C5 rational degree profiles 2000; peeling tests 1000')
print('Recomputed equal C5 bound',U,float(U))
print('High minimum degree general nonbipartite upper',total,float(total),'repair',float(repair))
print('All assertions passed.')
