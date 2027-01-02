"""Exact arithmetic controls for the coupled old-law ledger H95."""
from fractions import Fraction as F
from random import Random
rng=Random(95019)
def S(xs):return sum(xs,F(0))
def make(n=8):
    data=[]
    for _ in range(n):
        t=F(rng.randint(0,12),12)
        p=F(rng.randint(0,int(t*12)),12)
        w=F(rng.randint(1,8),100)
        data.append((p,t,w))
    return data
count=0
for trial in range(600):
    I=make(); Fh=[(p,w) for p,t,w in make()]
    G=make() # r, cap threshold, measure; abstract ranked-pair law only
    Delta=S(w*(t-p) for p,t,w in I)
    P=S(w*p for p,w in Fh)
    delta=Delta-P
    def N(c):return S(w for r,t,w in G if r<c<=t)
    def Ngt(c):return S(w for r,t,w in G if r<c<t)
    def Q(c):return Ngt(c)+S(w for r,t,w in G if r<c==t)/6
    Kall=S(w*Q(t) for p,t,w in I)
    for c in [F(j,24) for j in range(25)]:
        A=S(w*max(0,min(c,t)-p) for p,t,w in I)
        B=S(w for p,t,w in I if p<c<=t)
        O=S(w*max(0,c-p) for p,t,w in I if t>c)
        X=S(w*p for p,w in Fh if p<=c)
        Y=S(w*max(0,p-c) for p,w in Fh)
        Ft=S(w for p,w in Fh if p>c)
        tail=S(w*(t-p) for p,t,w in I if t>c)
        assert tail==Delta-A+O and P==X+Y+c*Ft
        Li=A-X; Lt=tail-Y
        assert Li+Lt==delta+O+c*Ft
        Kl=S(w*Q(t) for p,t,w in I if t<c)
        Kr=S(w*Q(t) for p,t,w in I if t>c)
        Ke=S(w*Q(t) for p,t,w in I if t==c)
        def W(v):return S(w for r,t,w in G if r<v and t>c)
        E=S(w*W(min(p,c)) for p,w in Fh)+S(w*W(p) for p,t,w in I if t<=c)
        E0=S(w*W(p) for p,w in Fh if p<=c)+S(w*W(p) for p,t,w in I if t<=c)
        assert E==Ngt(c)*Ft+E0
        assert Kall==Kl+Kr+Ke
        coupled=delta-Kall+O+(c-Ngt(c))*Ft+Ke-N(c)*B/6-E0
        assert coupled==(Li-Kl-N(c)*B/6)+(Lt-Kr-E)
        count+=1
    # Y-vY' is exactly the constant sum of above-cutoff old prices
    # between price atoms; weighted integral telescopes rationally.
    s=F(1,24); t=F(1)
    cuts=sorted({s,t,*[p for p,w in Fh if s<p<t]})
    exact=F(0)
    for l,r in zip(cuts,cuts[1:]):
        mid=(l+r)/2
        above=S(w*p for p,w in Fh if p>mid)
        exact+=above*(1/l-1/r)
    Y=lambda c:S(w*max(0,p-c) for p,w in Fh)
    assert exact==Y(s)/s-Y(t)/t
# Scalar forced-onset control k=6/v, N(v)=v; s=.1,t=.2.
# Integrating factor (s/t)^6 and constant forcing f are exact.
s=F(1,10); t=F(1,5); f=F(1,200)
As=f; At=F(1,100)
factor=(s/t)**6
homogeneous=factor*At
forced=homogeneous+(1-factor)*f
assert homogeneous<=As<forced
# A measured tail ceiling equal to As passes homogeneous fit but
# contradicts the forced bound. This is a scalar test, not a prefix.
tail_ceiling=As
assert homogeneous<=tail_ceiling<forced
print("PASS",count,"exact coupled ledger and atom-boundary checks; 600 rational crossing-tail integrations")
print("forced onset control:",homogeneous,"<=",As,"<",forced,"; strict margin",forced-As)
