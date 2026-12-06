"""Finite order transformation and randomized exact sanity checks."""
from itertools import combinations
import random

def score(n,order,old):
    adj=[set() for _ in range(n)]; live=set();out=0
    for u,v in order:
        # Add edge; kill all old edges in newly completed triangles.
        common=adj[u]&adj[v]
        for w in common:
            live.discard(tuple(sorted((u,w))));live.discard(tuple(sorted((v,w))))
        adj[u].add(v);adj[v].add(u)
        if (u,v) in old and not common:live.add((u,v))
        out+=sum(u not in e and v not in e for e in live)
    return out

def transform(n,A,B,order):
    core=set(A)|set(B);zset=set(range(n))-core
    old={tuple(sorted((a,b))) for a in A for b in B}
    pos={e:i for i,e in enumerate(order)}
    first={};delay={};bad=0
    for z in zset:
        az=[tuple(sorted((z,v))) for v in A];bz=[tuple(sorted((z,v))) for v in B]
        lasta=max(pos[e] for e in az);lastb=max(pos[e] for e in bz)
        da=[e for e in bz if pos[e]<lasta];db=[e for e in az if pos[e]<lastb]
        if len(da)<=len(db):first[z]=0;chosen=da;last=lasta
        else:first[z]=1;chosen=db;last=lastb
        for e in chosen:delay[e]=last
        bad+=len(chosen)
    delayed=sorted(order,key=lambda e:(delay.get(e,pos[e]),e in delay,pos[e]))
    AA=set(A)|{z for z in zset if first[z]==1};BB=set(B)|{z for z in zset if first[z]==0}
    cross={tuple(sorted((a,b))) for a in AA for b in BB}
    prefix=[e for e in delayed if e in old]+[e for e in delayed if e in cross-old]
    result=prefix+[e for e in delayed if e not in cross]
    return result,cross,bad

if __name__=='__main__':
    rng=random.Random(1401);checks=0;strict=0;maxbad=0
    for n in range(4,13):
      for _ in range(300):
        p=rng.randint(1,n-2);q=rng.randint(1,n-p-1);A=range(p);B=range(p,p+q)
        old={tuple(sorted((a,b))) for a in A for b in B};prefix=sorted(old);rest=[e for e in combinations(range(n),2) if e not in old];rng.shuffle(prefix);rng.shuffle(rest);order=prefix+rest
        new,cross,bad=transform(n,A,B,order)
        assert set(new)==set(order) and len(new)==len(order)
        v=score(n,order,old);w=score(n,new,cross)
        assert v<=w+p*q*bad,(n,p,q,v,w,bad)
        if bad==0:strict+=1
        maxbad=max(maxbad,bad);checks+=1
    print('Random exact transformation checks:',checks)
    print('Zero-exception cases:',strict)
    print('Maximum exception count:',maxbad)
