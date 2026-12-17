from collections import Counter
from fractions import Fraction as Q
from itertools import product
def template(a,e,odd):
    u,v=a-e/2,1-a-e/2
    n=5 if odd else 10
    w=[u,v]+[e/n]*n
    E=[(0,1)]
    if odd:
        E += [(i+2,(i+1)%5+2) for i in range(5)]
    else:
        E += [(i+2,j+7) for i in range(5) for j in range(5) if i!=j]
    h=sum(w[i]*w[j] for i,j in E)
    d=Counter()
    for i in range(len(w)):
        f=sum(w[j] if i==k else w[k] if i==j else 0 for k,j in E)
        d[f]+=w[i]
    best=Q(0)
    for partial in range(len(w)):
        fixed=[j for j in range(len(w)) if j!=partial]
        for bits in product((0,1), repeat=len(w)-1):
            r=[Q(0)]*len(w)
            for j,t in zip(fixed,bits):r[j]=w[j]*t
            r[partial]=a-sum(r)
            if not 0<=r[partial]<=w[partial]:continue
            best=max(best,sum(r[i]*(w[j]-r[j])+r[j]*(w[i]-r[i]) for i,j in E))
    D=h+a*(1-a)-2*best
    assert h==u*v+e**2/5
    assert D==e/2-(Q(37,100) if odd else Q(9,20))*e**2
    return d,D
for a,e in [(Q(".4326"),Q(".01")),(Q(".4321"),Q(".003")),(Q(".4329"),Q(".00007"))]:
    b,db=template(a,e,False);o,do=template(a,e,True)
    assert b==o and do-db==2*e**2/25
    print("same degree distribution, edit gap",a,e,do-db)
