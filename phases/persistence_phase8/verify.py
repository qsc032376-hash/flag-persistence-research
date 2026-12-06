"""Exact rational temporal-gap certificate and independent labeled DP."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod
from pathlib import Path
import csv

delta=F(12,100000); eta=F(47,2000)
lo=F(352,1000); hi=F(3522,10000); R=F(4204,10000); r=F(2972,10000)
assert R>eta and lo-F(1,4)>eta
assert R*R/2+eta*(1-R)<lo-F(1,4)
assert 2*r*r<R*R and r<F(1,2) and R<F(1,2)
bound=max(F(1,2)*(F(1,2)-R),(F(1,2)-r)**2)+2*delta/eta+delta+R*R*eta/(8*(1+eta))
u=F(12,5); tw=(u**4-u*u+2*u)/(2*(1+u*u)**2); ew=u/(1+u*u)**2
assert tw>hi and ew>bound
loss1=delta**2/2; loss2=(hi-lo)*(ew-bound)
assert loss2>loss1 and loss1==F(9,1250000000)
print('later bound:',bound,float(bound))
print('static feasible witness:',tw,ew,float(ew))
print('area losses:',loss1,loss2,'guaranteed:',min(loss1,loss2))
print('improvement factor over Phase VII:',loss1/F(9,20000000000))

def solve(n):
    es=list(combinations(range(n),2)); m=len(es); ix={e:i for i,e in enumerate(es)}
    tri=[sum(1<<ix[e] for e in combinations(t,2)) for t in combinations(range(n),3)]
    disj=[sum(1<<j for j,f in enumerate(es) if not set(e)&set(f)) for e in es]
    q=[0]*(1<<m); d=[0]*(1<<m)
    for g in range(1,1<<m):
        cov=0
        for t in tri:
            if g&t==t:cov|=t
        alive=g&~cov; a=g
        while a:
            bit=a&-a; a-=bit; p=g^bit; i=bit.bit_length()-1
            q[g]=max(q[g],q[p]+alive.bit_count())
            d[g]=max(d[g],d[p]+(alive&disj[i]).bit_count())
    return q[-1],d[-1]
rows=list(csv.DictReader(Path(__file__).with_name('results.csv').open()))
prev=F(1,8)
for row in rows:
    n,qn,dn=map(int,(row['n'],row['Q'],row['D']))
    if n<=6:
        assert (qn,dn)==solve(n)
        print('independent labeled DP:',n,qn,dn,'PASS')
    if n>=4:
        upper=F(dn,prod(range(n-3,n+1)))
        lower=(F(qn)-F(n*n//4,2))/n**4
        assert lower<=upper<=prev
        prev=upper
        print('finite interval:',n,lower,upper,float(lower),float(upper))
