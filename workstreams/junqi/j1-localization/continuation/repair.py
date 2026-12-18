"""H9 rank-weighted anchor regression and exact normalization."""
from fractions import Fraction as F
from itertools import combinations, product
if not __debug__:
    raise RuntimeError('enable assertions')

def check(w,P):
    I=range(len(w))
    assert sum(w)==1
    edges=[(u,v,w[u]*w[v]*P[u][v]) for u,v in product(I,repeat=2) if P[u][v]]
    f=[sum(w[j]*P[i][j] for j in I) for i in I]
    h=sum(x*y for x,y in zip(w,f))/2
    if not h:
        return
    i=[h-sum(w[v]*P[u][v]*f[v] for v in I) for u in I]
    R=sum(m*d*(h-d) for m,d in zip(w,i))
    Z=holes=off=central=outside=0
    for u,v,p in edges:
        A,B=P[v],P[u]
        C=[1-x-y for x,y in zip(A,B)]
        assert min(C)>=0
        K=sum(k*A[x]*B[y] for x,y,k in edges)
        D=f[u]*f[v]-K
        T=sum(k*C[x]*C[y] for x,y,k in edges)/2
        a=sum(k*A[x]*C[y] for x,y,k in edges)
        b=sum(k*B[x]*C[y] for x,y,k in edges)
        assert i[u]==a+T and i[v]==b+T
        assert h-K==a+b+T
        m=p*min(f[u],f[v])
        Z+=m
        holes+=m*D
        off+=m*(h-K)
        central+=p*f[v]*D
        outside+=p*f[v]*a
    assert central==outside<=R
    assert Z>=2*h*h/(1-h)
    assert holes<=R and off<=2*R
    return h,R,Z,holes,off

w=list(map(F,('.21','.21','.58')))
r,t=F('.82'),F('.86')
W=[[0,0,r],[0,0,t],[r,t,0]]
value=check(w,W)
print('witness h R Z weighted_D weighted_mu',*value)
print('witness repair upper',3*value[1]/value[2])
edges=list(combinations(range(5),2))
n=0
for mask in range(1<<len(edges)):
    P=[[0]*5 for _ in range(5)]
    for j,(x,y) in enumerate(edges):
        P[x][y]=P[y][x]=(mask>>j)&1
    if any(P[x][y]*P[y][z]*P[z][x] for x,y,z in combinations(range(5),3)):
        continue
    check([F(1,5)]*5,P)
    check([F(j,15) for j in range(1,6)],P)
    n+=1
print('five-label templates, two weightings each',n)
assert n==388
# Worst scalar comparisons at rho<=1/4 and R/Z <= rho^4/2500.
assert (1-F(3,2500*64))**2/50 - F(1,16*2500) - F('.01415') > F('.0058')
assert F('.01415')**2>F(1,5000)
print('PASS annular gap .0058 rho^2')
