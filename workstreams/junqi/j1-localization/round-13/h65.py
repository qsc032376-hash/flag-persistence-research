"""Independent exact finite arithmetic checks; not continuous histories."""
from fractions import Fraction as Q
from itertools import product
from random import Random

# Lebesgue ranks partitioned into six exact intervals. Price mass
# may concentrate on endpoints; integrate at atoms directly.
def overlap(l,r,lo,hi):
    return max(Q(0),min(r,hi)-max(l,lo))

n=6
checked=0
for flags in product([False,True],repeat=n):
    xs=[(Q(i,n),Q(i+1,n)) for i,b in enumerate(flags) if b]
    good=[(Q(i,n),Q(i+1,n)) for i,b in enumerate(flags) if not b]
    for eps in [Q(1,12),Q(1,6),Q(1,3)]:
        for k in range(13):
            t=Q(k,12)
            # Exceptional originals have upper endpoint 1; good have
            # endpoint min(1,r+eps). Singletons have zero Lebesgue mass.
            xt=sum(overlap(l,r,Q(0),t) for l,r in xs)
            val=xt+sum(overlap(l,r,t-eps,t) for l,r in good)
            assert val<=min(t,eps+xt)
            checked+=1
assert checked==64*3*13
print("PASS",checked,"continuous-rank interval / price-atom controls")

# The same physical event can be the crossing leg of originals
# incident to either endpoint. Check exact Fubini / shared capacity
# algebra on arbitrary finite price arrays, rather than on optimizers.
rng=Random(6513)
N=8;A=range(4);B=range(4,8)
def edge(i,j): return tuple(sorted((i,j)))
def cross(e): return (e[0] in A)!=(e[1] in A)
V=range(N)
pairs=[(i,j) for i in V for j in V if i<j]
allcross=[e for e in pairs if cross(e)]
eta=Q(1,N); eps=Q(1,8)
both=0
for _ in range(200):
    gs={e:Q(rng.randint(1,5),8) for e in allcross if rng.randrange(3)==0}
    p={e:(Q(0) if e in gs else Q(rng.randint(0,8),8)) for e in pairs}
    pp={e:(Q(0) if e in gs else (min(Q(1),p[e]+Q(rng.randrange(5),8)) if cross(e)
        else max(Q(0),p[e]-Q(rng.randrange(3),8)))) for e in pairs}
    left=0;weak=0;exc=0
    for g,r in gs.items():
        c=r+eps
        old=[];new=[]
        for k in V:
            if k in g: continue
            a,f=sorted([edge(g[0],k),edge(g[1],k)],key=cross)
            assert not cross(a) and cross(f)
            new.append(max(p[a],pp[f]))
            if max(p[a],p[f])<c: old.append(f)
        if len(old)<eta*N: weak+=1
        count=sum(p[f]<c<pp[f] for f in old)
        left+=count
        if min(new)>c:
            exc+=1
            assert count==len(old)
    right=0
    for k,j in allcross:
        f=(k,j)
        if pp[f]<=p[f]:continue
        first=second=0
        for i in A:
            if i==k or (i,j) not in gs:continue
            c=gs[i,j]+eps
            first+=p[f]<c<pp[f] and p[edge(k,i)]<c
        for l in B:
            if l==j or (k,l) not in gs:continue
            c=gs[k,l]+eps
            second+=p[f]<c<pp[f] and p[edge(j,l)]<c
        both+=bool(first and second)
        assert first+second<=N
        right+=first+second
    assert left==right
    assert Q(exc,N*N)<=Q(weak,N*N)+Q(right,N**3)/eta
assert both>0
print("PASS 200 two-orientation shared blocker arrays; both-side positive loads",both)

L=Q(1,10**4);Gamma=Q(1,10);budget=Q(1,4000)
assert L-Gamma*budget==Q(3,40000)
print("conditional strict loss",L-Gamma*budget)

# At price atoms the open and closed true threshold certificates
# differ only by counted threshold atoms with r_g<t. The rank
# integration is exact on a rational partition; threshold constants
# may be atoms while original ranks are not.
atoms=[(Q(1,4),Q(1,12)),(Q(1,2),Q(1,8)),(Q(3,4),Q(1,6))]
parts=[(Q(0),Q(1,4),Q(1,2)),(Q(1,4),Q(1,2),Q(3,4)),
       (Q(1,2),Q(3,4),Q(3,4)),(Q(3,4),Q(1),Q(1))]
lower=upper=ties=Q(0)
for l,r,tau in parts:
    assert tau>=r
    for t,m in atoms:
        width=overlap(l,r,l,t)
        if t<tau: lower+=width*m
        if t<=tau: upper+=width*m
        if t==tau: ties+=width*m
assert upper-lower==ties>0
print("PASS actual threshold atom sandwich",lower,upper,"tie width",ties)
