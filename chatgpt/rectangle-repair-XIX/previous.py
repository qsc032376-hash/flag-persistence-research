from itertools import combinations, product
from functools import lru_cache
import random, networkx as nx

def edge(u,v): return tuple(sorted((u,v)))
def alive(n,H,G):
    return {e for e in H if not any(edge(e[0],w) in G and edge(e[1],w) in G for w in range(n) if w not in e)}
def trace(n,H,order):
    G=set(H); out=[]
    for f in order:
        G.add(f); out.append(alive(n,H,G))
    return out

def repair(n,H,J,order):
    assert H <= J and len(order)==len(set(order))
    P=J-H; T=[f for f in order if f not in P]; ix={f:i for i,f in enumerate(T)}
    pairs=[]; gains=0; G=set(H)
    for f,L in zip(order,trace(n,H,order)):
        G.add(f)
        if f in P:
            gains+=len(H)-len(L); continue
        t=ix[f]
        for e in L:
            W=set()
            for z in range(n):
                if z in e: continue
                a,b=edge(e[0],z),edge(e[1],z)
                for p,g in [(a,b),(b,a)]:
                    if p in P and g in ix and ix[g]<=t: W.add(ix[g])
            pairs.append((e,t,frozenset(W)))
    self_count=sum(t in W for e,t,W in pairs)
    good=[(e,t,W) for e,t,W in pairs if t not in W]
    cost=[0]*len(T)
    for e,t,W in good: cost[t]+=1
    G=nx.DiGraph(); src='s'; sink='t'; G.add_nodes_from([src,sink]); inf=len(pairs)+1
    for t,c in enumerate(cost): G.add_edge(src,('event',t),capacity=c)
    for k,(e,t,W) in enumerate(good):
        if W:
            p=('pair',k);G.add_edge(p,sink,capacity=1)
            for g in W: G.add_edge(('event',g),p,capacity=inf)
    cut,(left,right)=nx.minimum_cut(G,src,sink)
    keep={t for t in range(len(T)) if ('event',t) in left}
    loss=lambda K:sum(t not in K or bool(W&K) for e,t,W in pairs)
    assert loss(keep)<=self_count+cut
    actual=trace(n,J,[T[t] for t in sorted(keep)])
    assert sum(len(L&H) for L in actual)>=len(pairs)-loss(keep)
    new_alive=dict(zip(sorted(keep),actual))
    assert sum(t in keep and e in new_alive[t] for e,t,W in pairs)==len(pairs)-loss(keep)
    repaired=[T[t] for t in sorted(keep)]+[T[t] for t in range(len(T)) if t not in keep]
    qH=len(H)*(len(H)+1)//2+sum(map(len,trace(n,H,order)))
    qJ=len(J)*(len(J)+1)//2+sum(map(len,trace(n,J,repaired)))
    base=len(P)*(len(P)+1)//2+gains
    assert qJ-qH>=base-loss(keep)>=base-self_count-cut
    opt=None
    if len(T)<=11:
        opt=min(loss({i for i in range(len(T)) if mask>>i&1}) for mask in range(1<<len(T)))
        assert opt<=loss(keep)
    return base-self_count-cut,qJ-qH,opt,loss(keep),len(pairs),self_count,base

def solve(n,H):
    E=set(combinations(range(n),2));T=sorted(E-H); m=len(T); full=(1<<m)-1
    masks={f:1<<i for i,f in enumerate(T)}
    W=[]
    for e in H:
        W.append([masks.get(edge(e[0],z),0)|masks.get(edge(e[1],z),0) for z in range(n) if z not in e])
    @lru_cache(None)
    def live(s):return sum(all(s&w!=w for w in ws) for ws in W)
    @lru_cache(None)
    def dp(s):
        if s==full or not live(s):return 0
        return max(live(s|1<<i)+dp(s|1<<i) for i in range(m) if not s>>i&1)
    s=0;O=[]
    while s!=full:
        i=max((i for i in range(m) if not s>>i&1),key=lambda i:live(s|1<<i)+dp(s|1<<i))
        O.append(T[i]);s|=1<<i
    return len(H)*(len(H)+1)//2+dp(0),O

def repartition(n,H,J,order):
    R=H-J;H0=H&J;O=sorted(R)+order
    deleted=len(R)*(len(R)+1)//2+sum(len(L&R) for L in trace(n,H,order))
    b,actual,*_=repair(n,H0,J,O)
    return b-deleted,actual-deleted

def main():
    rng=random.Random(1818); totals=[0]*6
    for _ in range(240):
        n=rng.randint(4,7); E=list(combinations(range(n),2));rng.shuffle(E);J=set()
        for f in E:
            if rng.random()<.6 and alive(n,{f},J|{f}):J.add(f)
        H={f for f in J if rng.random()<.65};O=list(set(E)-H);rng.shuffle(O)
        b,a,opt,loss,pairs,selfc,base=repair(n,H,J,O)
        totals[0]+=1;totals[1]+=pairs;totals[2]+=selfc;totals[3]+=b>0;totals[4]+=opt is not None;totals[5]+=opt is not None and opt==loss
    print('random patches, successful pairs, self-blocked, positive bound, exact subset tests, mincut repair exact:',totals)
    rows=[]
    for n in range(4,8):
        for cuts in combinations(range(1,n),3):
            V=[range(a,b) for a,b in zip((0,)+cuts,cuts+(n,))];w=tuple(map(len,V));H={edge(u,v) for i in range(3) for u in V[i] for v in V[i+1]}
            q,O=solve(n,H); A=set(V[0])|set(V[2]);J={edge(u,v) for u in A for v in range(n) if v not in A}
            b,a,*_=repair(n,H,J,O);bestb,besta=b,a
            for mask in range(1,8):
                X={v for i in range(4) if mask>>i&1 for v in V[i]};K={edge(u,v) for u in X for v in range(n) if v not in X}
                bb,aa=repartition(n,H,K,O);bestb=max(bestb,bb);besta=max(besta,aa)
            rows.append((w,q,b,a,bestb,besta))
    print('P4 rows, same cut positive certified, any cut positive certified, any constructed improvement:',len(rows),sum(r[2]>0 for r in rows),sum(r[4]>0 for r in rows),sum(r[5]>0 for r in rows))
    print('first rows:',rows[:8]);print('repartition rescues:',[r for r in rows if r[2]<=0<r[4]][:10]);print('all assertions passed')
if __name__=='__main__': main()
