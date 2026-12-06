from pathlib import Path
from fractions import Fraction as F
from math import comb
import csv
P=Path(__file__).parent

def C(n,k): return comb(n,k) if n>=k>=0 else 0
D={}
for n in range(4,8):
    for row in csv.DictReader(open(P/f'sample{n}.csv')):
        w=tuple(int(row[f'c{i}']) for i in range(5)); D[w]=int(row['D'])
def value(w): return D[tuple(w)] if sum(w)>=4 else 0

def iso(a,b):
    p,q=sorted((a,b));return p*q*(p+q-2)-q*p*(p-1)//2 if p else 0

def check(w):
    a,b,c,d,e=w;n=sum(w);m=a+b;r=c+d+e
    if not r:return None
    error=3*(C(n,4)-C(m,4)-r*C(m,3))
    left=value((a+r,b,0,0,0));right=value((a,b+r,0,0,0))
    isolated=value((a,b,0,0,0))+r*iso(a,b)
    upper=F(c*left+e*right+d*isolated,r)+error
    assert value(w)<=upper,(w,value(w),upper)
    low=None
    if d==0:
        low=value((a+c,b+e,0,0,0))-c*e*C(n-2,2)
        assert value(w)>=low,(w,value(w),low)
    return (n,*w,value(w),str(upper),'' if low is None else low)

rows=[];iso_count=0;p4_count=0
for w in D:
    if w[0] and w[1] and sum(w[2:]):
        rows.append(check(w));iso_count+=bool(w[3]);p4_count+=not w[3]
with open(P/'checks.csv','w') as f:
    out=csv.writer(f);out.writerow(['n','a','b','c','d','e','D','upper','p4_lower']);out.writerows(rows)
# Independent enumeration of the incident-edge scheduling bound: every path
# in the p-by-q lattice; state (a,b) has cost a*b before the next insertion.
for p in range(1,31):
    for q in range(p,31):
        dp={(0,0):0}
        for a in range(p+1):
            for b in range(q+1):
                if a+b:
                    dp[a,b]=min(([dp[a-1,b]+(a-1)*b] if a else [])+([dp[a,b-1]+a*(b-1)] if b else []))
        assert dp[p,q]==q*p*(p-1)//2
# sqrt(3) estimate using exact rational arithmetic
assert 27*F(192451,10**6)**2>1
assert F(192451,10**6)-4*F(437272,10**7)==F(175422,10**7)
print('Finite composition inequalities checked:',len(rows))
print('with positive isolated class:',iso_count,'P4-face lower checks:',p4_count)
print('Incident-edge lattice DP checks:',30*31//2)
print('Exact rational bound on coefficient: 0.0175422 (using B>0.0437272)')
