"""Exact two-marginal and balanced-control checks of H81's continuous proofs."""
from fractions import Fraction as Q
from itertools import product
if not __debug__:
    raise RuntimeError("enable assertions")

# Independently compute the density from pairs in the 4-part model.
a=Q(1,4); b=a*a; h=2*b; S=Q(1,2)-h
C0=Q(3,32)
old=h*(1-h)/2-(h*S-2*b*h)
assert old==Q(3,128)<Q(".04372729422144104836")
parts=("K","I","J","L")
rank_coords=tuple(Q(2*i+1,16) for i in range(8))

def type_of(v,w): return frozenset((v[0],w[0]))
def original(v,w): return type_of(v,w) in (frozenset(("I","J")),frozenset(("K","L")))
def rank(v,w):
    t=type_of(v,w)
    if t==frozenset(("I","J")):
        return h*(v[2] if v[0]=="I" else w[2])
    if t==frozenset(("K","L")):
        return h*(v[2] if v[0]=="L" else w[2])
    return None
def price(v,w,new=False):
    if original(v,w): return Q(0)
    t=type_of(v,w)
    if t==frozenset(("K","I")):
        k,i=(v,w) if v[0]=="K" else (w,v)
        return Q(0) if new and k[1] else h*i[2]
    if t==frozenset(("J","L")):
        j,l=(v,w) if v[0]=="J" else (w,v)
        return Q(0) if new and j[1] else h*l[2]
    if t==frozenset(("K","J")):
        return h if new and (v[1] or w[1]) else Q(0)
    return h
def affected(v,w):
    assert original(v,w)
    t=type_of(v,w)
    c="J" if t==frozenset(("I","J")) else "K"
    return (v if v[0]==c else w)[1]

def weighted_classes(p):
    out=[]
    for c in parts:
        if c in ("K","J"):
            out.append(((c,True,Q(0)),a*p))
            if p<1: out.append(((c,False,Q(0)),a*(1-p)))
        else:
            out.extend(((c,False,z),a/len(rank_coords)) for z in rank_coords)
    return out

numroots=numwitness=0
for p in (Q(1,8),Q(1,4),Q(1,2),Q(3,4),Q(7,8),Q(1)):
    verts=weighted_classes(p)
    assert sum(wt for _,wt in verts)==1
    m=p*b*h/2; raises=(2*p-p*p)*b*h; L=raises-2*m
    # Derive cumulative measures from the actual three price classes
    # (zero atom, continuous uniform intermediate, h atom).
    oldzero=b; oldcontinuous=2*b
    newzero=2*p*b+(1-p)**2*b
    newcontinuous=2*(1-p)*b
    # Recovered event price mass integral over actual uniform density.
    Ua=p*newcontinuous*h/4; Ub=Ua
    U=Ua+Ub
    assert U==L
    assert Ua-Ub==0
    def signed_pair(v,w):
        if original(v,w):
            r=rank(v,w)
            oldbelow=oldzero+oldcontinuous*r/h
            newbelow=newzero+newcontinuous*r/h
            recovered=newcontinuous*(1-r/h) if affected(v,w) else Q(0)
            return newbelow-oldbelow+recovered
        pp=price(v,w,True)
        recovered=p*pp if 0<pp<h else Q(0)
        return price(v,w)-pp+recovered
    obj_w=obj_e=Q(0); integral=Q(0); l1=Q(0); cutA=Q(0); cutIL=Q(0)
    for v,wv in verts:
        R=Q(0); Rw=Q(0); Re=Q(0)
        for w,ww in verts:
            val=signed_pair(v,w)
            if original(v,w): Rw+=ww*val
            else: Re+=ww*val
            R+=ww*val
        # Midpoint integration is exact for all these affine functions,
        # flag masses are exact; this is a finite independent check of
        # the continuous formula, not a finite model of arbitrary ranks.
        expected= a*b*p*(2-p)*(1 if v[0] in ("I","L") else -1)
        assert R==Rw+Re==expected
        obj_w+=wv*Rw/2;obj_e+=wv*Re/2
        integral+=wv*R; l1+=wv*abs(R)
        if v[0] in ("K","I"): cutA+=wv*R
        if v[0] in ("I","L"): cutIL+=wv*R
        numroots+=1
    assert obj_w==obj_e==integral==cutA==0
    assert l1==a*b*p*(2-p)>0 and 2*cutIL==l1
    # Full protected score agrees with old. All-root bound would require
    # strictly positive loss under the global hypothesis.
    missing=l1*l1/(8*C0)
    assert missing>0
    if p==Q(1,2):
        assert L==Q(1,512) and l1==Q(3,256) and missing==Q(3,16384)
        early= p*h * a*a*(1-p)**2/2
        assert early==Q(1,2048)>0
    if p==1:
        assert L==U==0 and l1==a*b
        assert b*b/2==Q(1,512)

    # Finite witness-type controls on actual price function. A common
    # high event at both labels is never lost at the trial for affected
    # originals; a positive complementary class provides a rank blocker.
    vertices=[v for v,_ in verts]
    def early(v,w):
        if p<1:
            return v[0]==w[0]=="J" and not v[1] and not w[1]
        else:
            return v[0]==w[0]=="K"
    def installed(v,w):
        return original(v,w) or price(v,w,True)<h or early(v,w)
    for v,w in product(vertices,repeat=2):
        if not original(v,w): continue
        old_threshold=min(max(price(v,k),price(w,k)) for k in vertices)
        new_threshold=min(max(price(v,k,True),price(w,k,True)) for k in vertices)
        assert old_threshold==rank(v,w)
        assert new_threshold==(h if affected(v,w) else rank(v,w))
        if affected(v,w) and (p<1 or type_of(v,w)==frozenset(("I","J"))):
            assert not any(installed(v,k) and installed(w,k) for k in vertices)
        numwitness+=len(vertices)

# Independent generic finite-pair Fubini and centered partition controls.
# A signed law over four distinct labels, partitioned into unordered first
# pair and unordered second pair. Sum densities at each vertex and compare
# direct four-root bookkeeping, then coarsen to bins before abs value.
from random import Random
rng=Random(810)
for trial in range(80):
    verts=list(range(7))
    pair1={};pair2={};direct=[Q(0)]*7;total=Q(0)
    for _ in range(30):
        x,y,z,w=rng.sample(verts,4)
        g=tuple(sorted((x,y))); e=tuple(sorted((z,w)))
        wt=Q(rng.randrange(-6,7),700)
        pair1[g]=pair1.get(g,Q(0))+wt
        pair2[e]=pair2.get(e,Q(0))+wt
        total+=wt
        for j in (x,y,z,w): direct[j]+=wt
    root=[Q(0)]*7
    for table in (pair1,pair2):
        assert sum(table.values())==total
        for (x,y),wt in table.items():
            root[x]+=wt;root[y]+=wt
    assert root==direct and sum(root)==4*total
    # Center by subtracting uniform root mass and check finite partition.
    ctr=[v-4*total/7 for v in root]
    assert sum(ctr)==0
    bins=[sum(ctr[:2]),sum(ctr[2:5]),sum(ctr[5:])]
    assert sum(bins)==0 and sum(map(abs,bins))<=sum(map(abs,ctr))
print("PASS H81 actual balanced control, p=1/2 root L1 3/256 and pressure 3/16384")
print("PASS endpoint p=1 neutral prices and zero recovery, nonzero root imbalance")
print("PASS",numroots,"exact midpoint-integrated spatial root values;",numwitness,"finite witness-type checks")
print("PASS 80 independent signed two-pair marginal and partition arrays")
