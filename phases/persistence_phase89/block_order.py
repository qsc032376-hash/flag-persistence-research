"""Optimal within-block activation order, plus independent exhaustive tests."""
from itertools import combinations
from random import Random
from functools import lru_cache
from pathlib import Path
import csv
P=Path(__file__).parent

def schedule(a,b,A,B):
    # Distinct vertex labels in the two classes, 0-based. A,B are
    # total killed-neighbor vertex counts for a row/column activation.
    order=[(0,0)]; x=y=1
    while x<a or y<b:
        if y==b or (x<a and A*x<=B*y):
            order.extend((x,j) for j in range(y));x+=1
        else:
            order.extend((i,y) for i in range(x));y+=1
    return order

def value(a,b,A,B,order):
    rows=set();cols=set();s=0
    for i,j in order:
        rows.add(i);cols.add(j);s+=A*(a-len(rows))+B*(b-len(cols))
    return s

def brute(a,b,A,B):
    E=list((i,j) for i in range(a) for j in range(b));m=len(E)
    rm=[sum(1<<k for k,(i,j) in enumerate(E) if i==r) for r in range(a)]
    cm=[sum(1<<k for k,(i,j) in enumerate(E) if j==c) for c in range(b)]
    dp=[0]*(1<<m)
    for s in range(1,1<<m):
        w=A*sum(not s&r for r in rm)+B*sum(not s&c for c in cm)
        best=0;k=s
        while k:
            bit=k&-k;k-=bit;best=max(best,dp[s^bit])
        dp[s]=best+w
    return dp[-1]

def continuous(a,b,A,B):
    if A==0:return B*a*b*b/2
    if B==0:return A*a*a*b/2
    if A*a<=B*b:return B*a*b*b/2+A*A*a*a*a/(6*B)
    return A*a*a*b/2+B*B*b*b*b/(6*A)

def live(H,G):
    return {e for e in H if not (G[e[0]]&G[e[1]])}

def canon(a,b):return (a,b) if a<b else (b,a)

def full_test(rng):
    k=rng.randrange(3,7);w=[rng.randrange(1,6) for _ in range(k)]
    all_e=list(combinations(range(k),2));rng.shuffle(all_e);H=set();G=[set() for _ in range(k)]
    for u,v in all_e:
        if not G[u]&G[v] and rng.random()<.75:
            H.add((u,v));G[u].add(v);G[v].add(u)
    suffix=[e for e in all_e if e not in H];rng.shuffle(suffix)
    groups=[];n=0
    for a in w:groups.append(list(range(n,n+a)));n+=a
    HH={canon(i,j) for u,v in H for i in groups[u] for j in groups[v]}
    GG=[set() for _ in range(n)]
    for u,v in HH:GG[u].add(v);GG[v].add(u)
    observed=predicted=len(HH)*(len(HH)+1)//2
    events=0
    for u,v in suffix:
        before=live(H,G);G[u].add(v);G[v].add(u);after=live(H,G);dead=before-after
        assert all(u in e or v in e for e in dead)
        A=sum(w[e[0] if e[1]==u else e[1]] for e in dead if u in e)
        B=sum(w[e[0] if e[1]==v else e[1]] for e in dead if v in e)
        ell=sum(w[i]*w[j] for i,j in after)
        order=schedule(w[u],w[v],A,B)
        predicted+=w[u]*w[v]*ell+value(w[u],w[v],A,B,order)
        for i,j in order:
            x,y=groups[u][i],groups[v][j];GG[x].add(y);GG[y].add(x)
            observed+=len(live(HH,GG));events+=1
    assert not live(HH,GG)
    assert observed==predicted,(w,H,observed,predicted)
    return events

def main():
    rows=[];states=0
    for a in range(1,5):
        for b in range(1,5):
            if a*b>12:continue
            for A in range(5):
                for B in range(5):
                    s=value(a,b,A,B,schedule(a,b,A,B));q=brute(a,b,A,B)
                    assert s==q,(a,b,A,B,s,q)
                    rows.append([a,b,A,B,s,q]);states+=1<<(a*b)
    with open(P/'block_tests.csv','w') as f:
        out=csv.writer(f);out.writerow(['a','b','A','B','greedy','exact']);out.writerows(rows)
    rng=Random(941);events=sum(full_test(rng) for _ in range(300))
    print('block exhaustive tests',len(rows),'subset states',states,'full blowup schedules',300,'suffix events',events,'all passed')
    print('continuous examples: a=b=A=B=1:',continuous(1,1,1,1))
if __name__=='__main__':main()
