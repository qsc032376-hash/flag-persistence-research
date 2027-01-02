"""Exact finite controls of H69. These are not continuum histories."""
from fractions import Fraction as Q
from itertools import product
from random import Random

def allmatch(edges, left, right):
    # Integer capacities; dyadic/fractional controls use rational
    # rescaling. Enumeration, not an optimizer or failed-search upper.
    edges=tuple(edges)
    if not edges:
        yield {}
        return
    remL=list(left); remR=list(right); mat={}
    def rec(k):
        if k==len(edges):
            yield dict(mat); return
        i,j=edges[k]
        for x in range(min(remL[i],remR[j])+1):
            mat[i,j]=x; remL[i]-=x; remR[j]-=x
            yield from rec(k+1)
            remL[i]+=x; remR[j]+=x
    yield from rec(0)

def marg(a,n,m):
    return ([sum(v for (i,j),v in a.items() if i==k) for k in range(n)],
            [sum(v for (i,j),v in a.items() if j==k) for k in range(m)])

def mm(edges,L,R): return max(sum(a.values()) for a in allmatch(edges,L,R))

# All possible floor cases and payment labels; both perfect pairings
# are allowed in A. e1 old only; b1 new only; e2,b2 paid in
# compulsory respective orders. Floor roles are paid in both.
n=0
for f2,fb2,a,b in product((0,1),repeat=4):
    if f2 and not a or fb2 and not b: continue
    old=(1,1,0,b);new=(0,a,1,1)
    if not f2 and not fb2:
        choices=(((0,2),(1,3)),((0,3),(1,2)))
    elif f2 and fb2: choices=(((0,2),),)
    elif f2: choices=(((0,3),),)
    else: choices=(((1,2),),)
    for pairs in choices:
        assert len(pairs)==2-int(bool(f2 or fb2))
        floor={i for i,k in ((1,f2),(3,fb2)) if k}
        ends=[v for p in pairs for v in p]
        assert len(ends)==len(set(ends)) and not (floor&set(ends))
        assert all(old[i] or old[j] for i,j in pairs)
        assert all(new[i] or new[j] for i,j in pairs)
        Do=sum(old[i]*old[j] for i,j in pairs);Dn=sum(new[i]*new[j] for i,j in pairs)
        assert Do+Dn==a+b-f2-fb2
        n+=1
print("PASS",n,"above-floor/floor-aware cycle payment controls")

# Exhaustively optimize the alignment sum with integer capacities
# on every nonempty 2x2 relation, and check the exact identity.
# Capacities 2 encode half-capacity units.
n=0
E=list(product(range(2),repeat=2))
for flags in product((0,1),repeat=4):
    edges=[e for e,b in zip(E,flags) if b]
    refs=list(allmatch(edges,[2,2],[2,2]))
    for rho in refs:
        a=sum(rho.values()); l,r=marg(rho,2,2)
        best=max(sum(mu.values())+sum(min(mu.get(e,0),rho.get(e,0)) for e in edges) for mu in refs)
        residual=mm(edges,[2-x for x in l],[2-x for x in r])
        assert best==2*a+residual
        n+=1
print("PASS",n,"exact optimized alignment identities")

# Old paid-slot cover; reorient the same single-paid edges by
# paid/unpaid classes. Check the weighted finite Hall identity and
# the forcing-gap bracket with capacities 2.
rng=Random(6914); count=0
for _ in range(100):
    edges=[e for e in E if rng.randrange(2)]
    old=[rng.randrange(2) for i in range(4)]
    if not all(old[i] or old[2+j] for i,j in edges): continue
    refs=list(allmatch(edges,[2,2],[2,2]))
    rho=rng.choice(refs);a=sum(rho.values()); l,r=marg(rho,2,2)
    b=[2-x for x in l+r]
    paid=[i for i in range(4) if old[i]]
    unpaid=[i for i in range(4) if not old[i]]
    single=[]
    for i,j0 in edges:
        j=2+j0
        if old[i]!=old[j]:
            pp,uu=(i,j) if old[i] else (j,i)
            single.append((paid.index(pp),unpaid.index(uu)))
    deficiency=0
    for mask in product((0,1),repeat=len(paid)):
        D={i for i,v in enumerate(mask) if v}
        N={j for i,j in single if i in D}
        deficiency=max(deficiency,sum(b[paid[i]] for i in D)-sum(b[unpaid[j]] for j in N))
    max_single=mm(single,[b[i] for i in paid],[b[i] for i in unpaid])
    assert max_single==sum(b[i] for i in paid)-deficiency
    P=sum(2 for x in old if x)
    Jstar=P-a-mm(edges,[2-x for x in l],[2-x for x in r])
    Do=sum(v*old[i]*old[2+j] for (i,j),v in rho.items())
    assert Do<=Jstar<=Do+deficiency
    count+=1
print("PASS",count,"weighted Hall and forced-gap controls")
edges=[(0,0),(1,1),(0,1),(1,0),(0,2),(1,3),(2,0),(3,1)]
# Perfectly aligned forced matching consumes four reserved slots,
# leaving two outside slots on each side with no edges.
rho={(0,0):1,(1,1):1}
l,r=marg(rho,4,4)
assert mm(edges,[1]*4,[1]*4)==4
assert mm(edges,[1-x for x in l],[1-x for x in r])==0
print("disjoint-partner obstruction forced gap",2)
