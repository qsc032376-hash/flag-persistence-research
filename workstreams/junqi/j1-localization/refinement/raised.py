"""Exact bounds for two 6% contact caps. No optimizer."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("enable assertions")

a,b,K,p=map(Q,(".42",".58",".06",".75"))
A,X,C,D,R=map(Q,(".18",".24",".5",".76",".90"))
S,Z=a*a+b*b,a*b
assert S==Q(".5128") and Z==Q(".2436")
assert 3*K==A<D and 4*K==1-D
assert K*(X+K)/(X-K)==1-R
z=Q(".071")
xx=Q(".26")
assert K*(D+K)/(D-K)<z<1-R
assert xx*(xx-K)/(2*K)<1-xx-z
for r in (xx,R):
    assert (1-z/(1-r))*(r-K)>=2*K*K/(1-R-K)
assert b*b*R*K<=a*a*(p-A)**2/3
f=K-(1-R-K)*(A-K)/(2*K)
assert f==Q(".02") and b*b*R*f<a*a*(p-X)**2/3
assert K*(1+Q(2,3))==1-R and 1-Q(2,3)**2<=p*p
assert Q(19,4)**2/12-1<1
print("PASS active trim, refined strip and central leader")

def fee(x):
    d=x*x-2*K+K*K
    if d<=0:
        return 2/x-1-x/2
    scale=10**8
    y=Q(isqrt(d*scale**2//1),scale)
    assert y*y<=d<(y+Q(1,scale))**2
    return (x-K-y)/K

assert fee(D)<Q(".35") and fee(C)<Q("1.242") and fee(R)<Q(".12")
assert Q(".341")**2<2*K-K**2<Q(".342")**2
assert Q(".342")+Q(".342")**2/2<1
base=S*A**2/2
center=a*a*A*A/2+b*b*Q("1.35")*X*X/2
assert base<center<Q(".016")
print("center",center)

# Closed partition: H_a and inversion in the leading tail.
assert 3*a*a/16-b*b*R*(1-R)>0
smallest=(1,)
for i in range(50):
    x,w=Q(i,100),Q(i+1,100)
    for j in range(90,100):
        y,v=Q(j,100),Q(j+1,100)
        debit=a*a*x*(p-w)**2/3+(p-w)*(3*a*a/16-b*b*y*(1-y))
        rate=max(0,K-max(0,1-v-K)*max(0,x-K)*(1-z/(1-w))/(2*K))
        extra=b*b*v*min(w,K*fee(x) if x*x>2*K-K*K else w)*rate
        assert debit>extra,(x,y,debit,extra)
        smallest=min(smallest,(debit-extra,x,y))
print("leader 500 closed boxes minimum margin and lower endpoints",*smallest)

bands=[(".42",".43",".13",".89",".648"),
       (".43",".45",".195",".88",".529"),
       (".45",".50",".25",".87",".433"),
       (".50",".58",".30",".85",".349")]
delta=Q(".01")
last=a
for row in bands:
    l,u,t,v,g=map(Q,row)
    assert l==last and p<v<R and 0<t<C
    last=u
    def primitive(y):
        return 3*l*l*y/16-(1-l)**2*(y*y/2-y**3/3)
    assert 3*l*l/16>(1-l)**2*v*(1-v)
    reserve=(p-t)*(primitive(R)-primitive(v))
    assert reserve>u*u*K*t**3/3
    start=int(1000*t)
    assert Q(start,1000)==t
    integral=sum(fee(Q(i,1000))*Q(2*i+1,2*10**6) for i in range(start,1000))
    assert integral<g, (l,g,-(-integral*10**12//1))
    bill=max(center+x*x*(g+Q(".06"))+(1-x)**2*Q("1.362")*(1-R*R)/2 for x in [l,u])
    assert bill<Q(".190")<Z*((1-2*K)*R-delta)
    print("lag",l,u,"reserve",reserve,"cost",u*u*K*t**3/3)
    print("integral ceiling /1e12",-(-integral*10**12//1),"bill",bill)
assert last==b
print("late debit with extra omissions at least",Z*((1-2*K)*R-delta))

# Mixed version, with at most .01 additional missing fraction.
early=Q(".055")
ratio=Q("1.15")
lam=Q(".86")
rate=K/(2*(lam-2*K))
assert rate==Q(3,74) and (lam+K)/(1-early)<1
assert ratio*delta<=early<A
assert center<Z*((1-2*K)*D-delta)
assert S*A/2<Z*(1-2*K-delta/early)
assert rate*S*early/2<=Z*(1-2*K-1/ratio)
Y=K+delta
assert Y>=ratio*delta
lag=Q(".40")
assert Q(1,3)+(1-1/ratio)/2<lag
cost=max((1+K)*d*d/2+lag*(1-d)**2 for d in (a,b))*Y
assert cost<a*a*(p-Y)**2/3
assert 3*(p-Y)/16>=Y**2/6
residual=3*rate*(ratio**2-1)**2/8
assert residual<Q(".0016")
print("split available",a*a*(p-Y)**2/3,"cost",cost,"mixed relative error",residual)
print("PASS direct full cubic K=.06 and support K=.06 delta<=.01 factor .9984")
