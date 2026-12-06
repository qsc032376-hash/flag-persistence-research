from itertools import combinations
from fractions import Fraction as F
from math import comb
import random

def successful(n,H,order):
    adj=[set() for _ in range(n)]; present=set(); pairs=[]
    for f in order:
        u,v=f;adj[u].add(v);adj[v].add(u);present.add(f)
        for e in H & present:
            a,b=e
            if not adj[a]&adj[b]:pairs.append((e,f))
    return pairs

def run():
    rng=random.Random(20261206); count=0; samples=0; clones=0
    for _ in range(80):
        n=rng.randrange(5,9); edges=list(combinations(range(n),2));rng.shuffle(edges)
        H=set(); adj=[set() for i in range(n)]
        for u,v in edges:
            if not adj[u]&adj[v] and rng.random()<.8:
                H.add((u,v));adj[u].add(v);adj[v].add(u)
        pre=list(H);rng.shuffle(pre);suf=[e for e in edges if e not in H];rng.shuffle(suf);order=pre+suf
        P=[(e,f) for e,f in successful(n,H,order) if len(set(e+f))==4]
        W=sum(comb(len(a),2) for a in adj)
        for k in range(4,n+1):
            zsum=wsum=hsum=0
            for S0 in combinations(range(n),k):
                S=set(S0);ix={v:i for i,v in enumerate(S0)}
                sub=[tuple(ix[v] for v in e) for e in order if set(e)<=S]
                hset={tuple(ix[v] for v in e) for e in H if set(e)<=S}
                retain=sum(set(e+f)<=S for e,f in P);zsum+=retain
                wedge=sum(comb(sum(v in e for e in hset),2) for v in range(k));wsum+=wedge;hsum+=len(hset)
                q=len(successful(k,hset,sub))
                assert q-len(hset)>=retain+wedge
                samples+=1
                if clones<100 and k==4:
                    m=2*k; expanded=[(2*u+i,2*v+j) for u,v in sub for i in range(2) for j in range(2)]
                    h_exp={e for e in expanded if (e[0]//2,e[1]//2) in hset}
                    expanded += [(2*v,2*v+1) for v in range(k)]
                    # Cross blocks preserve all prefix-only template rewards, with inclusive self-block correction.
                    val=len(successful(m,h_exp,expanded))
                    assert val>=16*q-6*len(hset)
                    clones+=1
            assert zsum==len(P)*comb(n-4,k-4)
            assert wsum==W*comb(n-3,k-3)
            assert hsum==len(H)*comb(n-2,k-2)
            count+=1
    U=F(45378,10**6);h=F(389,2000);const=6*U-2*h*h
    assert const==F(78643,400000)
    for k in range(4,10001):
        gap=U*(1-F(k*(k-1)*(k-2)*(k-3),k**4))-2*h*h*F(k*(k-1)*(k-2),k**4)-h*F(k*(k-1),2*k**4)
        assert gap<const/k
    for k,tol in [(197,F(1,1000)),(1967,F(1,10000)),(19661,F(1,100000)),(196608,F(1,1000000))]:assert const/k<tol
    print('sampling double-count checks:',count,'sample restrictions:',samples,'explicit clone runs:',clones)
    print('rational improved constant:',const,'verified K=4..10000')
    print('all assertions passed')
if __name__=='__main__':run()
