"""Exact rank-lattice, rooted loss and neutral continuous control."""
from fractions import Fraction as Q
from itertools import product
# Original types, original ranks and price levels: discrete witness controls
# supplement the explicit continuous rank laws and min/max argument.
levels=[Q(i,4) for i in range(5)]
checked=0
for r,rt,pI,pX,qI,qX in product(levels,repeat=6):
    if max(pI,pX)<r or max(qI,qX)<rt: continue
    lo=min(r,rt)
    assert max(min(pI,qI),max(pX,qX))>=lo
    assert max(max(pI,qI),min(pX,qX))>=lo
    checked+=1
print("lattice witness controls",checked)
# Rational bound via squared inequalities: no floating square root.
checked=0
for m,y,D,d1,d2,k in product(
    [Q(i,8) for i in range(5)], [Q(i,8) for i in range(5)],
    [Q(i,8) for i in range(4)], [Q(i,8) for i in range(4)],
    [Q(i,8) for i in range(4)], [Q(1),Q(2),Q(4)]):
    if d1>D or d2>D: continue
    L=y-m
    if L+d1<k*max(Q(0),m-d1)**2 or -L+d2<k*max(Q(0),m-d2)**2: continue
    assert abs(y-m)<=D
    assert k*max(Q(0),m-D)**2<=D
    assert 2*(m+y)<=4*m+2*D
    # equivalent squared condition for final norm <=6D+4sqrt(D/k)
    assert k*max(Q(0),2*(m+y)-6*D)**2<=16*D
    checked+=1
print("quantitative stationarity controls",checked)
# Continuous four-part example, split K; ranks r=hzi,hzq.
mu=[Q(1,8),Q(1,8),Q(1,3),Q(1,6),Q(1,4)]
K0,K1,I,J,R=range(5)
def edge(x,y): return tuple(sorted((x,y)))
originals={edge(I,J),edge(K0,R),edge(K1,R)}
h=sum(mu[x]*mu[y] for x,y in originals)
assert h==Q(17,144)
degree=[sum(mu[y] for y in range(5) if edge(x,y) in originals) for x in range(5)]
assert h-sum(mu[x]*degree[x]**2 for x in range(5))==h/2
m=mu[K0]*mu[I]*h/2; y=mu[K1]*mu[J]*h
assert m==y==h/48 and mu[J]*mu[R]*h/2==h/48
N=0
for zi,zr in product(levels,repeat=2):
    rank={edge(I,J):h*zi,edge(K0,R):h*zr,edge(K1,R):h*zr}
    p={edge(x,y):h for x in range(5) for y in range(x,5)}
    for e in originals: p[e]=Q(0)
    p[edge(K0,I)]=h*zi;p[edge(K1,I)]=0
    p[edge(K0,J)]=0;p[edge(K1,J)]=h;p[edge(J,R)]=h*zr
    T=[K1,K0,I,J,R]
    q={e:p[edge(T[e[0]],T[e[1]])] for e in p}
    cut={K0,K1,I}
    cross=lambda e:(e[0] in cut)!=(e[1] in cut)
    p1={e:(max if cross(e) else min)(p[e],q[e]) for e in p}
    p2={e:(min if cross(e) else max)(p[e],q[e]) for e in p}
    for x,y in rank:
        for k in range(5):
            for px in (p,q,p1,p2):
                assert max(px[edge(x,k)],px[edge(y,k)])>=rank[x,y]
                N+=1
print("positive-defect neutral control",h,h/2,m,"witness checks",N)
