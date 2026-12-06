from itertools import combinations, product
from random import Random
from math import ceil, sqrt
import csv

def edge(a,b): return tuple(sorted((a,b)))
def sets(p,q,r):
    A=list(range(p));B=list(range(p,p+q));Z=list(range(p+q,p+q+r))
    return A,B,Z

def prefix(A,B): return list(product(A,B))
def scores(A,B,Z,order):
    # Direct triangle test for old core edges; prefix is implicit.
    old=prefix(A,B);adj=[set() for _ in A+B+Z]
    for u,v in old:adj[u].add(v);adj[v].add(u)
    out=[]
    for u,v in order:
        adj[u].add(v);adj[v].add(u)
        out.append(sum(not(adj[x]&adj[y]) for x,y in old))
    return out

def canonical(A,B,Z,order):
    S=[set(A),set(B)];seen=[set(),set()];act=[[],[]];labels={}
    def side(e):
        for j in (0,1):
            if set(e)<=S[j]:return j
        return -1
    for e in order:
        j=side(e)
        if j>=0:
            for v in e:
                if v not in seen[j]:seen[j].add(v);act[j].append(v)
    for j,V in enumerate([A,B]):labels.update(zip(act[j],V))
    labels.update((z,z) for z in Z)
    queues=[iter([(V[i],V[j]) for j in range(1,len(V)) for i in range(j)]) for V in [A,B]]
    out=[next(queues[side(e)]) if side(e)>=0 else edge(*(labels[v] for v in e)) for e in order]
    return out

def pack(A,B,order):
    S=[set(A),set(B)];core=[[ (V[i],V[j]) for j in range(1,len(V)) for i in range(j)] for V in [A,B]]
    tails=set(e for V in [A,B] for j in range(1,len(V)) for e in [(V[i],V[j]) for i in range(1,j)])
    out=[]
    for e in order:
        if e in tails:continue
        out.append(e)
        for V in [A,B]:
            if e[0]==V[0] and e[1] in V[1:]:
                j=V.index(e[1]);out.extend((V[i],V[j]) for i in range(1,j))
    assert sorted(out)==sorted(order)
    return out

def safe_and_segregate(A,B,Z,order):
    m=len(A)+len(B);side={v:0 for v in A}|{v:1 for v in B}
    core=[e for e in order if e[1]<m]; T=len(core)
    active=[set(A),set(B)];states=[(len(A),len(B))];death={};events=[0]
    for t,e in enumerate(core,1):
        j=side[e[0]];new=active[j]&set(e)
        for v in new:death[v]=t
        active[j]-=new;states.append(tuple(map(len,active)))
        if new:events.append(t)
    t=0;times={z:{} for z in Z};orig_loss=0
    active=[set(A),set(B)];neigh={z:[set(),set()] for z in Z};k=0
    for e in order:
        u,v=e
        if v<m:
            t+=1;j=side[u];active[j]-=set(e)
        elif u<m:
            times[v][u]=t;neigh[v][side[u]].add(u)
        k=max(k,max((min(len(neigh[z][0]&active[0]),len(neigh[z][1]&active[1])) for z in Z),default=0))
    h=max(1,ceil(sqrt(m*max(1,k))))
    bounds=events[::h];bounds=sorted(set(bounds+[T]));idx=0
    val=lambda t:states[t][0]*states[t][1]
    original_potential=sum(val(t) for tm in times.values() for t in tm.values())
    repaired={}
    for z,tm in times.items():
        rt={v:min(death[v],next(b for b in bounds if b>=t)) if t<death[v] else death[v] for v,t in tm.items()}
        for b in bounds:
            ns=[ [v for v in V if rt[v]<=b<death[v]] for V in [A,B]]
            assert min(map(len,ns))<=k
            for v in min(ns,key=len):rt[v]=death[v]
        repaired[z]=rt
    def schedule(times):
        at=[[] for _ in range(T+1)]
        for z,tm in times.items():
            for v,t in tm.items():at[t].append(edge(z,v))
        out=list(at[0])
        for t,e in enumerate(core,1):out.append(e);out.extend(at[t])
        out.extend(combinations(Z,2));return out
    base=sum(val(t) for t in range(1,T+1));pot=sum(val(t) for tm in repaired.values() for t in tm.values())
    assert sum(scores(A,B,Z,schedule(repaired)))==base+pot
    assert original_potential-pot<=len(Z)*(2*m*m*h+k*m*m*(ceil(m/h)+2))
    segregated={}
    for z in Z:
        opts=[{v:0 if v in V else death[v] for v in A+B} for V in [A,B]]
        segregated[z]=max(opts,key=lambda tm:sum(val(t) for t in tm.values()))
        assert sum(val(t) for t in segregated[z].values())>=sum(val(t) for t in repaired[z].values())
    out=schedule(segregated)
    assert sum(scores(A,B,Z,out))>=base+pot
    # Move all cross edges to front, preserving core score at least.
    a=set(A);b=set(B)
    for z,tm in segregated.items():
        if all(tm[v]==0 for v in A):b.add(z)
        else:a.add(z)
    cross=[e for e in out if (e[0] in a)!=(e[1] in a)]
    rest=[e for e in out if e not in set(cross)]
    assert sum(scores(A,B,Z,cross+rest))>=sum(scores(A,B,Z,out))
    return k,h

rng=Random(1616);rows=[]
for p,q,r in [(2,2,1),(2,3,2),(3,3,3),(4,5,2),(6,7,4),(10,12,5)]:
    A,B,Z=sets(p,q,r);old=set(prefix(A,B));remaining=[e for e in combinations(A+B+Z,2) if e not in old];count=100 if p<10 else 30
    gains=[];ks=[]
    for _ in range(count):
        order=remaining.copy();rng.shuffle(order)
        c=canonical(A,B,Z,order);s=scores(A,B,Z,order);sc=scores(A,B,Z,c);assert all(x<=y for x,y in zip(s,sc))
        packed=pack(A,B,c);sp=scores(A,B,Z,packed);assert sum(sp)>=sum(sc)
        k,h=safe_and_segregate(A,B,Z,packed);ks.append(k);gains.append(sum(sp)-sum(s))
    rows.append((p,q,r,count,min(gains),max(gains),max(ks)));print(rows[-1],flush=True)
with open('results.csv','w') as f:
    w=csv.writer(f);w.writerow(['p','q','isolates','trials','min_canonical_pack_gain','max_canonical_pack_gain','max_mixed_count']);w.writerows(rows)
print('PASS:',sum(r[3] for r in rows),'random full suffixes, direct triangle tests, repair, safe segregation, and prefix completion')
