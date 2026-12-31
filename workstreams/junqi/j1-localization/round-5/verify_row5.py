"""Independent leaf reader. No optimization, cell search or import of row5_all.
The 30 density prices are inputs here and recomputed separately in the full replay.
"""
import csv
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError('need assertions')
base=Path(__file__).resolve().parent/'certificates'
lines=(base/'row5_all.log').read_text().splitlines()
slabs=[]
for idx in range(30):
    a,b,s,n,*_,last=map(int,lines[idx].split())
    assert (a,b,s,n)==(223000+idx*200,223200+idx*200,0,24000)
    slabs.append((F(a,10**6),F(b,10**6),F(last,10**18)))
cap=F('.044978')
top=F('.043726918193')


def check(r,box):
    assert r['rounding_extra']==r['window_extra']=='0'
    (p,P),(h,H),(d,D)=box
    b=1-p
    v=p*b
    u=P*(1-P)
    D=min(D,(v-h)/p)
    H=min(H,v-p*d)
    i=max(0,h+d-v)
    I=min(H+D-u,b*D)
    if r['reason']=='chart':
        assert h>H or d>D or i>I or 4*i>b*b
        return
    assert h<=H and d<=D and i<=I and 4*i<=b*b
    q=10**12
    R=(b+F(isqrt(((b*b-4*i)*q*q)//1)+1,q))/2
    assert 2*R>=b and (2*R-b)**2>=b*b-4*i and R<p
    L=H*H-u*H+P/128
    if r['reason']=='weighted':
        assert L<0
        return
    Z=min(F(1,128)-(u-D)*i/R,L/(p-R))
    if r['reason']=='incidence':
        assert Z<0
        return
    assert r['reason']=='price' and L>=0 and Z>=0
    t,A,bound=map(F,(r['t'],r['density_price'],r['score_upper']))
    assert 0<t<1 and 0<u-D<=v-d
    lower=(h-t*(v-d))/(1-t*p)**2
    upper=(H-t*(u-D))/(1-t*P)**2
    assert 0<lower<=upper
    if A<cap:
        assert slabs[0][0]<=lower<=upper<=slabs[-1][1]
        # On a common boundary a single adjoining valid price suffices.
        assert all(val<=A for x,y,val in slabs if x<upper and lower<y)
    J=(v-d)*P**2/2-max(0,(u-D-I)*p-Z)**2/(3*(v-d))
    w=1-t
    # Rebuild the whole comparison before dividing by w^2.
    assert (A*(1-p*t)**4+t*w*w*J-t*w*h*i-t*t*i*i/2)<=w*w*bound
    assert bound<=top


def cover(boxes,domain):
    if domain in boxes:
        assert len(boxes)==1
        return
    # No leaf may straddle the division axis. Both children must be present.
    for k,(a,b) in enumerate(domain):
        mid=(a+b)/2
        if any(l[k][0]<mid<l[k][1] for l in boxes):
            continue
        for x,y in ((a,mid),(mid,b)):
            group=[l for l in boxes if x<=l[k][0]<l[k][1]<=y]
            assert group
            cover(group,domain[:k]+((x,y),)+domain[k+1:])
        return
    raise AssertionError('uncovered or overlapping cells')


root=((F(5,8),F(11,16)),(F(1,5),F(7,32)),(F(1,32),F(1,16)))
boxes=[]
for line in csv.DictReader((base/'row5_leaves.csv').read_text().splitlines()):
    box=tuple((F(line[k+'_low']),F(line[k+'_high'])) for k in ('p','h','D'))
    assert all(a<=x<y<=b for (a,b),(x,y) in zip(root,box))
    boxes.append(box)
    check(line,box)
assert len(boxes)==1161
cover(boxes,root)
print('PASS',len(boxes),'closed leaves, all input intervals and prices, ceiling',top)
