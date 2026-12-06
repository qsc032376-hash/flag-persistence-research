from itertools import combinations
from random import Random
from math import comb
from functools import lru_cache
import csv
from pathlib import Path
out=Path(__file__).parent
rng=Random(341)
def setup(a,b,c,d,e):
    n=a+b+c+d+e; groups=[]; start=0
    for size in (a,b,c,d,e):
        groups.append(list(range(start,start+size))); start+=size
    A,B,C,D,E=groups
    def cross(X,Y): return [tuple(sorted((x,y))) for x in X for y in Y]
    H=set(sum([cross(groups[i],groups[(i+1)%5]) for i in range(5)],[]))
    K=set(cross(A+C,B+D+E)); m1=cross(A,D); m2=cross(C,E)
    I=list(combinations(D,2))+list(combinations(E,2))
    return n,H,K,m1,m2,I,D,E,m1+m2+I

def score_block(n,H,order):
    adj=[0]*n
    for x,y in H: adj[x]|=1<<y;adj[y]|=1<<x
    h=len(H); score=h*(h+1)//2
    for x,y in order:
        assert adj[x]&adj[y], 'illegal suffix'
        adj[x]|=1<<y;adj[y]|=1<<x
        score+=sum(not(adj[u]&adj[v]) for u,v in H)
    return score

def formulas(a,b,c,d,e):
    p=a+c;q=b+d+e;s=d+e;m=a*d+c*e;z=d*e;r=comb(s,2);h=p*q-m+z
    L0=e*d*(a*(a+1)+c*(c+1))//2
    G=m*(m+1)//2-z*(z+1)//2-p*s*z+p*comb(s,3)+L0
    lo=G-(h-p*b)*(r-z)
    ce=G+c*d*a*d+z*m-d*e*(e-1)//2
    ad=G+a*e*c*e+z*m-e*d*(d-1)//2
    return lo,ce,ad

def exact_best(n,H,block):
    edges=list(combinations(range(n),2)); idx={x:i for i,x in enumerate(edges)}
    Hmask=sum(1<<idx[x] for x in H)
    triangles={x:[(1<<idx[tuple(sorted((x[0],z)))] )|(1<<idx[tuple(sorted((x[1],z)))]) for z in range(n) if z not in x] for x in H}
    bits=[1<<idx[x] for x in block]; full=(1<<len(bits))-1
    @lru_cache(None)
    def solve(S):
        g=Hmask
        for i,v in enumerate(bits):
            if S>>i&1:g|=v
        if S==full:return 0
        best=0
        for i,v in enumerate(bits):
            if S>>i&1:continue
            nxt=g|v
            live=sum(all(nxt&t!=t for t in tris) for tris in triangles.values())
            best=max(best,live+solve(S|1<<i))
        return best
    return len(H)*(len(H)+1)//2+solve(0),solve.cache_info().currsize

rows=[]; random_count=0; states=0; exact_count=0; better=0; maxblock=0
for n in range(5,13):
  for cuts in combinations(range(1,n),4):
    a,b,c,d,e=[y-x for x,y in zip((0,)+cuts,cuts+(n,))]
    n,H,K,m1,m2,I,D,E,block=setup(a,b,c,d,e)
    s=D+E; kord=[tuple(sorted((s[j],s[i]))) for j in range(1,len(s)) for i in range(j)]
    ks=score_block(n,K,kord)
    lo,ce,ad=formulas(a,b,c,d,e)
    assert ks-score_block(n,H,m2+m1+I)==ce,(a,b,c,d,e,'ce')
    assert ks-score_block(n,H,m1+m2+I)==ad,(a,b,c,d,e,'ad')
    for _ in range(3):
        order=block[:];rng.shuffle(order);gap=ks-score_block(n,H,order)
        assert gap>=lo,(a,b,c,d,e,gap,lo)
        random_count+=1
    if n<=9 and len(block)<=12:
        val,count=exact_best(n,H,block); gap=ks-val
        assert lo<=gap<=min(ce,ad)
        states+=count;exact_count+=1;better+=gap<min(ce,ad);maxblock=max(maxblock,len(block))
        rows.append([a,b,c,d,e,len(block),lo,ce,ad,gap,count])
with (out/'exact.csv').open('w') as f:
    w=csv.writer(f);w.writerow(['a','b','c','d','e','block_edges','lower_gap','CE_first_gap','AD_first_gap','exact_gap','states']);w.writerows(rows)
print(f'positive compositions={random_count//3}; row-order formulas={2*random_count//3}; shuffled legal sequences={random_count}')
print(f'exact block DPs={exact_count}; states={states}; largest exact block={maxblock}; mixed improves both row orders={better}')
print('all assertions passed')
