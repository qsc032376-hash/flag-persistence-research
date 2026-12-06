from itertools import combinations
from random import Random
from fractions import Fraction as F
from pathlib import Path
import csv
from math import comb
out=Path(__file__).parent
rng=Random(3901)

def instance(sizes):
    groups=[]; n=0
    for k in sizes: groups.append(list(range(n,n+k))); n+=k
    A,B,C,D,E=groups
    def cross(X,Y): return {tuple(sorted((x,y))) for x in X for y in Y}
    H=set().union(*(cross(groups[i],groups[(i+1)%5]) for i in range(5)))
    M1=cross(A,D);M2=cross(C,E)
    I=set(combinations(D,2))|set(combinations(E,2))
    block=M1|M2|I
    special=cross(B,D+E)
    core=set(combinations(sorted(A+C),2))|set(combinations(B,2))
    assert H|block|special|core==set(combinations(range(n),2))
    return n,H,block,special,core,M1|M2,A+C,B

def trace(n,H,order):
    adj=[0]*n
    for u,v in H: adj[u]|=1<<v;adj[v]|=1<<u
    score=len(H)*(len(H)+1)//2; vals=[]
    for u,v in order:
        assert adj[u]&adj[v]
        adj[u]|=1<<v;adj[v]|=1<<u
        live=sum(not(adj[x]&adj[y]) for x,y in H)
        vals.append(live);score+=live
    return score,vals

def check(sizes,mode):
    a,b,c,d,e=sizes;p=a+c
    n,H,block,special,core,missing,L,R=instance(sizes)
    order=sorted(block|special|core);rng.shuffle(order)
    if mode=='core_only':
        # All B-D/E edges after the block; unrestricted core interleaving.
        order=[x for x in order if x not in special]+[x for x in order if x in special]
    elif mode=='cutoff':
        # Choose a core prefix below the provable universal cutoff, then interleave.
        k=min(len(core),int(F(99,100)*p*b/max(F(e,d)+F(e,a),F(d,e))))
        selected=sorted(core);rng.shuffle(selected);selected=set(selected[:k])
        early=sorted(block|selected);rng.shuffle(early)
        tail=[x for x in order if x not in block|selected];order=early+tail
    last=max(i for i,x in enumerate(order) if x in block)
    early=order[:last+1];tail=order[last+1:]
    bad=[x for x in early if x in special];clean=[x for x in early if x not in special]
    cleaned=clean+bad+tail
    packed=[x for x in clean if x in block]+[x for x in clean if x in core]+bad+tail
    score,_=trace(n,H,order);s_clean,_=trace(n,H,cleaned);s_pack,_=trace(n,H,packed)
    h=len(H);assert s_clean>=score-h*len(bad)
    ratio=max(F(e,d)+F(e,a),F(d,e));N=0;actL=set();actR=set();core_gain=F(0);maxN=0;residual=F(0)
    for x in clean:
        if x in core:
            N+=1
            if x[0] in L:actL.update(x)
            else:actR.update(x)
        if x in block:
            loss=p*b-(p-len(actL))*(b-len(actR))
            if x in missing:
                core_gain+=loss-ratio*N
                residual+=max(F(0),ratio*N-loss)
                maxN=max(maxN,N)
            else:core_gain+=loss
    assert s_pack-s_clean>=core_gain,(sizes,mode,s_pack-s_clean,core_gain)
    assert score-s_pack<=h*len(bad)+residual
    theta=F(9,10)
    cond=ratio*max(F(p*p,2),F(b*b,2), (theta*theta*p*p+b*b)/2,(p*p+theta*theta*b*b)/2)<=p*b
    # Separate axis conditions needed; p*b covers them, and concavity on rectangles supplies all corners.
    if cond and maxN<=p*b*(1-(1-theta)**2)/ratio:
        assert residual==0 and s_pack>=s_clean
        certified=1
    else:certified=0
    return [*sizes,mode,n,len(bad),maxN,score,s_clean,s_pack,str(core_gain),str(residual),certified]

rows=[]
for _ in range(180):
    a=rng.randint(3,12);b=rng.randint(3,14);c=rng.randint(1,4);d=rng.randint(1,4);e=rng.randint(1,4)
    for mode in ('all','core_only','cutoff'):rows.append(check((a,b,c,d,e),mode))
for _ in range(100):
    a=rng.randint(8,16);b=rng.randint(10,20);t=rng.randint(1,2)
    for mode in ('all','core_only','cutoff'):rows.append(check((a,b,t,t,t),mode))
# Exact interval arithmetic certificate for the displayed symmetric neighborhood.
p0,p1=F(432,1000),F(433,1000);b0,b1=F(557,1000),F(568,1000)
r=1+F(5,1000)/(p0-F(5,1000));theta=F(9,10)
# For rectangle corners on axes compare directly against p*b.
assert r*p1/2<=b0 and r*b1/2<=p0
assert r*(theta**2*p1*p1+b1*b1)/2<=p0*b0
assert r*(p1*p1+theta**2*b1*b1)/2<=p0*b0
assert p0*b0*(1-(1-theta)**2)/r>F(235,1000)
with (out/'results.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['a','b','c','d','e','mode','n','early_BDE','max_core_before_missing','original','cleaned','packed','gain_lower','late_residual','threshold_certified']);w.writerows(rows)
print('Sequences:',len(rows))
print('Universal charging inequalities:',len(rows))
print('Threshold-certified no-loss packings:',sum(x[-1] for x in rows))
print('Core-only sequences:',sum(x[5]=='core_only' for x in rows))
print('Core-only actual packing losses:',sum(x[5]=='core_only' and x[10]<x[9] for x in rows))
print('Maximum n:',max(x[6] for x in rows))
print('Exact conservative threshold:',p0*b0*(1-(1-theta)**2)/r, float(p0*b0*(1-(1-theta)**2)/r))
print('All assertions passed.')
