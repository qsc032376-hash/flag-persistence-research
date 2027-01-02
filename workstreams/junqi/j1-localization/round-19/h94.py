"""Exact distributional increment, moment and actual atom controls."""
from fractions import Fraction as Q
from itertools import product
from random import Random

rng=Random(94019)
def pos(x): return max(0,x)
def S(slots,c): return sum(w*(t-p) for p,t,w in slots if t>c)
def D(holes,c): return sum(w*pos(p-c) for p,w in holes)
def H(holes,c): return sum(w for p,w in holes if p>c)
def integral_H(holes,x,y): return D(holes,x)-D(holes,y)
def integral_L_moment(slots,holes,k):
    return sum(w*(t-p)*t**k for p,t,w in slots)-sum(w*p**(k+1)/(k+1) for p,w in holes)

cases=0
for _ in range(320):
    slots=[(Q(p,8),Q(t,8),Q(rng.randrange(1,5),9)) for p,t in
           [sorted(rng.choices(range(9),k=2)) for _ in range(6)]]
    holes=[(Q(rng.randrange(9),8),Q(rng.randrange(1,5),9)) for _ in range(5)]
    knots=sorted({Q(0),Q(1),*[p for p,w in holes],*[t for p,t,w in slots]})
    for x,y in zip(knots,knots[1:]):
        loss=lambda c:S(slots,c)-D(holes,c)
        jump=sum(w*(t-p) for p,t,w in slots if x<t<=y)
        assert loss(y)-loss(x)==integral_H(holes,x,y)-jump
        # exact interior slopes and strict cap atom.
        midpoint=(x+y)/2
        assert (loss(midpoint)-loss(x))/(midpoint-x)==H(holes,x)
        assert loss(midpoint)+H(holes,x)*(y-midpoint)-loss(y)==jump
        cases+=1
    for k in [1,2,3,4]:
        total=Q(0)
        for x,y in zip(knots,knots[1:]):
            slope=H(holes,x)
            intercept=S(slots,x)-D(holes,x)-slope*x
            total += intercept*(y**k-x**k)+slope*Q(k,k+1)*(y**(k+1)-x**(k+1))
        assert total==integral_L_moment(slots,holes,k)
print("PASS",cases,"signed exact intervals; 1280 weighted identities")
# Differential bound: N=n constant, S-R=M constant; use polynomial
# D=beta + alpha(b-c), with D-ND'=beta+alpha(b-c+n).
# The sufficient plateau obstruction is exact without exp rounding.
for alpha,beta,n,ab in product(range(1,5),range(5),range(1,5),range(1,5)):
    alpha,beta,n,ab=map(Q,(alpha,beta,n,ab))
    assert beta+alpha*(ab+n)>beta
print("PASS 320 exact positive-tail plateau obstructions")
# Exact integrating-factor equality in a nonconstant lag law N(c)=c:
# D(c)=M-k*c, S-R=M. exp(-J(a,x))=a/x.
for a,b,k,m in product([Q(1,32),Q(1,16)], [Q(3,32),Q(1,8)], range(1,6), range(2,6)):
    assert 0<a<b and m-k*b>0
    rhs=a/b*(m-k*b)+a*m*(1/a-1/b)
    assert rhs==m-k*a
print("PASS 80 exact variable-lag integrating-factor equalities")
# continuous original law: two disjoint 1/4 x 1/4 components.
h=Q(1,8); f=Q(1,8); internal=Q(1,4)
for i in range(100):
    c=h*Q(i,100)
    s=h*f; d=(h-c)*f
    loss=s-d
    strict=f*c; k=h*internal
    assert loss>=0 and loss==strict and strict+k/6-loss==h/24
assert S([(0,h,f)],h)==0 and D([(h,f)],h)==0
print("PASS 100 actual tail cutoffs; price-only passes, strict margin",h/24)
