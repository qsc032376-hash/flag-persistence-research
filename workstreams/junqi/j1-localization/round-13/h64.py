"""Exact finite controls for H64's continuous matching arithmetic."""
from fractions import Fraction as Q
from random import Random
from itertools import product

def masses(mat, ni, nx):
    return ([sum(mat.get((i,j), Q(0)) for j in range(nx)) for i in range(ni)],
            [sum(mat.get((i,j), Q(0)) for i in range(ni)) for j in range(nx)])

def trim(mat, caps):
    ni,nx=map(len,caps)
    ds=masses(mat,ni,nx)
    aa=[[max(Q(0),d-b)/d if d else Q(0) for d,b in zip(side,cap)]
        for side,cap in zip(ds,caps)]
    out={(i,j):m*(1-max(aa[0][i],aa[1][j])) for (i,j),m in mat.items()}
    D=sum(max(Q(0),d-b) for side,cap in zip(ds,caps) for d,b in zip(side,cap))
    O=sum(m*min(aa[0][i],aa[1][j]) for (i,j),m in mat.items())
    assert sum(out.values())==sum(mat.values())-D+O
    assert all(d<=b for side,cap in zip(masses(out,ni,nx),caps)
               for d,b in zip(side,cap))
    return out,D,O

def addmat(a,b):
    return {e:a.get(e,Q(0))+b.get(e,Q(0)) for e in a.keys()|b.keys()}

q=Q(1,5)
aligned={(0,0):Q(1),(1,1):Q(1)}
caps=[[1-q]*2,[1-q]*2]
result,D,O=trim(aligned,caps)
assert sum(result.values())==Q(8,5)
assert D==4*q and O==2*q
rho={(0,0):q,(1,1):q}
assert all(sum(v for e,v in rho.items() if e[0]==i)==q for i in range(2))
assert sum(trim(aligned,[[0]*2,[0]*2])[0].values())==0
print("aligned partial",sum(result.values()),"blanked",0,"loss",2*q)

# Packed slots 0,1 on both sides; reference partners are outside cycle.
external={(0,2):Q(1),(1,3):Q(1),(2,0):Q(1),(3,1):Q(1)}
out,D,O=trim(external,[[1-q]*2+[Q(1)]*2]*2)
assert sum(out.values())==4-4*q and D==4*q and O==0
print("disjoint partners loss",D)

rng=Random(6413)
for _ in range(160):
    ni,nx=4,5
    omega=[[Q(rng.randint(2,10),8) for _ in range(n)] for n in (ni,nx)]
    mat={(i,j):Q(rng.randrange(3),128) for i,j in product(range(ni),range(nx))}
    ds=masses(mat,ni,nx)
    assert all(d<=w for side,ws in zip(ds,omega) for d,w in zip(side,ws))
    z=[[Q(rng.randrange(9),8) for _ in range(n)] for n in (ni,nx)]
    b=[[w*(1-v) for w,v in zip(ws,zs)] for ws,zs in zip(omega,z)]
    _,D,_=trim(mat,b)
    assert D<=sum(w*v for ws,zs in zip(omega,z) for w,v in zip(ws,zs))
print("PASS 160 exact tilted trimming controls")

# Good cycle projected matching and partially floor-bound tuples.
for _ in range(160):
    ni=nx=4
    mat={(0,0):Q(2,3),(1,1):Q(1,2),(2,2):Q(1,4),(3,3):Q(1,4)}
    rho={}
    qA=Q(0)
    for k in range(rng.randrange(1,5)):
        ii=rng.sample(range(ni),2);jj=rng.sample(range(nx),2)
        weight=Q(rng.randint(1,2),40)
        qA+=weight
        r={(ii[0],jj[0]):weight,(ii[1],jj[1]):weight}
        rho=addmat(rho,r)
    zA=masses(rho,ni,nx)
    assert sum(rho.values())==2*qA
    qB=Q(1,20)
    # Three above-floor slots and one floor slot in this control.
    zB=[[qB,Q(0),Q(0),Q(0)],[qB,qB,Q(0),Q(0)]]
    floor_charge=qB
    z=[[a+b for a,b in zip(s,t)] for s,t in zip(zA,zB)]
    assert all(v<=1 for side in z for v in side)
    eta={e:min(mat.get(e,Q(0)),rho.get(e,Q(0))) for e in mat.keys()|rho.keys()}
    em=sum(eta.values())
    epsilon=2*qA-em
    assert epsilon>=0
    remaining={e:mat.get(e,Q(0))-x for e,x in eta.items()}
    out,D,O=trim(remaining,[[1-v for v in side] for side in z])
    K=Q(1)+sum(mat.values())
    R=Q(1)-floor_charge+sum(out.values())
    assert R>=K-2*(qA+qB)-2*qB-epsilon+O
print("PASS 160 exact alignment controls with floor-bound remainder")

# Conditional bridge arithmetic, no model-generated history.
D0=Q(1,100);q=Q(1,10);N0=Q(1,20);qB=Q(0);eps=Q(1,100)
rhs=(q-N0)-2*(D0+2*qB+eps)
assert rhs==Q(1,100)>0
print("conditional strict loss lower",rhs)

# Independent exact finite check of the old-price gap identity
# and its two-order alignment consequence. Each price-paid set
# is a vertex cover of this K_2,2 slot cycle.
for old in [(1,1,0,0),(1,1,0,1),(1,1,1,1)]:
    for new in [(0,0,1,1),(0,1,1,1),(1,1,1,1)]:
        mat={(0,0):Q(2,3),(0,1):Q(1,6),(1,0):Q(1,6),(1,1):Q(2,3)}
        d=masses(mat,2,2)
        def gap(s):
            assert all(s[i] or s[2+j] for i,j in product(range(2),repeat=2))
            dd=sum((1-v)*int(yes) for v,yes in zip(d[0]+d[1],s))
            both=sum(v*s[i]*s[2+j] for (i,j),v in mat.items())
            assert Q(sum(s))-sum(mat.values())==dd+both
            return dd+both
        J=gap(old);Jn=gap(new);L=Q(sum(new)-sum(old))
        assert Jn==J+L
        for chosen in [((0,0),(1,1)),((0,1),(1,0))]:
            qq=Q(1,5)
            pck={e:qq for e in chosen}
            eta={e:min(qv,mat[e]) for e,qv in pck.items()}
            eps=2*qq-sum(eta.values())
            E=sum(v*(old[i]*old[2+j]+new[i]*new[2+j]) for (i,j),v in pck.items())
            assert L>=E-2*eps-2*J
print("PASS direct old/new gap and alignment controls")
