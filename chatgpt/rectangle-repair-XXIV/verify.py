from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from random import Random

# Exact rational high-density certificate.
d=F(24,10**6); s=F(51,10000); root=F(7,1000)
c=F(1,2)+s; a=1-c; z=4*d/a
I=z*root+z*z/4; e=d+I
J=F(283,1536); Fb=F(1,32)+J/16
K=J*(1+s)/4; A=F(1,4)+d
r=F(1,20); eta=F(21,1000); kap=2*c/eta
C=kap/2+A*4*c/r; tail=A-(a-eta)**2/2
Ugood=Fb+I/2+C*e+K*K/(4*C)
Ubad=F(1,32)+c*c/24+r*r/8+tail*c*eta+I/2+(2*c*c+tail*2*c/(a-eta))*e
B=F(2863,65536)
assert s*s>e and root*root>2*d and tail>0 and a>eta
assert max(Ugood,Ubad)<B-F(11,10**6)
for label,v in [('e',e),('C',C),('tail',tail),('Ugood',Ugood),('Ubad',Ubad),('B',B),('gap',B-max(Ugood,Ubad))]:
    print(label,format(float(v),'.15f'))

# Finite checks of the degree-layer inequality (integer submass r<=sqrt(2k)).
rng=Random(24024); checks=0
for _ in range(300):
    n=rng.randrange(5,16); p=rng.randrange(1,n)
    A0=list(range(p)); B0=list(range(p,n)); cross=[(u,v) for u in A0 for v in B0]
    H={e for e in cross if rng.random()<rng.uniform(.25,.98)}
    missing=len(cross)-len(H)
    E=list(set(combinations(range(n),2))-H); rng.shuffle(E)
    adj=[set() for _ in range(n)]
    for u,v in H: adj[u].add(v); adj[v].add(u)
    k=[0,0]
    for u,v in E:
        adj[u].add(v);adj[v].add(u)
        if v<p:k[0]+=1
        elif u>=p:k[1]+=1
        l=[0]*n
        for x,y in H:
            if not (adj[x]&adj[y]):l[x]+=1;l[y]+=1
        for side,count in zip((A0,B0),k):
            rr=isqrt(2*count)
            if rr:
                assert rr<=len(side)
                assert rr*sum(sorted(l[x] for x in side)[:rr])<=2*len(side)*missing
                checks+=1
print('degree-layer finite checks',checks)
print('PASS: rational certificate and finite degree-layer checks; not a Lean proof')
