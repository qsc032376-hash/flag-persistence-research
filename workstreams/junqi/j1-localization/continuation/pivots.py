"""L17–L18. Ordered pivot and refinement normalization checks."""
from fractions import Fraction as F
from itertools import product
if not __debug__:
    raise RuntimeError('enable assertions')
for t in [3,2]:
    V=range(5)
    G=[{v for v in V if min(u,v)<2<=max(u,v)<t+2} for u in V]
    f=[F(len(N),5) for N in G]
    h=sum(f)/10
    Q=sum(x*x for x in f)/5
    common=both=minsum=0
    for u,v in product(V,repeat=2):
        d=F(len(G[u]&G[v]),5)
        common+=d/25
        both+=d*d/25
        assert max(0,f[u]+f[v]-1)<=d<=min(f[u],f[v])
        if v in G[u]:
            assert d==0
            minsum+=min(f[u],f[v])/25
    assert common==Q and both==F(8*t*t,625)
    print('K 2',t,'h Q Ecommon Ecommon2 edge_min',h,Q,common,both,minsum)
def moments(w):
    p=list(map(F,('.82','.86','.86','0')))
    assert sum(w)==1
    idx=range(4)
    def W(i,j):
        return p[i] if j==3 else (p[j] if i==3 else 0)
    f=[sum(w[j]*W(i,j) for j in idx) for i in idx]
    assert all(W(i,i)==0 for i in idx)
    two_h=sum(x*y for x,y in zip(w,f))
    Q=sum(x*y*y for x,y in zip(w,f))
    assert two_h==2*sum(w[i]*w[j]*W(i,j) for i in idx for j in idx if i<j)
    return two_h,two_h/2,Q
before=moments(list(map(F,('.21','.21','0','.58'))))
after=moments(list(map(F,('.21','.07','.14','.58'))))
assert before==after and before[1:]==(F(12789,62500),F(53731461,312500000))
print('before = after',*after)
