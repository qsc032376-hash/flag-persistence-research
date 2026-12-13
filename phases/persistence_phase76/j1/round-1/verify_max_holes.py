"""Rational scalar/decreasing-priority replay of the irregular two-cap theorem."""
from fractions import Fraction as F
K,F0=F(1,50), F(43727,10**6)
S=F(52,100)
assert 2*K*(20+2) <= F('.88')
assert F('1.1')*K*40<=F('.88')
assert 2*K/(F('.94')-4*K)<F('.05')
integral=(1+sum(min(F(1),F(10,i)) for i in range(1,760)))/800
assert F('.06')**2/2+integral<F('.07')
assert F('.07')*S<F('.24')*F('.96')/4
assert S/8<F('.24')*F('.96')
def trim(x,l):
    assert l*l <= x*x-2*K
    return 2*(1-l)/(x+l)
assert trim(F('.5'),F('.458'))+trim(F('.95'),F('.928')) <= F('1.22')
assert F('.07')*S+F('1.22')*(F('.375')*F('.36')+F('.05')*F('.16'))<F('.24')*F('.96')*F('.95')
assert F('.2')**2 == 2*K
assert S*max(K*K/2+2*K**4/3,F('.05')*K*F('.2'))<F('.000105')
def G(y):
    return F('.42')**2*F(3,16)*y-F('.58')**2*(y*y/2-y**3/3)
assert (G(F('.95'))-G(F('.9')))/4>F('.000122')
assert F('.043694')+F('.000105')/4<F0
assert F('.043476')+F('1.203')*K*K/4<F0

# Upper bound on EVERY split cell [i/d,(i+1)/d]; use both upper
# endpoints a=(i+1)/d and b=(d-i)/d independently in the positive
# homogeneous formula (ab)^2/2 + ab int max(a^2 f(x), b^2 f(y)).
# f is pooled nonincreasing. Left rectangles in both coordinates.
n,d=2000,100000
pool=3*n//4
g=[3*n*n//16]*pool+[i*(n-i) for i in range(pool,n)]
prefix=[0]
for k in g: prefix.append(prefix[-1]+k)
den=2*n**4*d**4
def upper_num(i):
    a,b=i+1,d-i
    aa,bb=a*a,b*b
    j=pool
    total=0
    for u in range(pool,n):
        v=aa*g[u]
        while j<n and bb*g[j]>=v: j+=1
        total+=(bb*prefix[j]+(n-j)*v)*(pool+1 if u==pool else 1)
    return (a*b)**2*n**4+2*a*b*total
for left,right,limit in [(0,40000,43476),(40000,42000,43694)]:
    value=max(map(upper_num,range(left,right)))
    assert value*10**6 < limit*den
    print("pooled upper on",F(left,d),F(right,d),":",F(value,den))
print("irregular two-cap scalar checks passed")

assert F("6e-7")/(F(".4")*F(".009"))**2<F(".05")
assert F(".019")/(1-F(".05")*F(".01")**2/F(".4"))<F(".02")
assert F(".24")-F(".6")*F(".05")*F(".01")>F(".239")
assert F(".239")**2/2-4*F(".05")*(F(1,8)-F0)>F(".012")
print("moment-trimming corollary checked")
