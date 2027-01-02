"""Exact independent controls for H86: robust rectangle pressure."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

def subsets(n):
    return [tuple(i for i,t in enumerate(bits) if t) for bits in product((0,1),repeat=n)]

def total(v): return sum(v,F(0))
def dot(a,b): return total(x*y for x,y in zip(a,b))
def mv(M,x): return [dot(row,x) for row in M]
def transpose(M): return list(zip(*M))

def control(X,mu,bA,bB):
    nA,nB=len(bA),len(bB)
    m=total(total(r) for r in mu)
    rA=[bA[i]-total(mu[i]) for i in range(nA)]
    rB=[bB[j]-total(mu[i][j] for i in range(nA)) for j in range(nB)]
    assert min(rA+rB)>=0
    rect=[]
    for R in subsets(nA):
        for S in subsets(nB):
            c=total(bA[i] for i in range(nA) if i not in R)+total(bB[j] for j in S)
            z=total(X[i][j] for i in R for j in range(nB) if j not in S)
            # Exact approximate-cover identity, including uncovered mu.
            double=total(mu[i][j] for i in range(nA) if i not in R for j in S)
            uncovered=total(mu[i][j] for i in R for j in range(nB) if j not in S)
            assert c==m+total(rA[i] for i in range(nA) if i not in R)+total(rB[j] for j in S)+double-uncovered
            rect.append((R,S,c,z))
    M=min(c for _,_,c,z in rect if z==0)
    if M==m: return False
    T=(M+m)/2
    eta=min(z for _,_,c,z in rect if c<T)
    assert eta>0
    d=T-m; V=F(max(1,nA,nB)); n=int(4*m/d)+1
    lam=max(F(1),max(total(row) for row in X),max(total(row) for row in transpose(X)))
    eps=min(F(1),d/(8*V))
    f=rA[:]; alpha=rA[:]
    raw=[]; tau_min=None; Rprev=set(); Sprev=set()
    for k in range(n):
        tau=min(eps/2,eta*eps/(2*V))
        tau_min=tau if tau_min is None else min(tau_min,tau)
        g=mv(transpose(X),f)
        beta=mv(transpose(X),alpha)
        raw.append(dot(rB,beta))
        assert dot(rB,g)==total(F(comb(k,j))*raw[j] for j in range(k+1))
        R={i for i,x in enumerate(f) if x>=eps}
        S={j for j,x in enumerate(g) if x>=tau}
        assert Rprev<=R and Sprev<=S
        Rprev,Sprev=R,S
        c=next(c for RR,SS,c,z in rect if set(RR)==R and set(SS)==S)
        z=next(z for RR,SS,c,z in rect if set(RR)==R and set(SS)==S)
        assert z<=eta/2 and c>=T
        f=[x+y for x,y in zip(f,mv(mu,g))]
        alpha=mv(mu,beta)
        eps=min(eps/2,d*tau/(8*V))
    j=max(range(n),key=lambda j:raw[j])
    assert raw[j]>d*tau_min/(2**n)
    accepted=raw[j]/(max(1,j)*lam**(j+1))
    assert accepted>d*tau_min/(2**n*max(1,n-1)*lam**n)
    return True

# Exhaustive discrete max of independent omitted rectangle with caps.
count=0
for U,V,H in product(range(1,8),range(1,8),range(30)):
    best=max(F(U)+min(F(V),F(H,U)),F(V)+min(F(U),F(H,V)))
    for x,y in product(range(U+1),range(V+1)):
        if x*y<=H: assert x+y<=best
    count+=1
# One complete weighted core: verify robust product-defect inequality
# algebraically without floating sqrt; P=Q=1, omission=0, Vtot=1.
for i,j in product(range(11),repeat=2):
    x,y=F(i,10),F(j,10)
    cost=2-x-y
    if cost<1: assert (1-cost)**2<=x*y
# Genuine three-edge augmentation with zero direct insertion.
X=[[F(1),F(0)],[F(1),F(1)]]
mu=[[F(0),F(0)],[F(1),F(0)]]
assert control(X,mu,[F(1)]*2,[F(1)]*2)
rng=Random(86017); tested=0
for k in range(100):
    p=q=3
    X=[[F(rng.randrange(3)) for j in range(q)] for i in range(p)]
    bA=[F(1)]*p; bB=[F(1)]*q
    mu=[[F(0) for j in range(q)] for i in range(p)]
    for i,j in [(i,j) for i in range(p) for j in range(q)]:
        if X[i][j] and rng.randrange(4)==0:
            mu[i][j]=min(F(1,2),bA[i]-total(mu[i]),bB[j]-total(mu[a][j] for a in range(p)))
    tested+=control(X,mu,bA,bB)
print("PASS",count,"exact rectangle-cap bounds; 121 complete-core products")
print("PASS",tested+1,"nonmaximal weighted laws: genuine rectangle pressure, binomial paths, accepted gain")
