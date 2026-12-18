"""H8 contact theorem. Directed rational checks, no chronology search."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("enable assertions")

a,b,K,R = map(Q,(".42",".58",".05",".9"))
S,Z = a*a+b*b,a*b
p=Q(".75")
A,B,C,D,E=map(Q,(".15",".2",".5",".8",".85"))
assert S==Q(".5128") and Z==Q(".2436")
assert A==3*K
assert b*b*K<=a*a*(p-B)**2/3
assert S*A/2<=Z*(1-2*K)
# v <= c(x)t from x-w <= (K+min(w,K))v/(x+w)
for x,w,c in [(B,K,Q("1.7")),(C,0,Q("1.25")),(D,0,Q("1.15"))]:
    bound=(2*K/(x+K) if w else 2*K/x)
    assert bound<=1-1/c
assert 2*K/(Q(".25")+K)<=1-1/Q("1.5")
limits=[2*K/(1-D)*2]
for v,c in [(C,Q("1.7")),(D,Q("1.25")),(E,Q("1.15"))]:
    limits.append(K*(Q("1.15")/(1-v)+c/(1-R)))
assert max(limits)<=1
assert K*Q("1.15")<=1-R
print("central slack coefficients", *limits)

def fee(x):
    d=x*x-2*K+K*K
    if d<=0:
        return 2/x-1
    scale=10**8
    root=Q(isqrt(d*scale**2//1),scale)
    assert root**2<=d<(root+Q(1,scale))**2
    return (x-K-root)/K

for x,t in [(C,"1.19"),(D,".28"),(E,".20"),(R,".13")]:
    assert fee(x)<Q(t)
assert Q(".312")**2<2*K-K*K<Q(".313")**2
assert (Q(".313")-K)/K < 2/Q(".313")-1
assert K*Q("1.15") <= 1-C

def priority(y):
    return 3*a*a/16-b*b*y*(1-y)
r=Q(".91")
k0,k1=Q(".00279"),Q(".0055")
assert priority(R)>k0 and priority(r)>k1
x0,x1,x2=map(Q,(".25",".313",".35"))
assert a*a/3==Q(".0588")
assert a*a*B*(p-x0)**2/3+(p-x0)*k0>b*b*K*x0
assert K*(Q("1.5")/(1-r)+Q("1.15")/(1-C))<1
for lo,hi,loss in [(x0,x1,x1),(x1,x2,Q(".242")),(x2,C,Q(".142"))]:
    if loss<hi:
        assert lo-K-loss>0 and (lo-K-loss)**2<=lo*lo-2*K+K*K
    lower=a*a*hi*(p-hi)**2/3+(p-hi)*k1
    assert lower>b*b*K*loss
    print("leader margin",lo,hi,lower-b*b*K*loss)

bands=[
    (".42",".43",".13",".89",".625"),
    (".43",".45",".20",".88",".495"),
    (".45",".50",".25",".87",".410"),
    (".50",".58",".30",".85",".320")]
center=(A**2/2+Q(".28")*B**2/2+Q(".2")*(R**2-E**2)/2)*S
assert center==Q(".01312768")<Z*(1-2*K)*D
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
    area=sum(fee(Q(i,1000))*Q(2*i+1,2*10**6) for i in range(start,1000))
    assert area<g
    bill=max(center+x*x*(g+Q(".065"))+(1-x)**2*Q("1.32")*(1-R*R)/2 for x in [l,u])
    assert bill<Q(".181452")<Z*(1-2*K)*R
    print("lag mass",l,u,"reserve",reserve,"cost",u*u*K*t**3/3)
    print("integral ceiling /1e12",-(-area*10**12//1),"bill",bill)
assert last==b
print("late debit at least",Z*(1-2*K)*R)
print("PASS two caps 1/20, direct fill prices")

# Weighted omissions inside the capped support.
rate=Q(5,156)
early=Q(".068")
ratio=Q("1.114")
delta=Q(".05")
lam=Q(".88")
assert K/(2*(lam-2*K))==rate
assert (lam+K)/(1-early)<1
assert ratio*delta==Q(".0557")<=early<A
assert Q(".181452")<Z*((1-2*K)*R-delta)
assert center<Z*((1-2*K)*D-delta)
assert S*A/2<Z*(1-2*K-delta/early)
assert rate*S*early/2<=Z*(1-2*K-1/ratio)
Y=max(K+delta,ratio*delta)
assert Y==Q(".10")
lag=Q(".385")
assert Q(1,3)+(1-1/ratio)/2<lag
assert (1+K)/2==Q(".525")
cost=max((1+K)*d*d/2+lag*(1-d)**2 for d in (a,b))*Y
assert cost==Q(".0244524")<a*a*(p-Y)**2/3
assert 3*rate==Q(5,52)
print("early split per uY at least",a*a*(p-Y)**2/3,"required at most",cost)
assert 3*(p-Y)/16>=Y**2/6
residual=3*rate*(ratio**2-1)**2/8
assert residual<Q(".0007")
print("mixed support central",center,"relative cubic error at most",residual)
print("PASS full cubic, support relaxation 9993/10000 at all splits")
