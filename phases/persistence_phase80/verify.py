from fractions import Fraction as F
from itertools import product
from random import Random
import csv
from math import isqrt
from pathlib import Path
T=10000; S=10**8; C=10000; TARGET=87454400000

def candidates(caps,k):
    # k[i] multiplies d[i-1] d[i]
    for i in range(5):
        j=(i+1)%5
        for bits in product((0,1),repeat=3):
            d=[0]*5
            for l,bit in zip([l for l in range(5) if l not in (i,j)],bits):
                d[l]=caps[l]*bit
            base=sum(k[l]*d[l-1]*d[l] for l in range(5))
            yield sum(d),caps[i],caps[j],base,k[i]*d[i-1],k[(j+1)%5]*d[(j+1)%5],k[j]

def maxcap(cand,L):
    best=0
    for filled,cx,cy,base,px,py,kk in cand:
        r=L-filled
        lo=max(0,r-cy); hi=min(cx,r)
        if lo>hi:continue
        a=base+py*r; b=px-py+kk*r
        if b<=2*kk*lo: v=a+b*lo-kk*lo**2
        elif b>=2*kk*hi: v=a+b*hi-kk*hi**2
        else: v=a+(b*b+4*kk-1)//(4*kk)
        best=max(best,v)
    return best

def ceiling(a,b):return -(-a//b)
# Independently test the continuous optimizer against all integer lattice states.
rng=Random(8080)
for _ in range(400):
    caps=[rng.randint(1,5) for i in range(5)]; k=[rng.randint(1,20) for i in range(5)]
    brute={}
    for d in product(*(range(c+1) for c in caps)):
        v=sum(k[i]*d[i-1]*d[i] for i in range(5));l=sum(d)
        brute[l]=max(brute.get(l,0),v)
    cand=list(candidates(caps,k))
    for L,v in brute.items():
        mx=maxcap(cand,L)
        assert mx>=v
        # rounding to nearest feasible lattice point in the two free coords costs <= max(k)/4
        assert 4*(mx-v)<=max(k)+4
print('400 capped-simplex instances checked against exhaustive integer lattices')
# Exact independent reconstruction of the prior decreasing static envelope.
E=[];u=1000;v=1000
for j in range(2500,5000):
    while True:
        z=u+1;a=z**4-z*z*v*v+2*z*v**3;b=2*(z*z+v*v)**2
        if a*T>j*b:break
        u+=1
    den=(u*u+v*v)**2
    E.append(ceiling(S*u*v**3,den))
inv=[2500]*2501
for y in range(2501):
    inv[y]=max([2500]+[j+2501 for j,v in enumerate(E) if v>=y*(S//T)])
rows=list(csv.DictReader(open('extra.csv')))
for row in rows:
    b=[int(row['b'+str(i)]) for i in range(5)];D=50;k0=D-sum(b)
    # independent exact prefix density maximum over free adjacent pairs and saturated vertices
    hs=[]
    for i in range(5):
        j=(i+1)%5
        for bits in product((0,1),repeat=3):
            rest=k0-sum(bits)
            if not 0<=rest<=2:continue
            x=[F(z) for z in b]
            for l,bit in zip([l for l in range(5) if l not in (i,j)],bits):x[l]+=bit
            lo=max(0,rest-1);hi=min(1,rest)
            # h is concave quadratic in the first free increment; include stationary point.
            def f(t):
                a=x.copy();a[i]+=t;a[j]+=rest-t
                return sum(a[l]*a[(l+1)%5] for l in range(5))
            z=(f(1)-f(0)+1)/2
            hs.extend([f(F(lo)),f(F(hi)),f(min(F(hi),max(F(lo),z)))])
    H=ceiling(max(hs).numerator*T,max(hs).denominator*D*D)
    assert H==int(row['H'])
    caps=[(b[i]+1)*(b[(i+1)%5]+1)*4 for i in range(5)]
    k=[ceiling(C*D*D*(2*b[i-1]*b[(i+1)%5]+b[i]**2),2*b[i-1]*b[(i+1)%5]*b[i]**2) for i in range(5)]
    cand=list(candidates(caps,k));score=H*H*(S//T);step=int(row['step'])
    for l in range(0,H,step):
        z=min(H,l+step);dur=min(ceiling(maxcap(cand,z),C),(5000-H)*(S//T),max(0,inv[H-z]-H)*(S//T))
        score+=2*(z-l)*dur
    assert score==int(row['upper_num']) and score<TARGET
print(f'{len(rows)} independent exact cell certificates reproduced')
# Coverage union arithmetic; prior grid scan weighted values must match Phase 79.
old=list(csv.DictReader(open('symmetry.csv')));now=list(csv.DictReader(open('union.csv')))
prev={int(r['k']):int(r['weighted_certified'])+int(r['weighted_new']) for r in old if int(r['D'])==200}
for r in now:
    assert int(r['weighted_old'])==prev[int(r['k'])]
    assert int(r['weighted_union'])==int(r['weighted_old'])+int(r['weighted_new'])
assert sum(int(r['weighted_total']) for r in now)==200**4
coverage=F(sum(int(r['weighted_union']) for r in now),200**4)
assert coverage==F(63145399,80000000)
print('D=200 union coverage:',coverage,float(coverage))
# Conditional local theorem coefficient: compare the unsimplified expression to its quadratic form exactly.
A=F(245511,10**6); a0=F(432,1000); J=F(136,1000)**2/2-F(4,9)*F(567,1000)**2

def bound(x):return A*(1+x)**2/2-a0/2-F(9,40)*x*x+J*x*(1-x)
assert A/2-F(9,40)-J>0
assert bound(F(1,3))==F(-59023,1125000)
assert bound(F(2,3))==F(-84769,18000000)
assert max(bound(F(1,3)),bound(F(2,3)))<-F(1,250)
assert bound(F(0))==F(-186489,2000000)
assert bound(F(17,25))==F(-829397,312500000)
assert max(bound(F(0)),bound(F(17,25)))<-F(1,400)
for _ in range(10000):
    a=F(rng.randint(432000,433000),1000000); b=1-a;x=F(rng.randint(0,10000),10000);y=1-x
    k=(x*b*b+y*a*a-(b*x+a*y)**2)/2+a*b*(1+x)-(a*a+a*b)/2-F(9,40)*x*x-a*b*x*y-a*b*y*y/2-F(4,9)*b*b*x*y
    simp=a*b*(1+x)**2/2-a/2-F(9,40)*x*x+((b-a)**2/2-F(4,9)*b*b)*x*y
    assert k==simp<=bound(x)
print('10000 exact coefficient comparisons; compact interval upper bound:',max(bound(F(1,3)),bound(F(2,3))))
print('All executed assertions passed; preceding analytic dependencies not independently audited.')
