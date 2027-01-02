"""Exact shared-witness and recovered-color interval controls."""
from fractions import Fraction as Q
from itertools import product
from random import Random
rng=Random(7114)

# Small physical crossing arrays; rank/price grids only check the
# Fubini/counting identity, not feasibility or unrestricted optima.
A=range(4); B=range(4,8); V=range(8); n=len(V)
def edge(i,j):return tuple(sorted((i,j)))
def cross(e):return (e[0] in A)!=(e[1] in A)
allpairs=[(i,j) for i in V for j in V if i<j]
crossed=[e for e in allpairs if cross(e)]
checks=0; power_strict=0; same_contact_both=0
for _ in range(100):
    gs={e:Q(rng.randint(1,7),8) for e in crossed if rng.randrange(3)==0}
    p={e:Q(0) if e in gs else Q(rng.randrange(9),8) for e in allpairs}
    pp={e:Q(0) if e in gs else
        min(Q(1),p[e]+Q(rng.randrange(5),8)) if cross(e)
        else max(Q(0),p[e]-Q(rng.randrange(3),8)) for e in allpairs}
    for t in (Q(2,8),Q(4,8),Q(6,8),Q(1)):
        # Positive-fiber originals only, as in a.e. H38 support.
        fractions=[]; loads={f:Q(0) for f in crossed}
        dirs={f:set() for f in crossed};actual=0
        for g,r in gs.items():
            if not r<t: continue
            obs=[]; new_strict=False
            for k in V:
                if k in g: continue
                a,f=sorted([edge(g[0],k),edge(g[1],k)],key=cross)
                if max(pp[a],pp[f])<t:new_strict=True
                if max(p[a],p[f])<t:obs.append((f,k))
            if not obs:continue
            hit=[(f,k) for f,k in obs if p[f]<t<=pp[f]]
            R=Q(len(hit),len(obs));fractions.append(R)
            if not new_strict:
                actual+=1;assert R==1
            for f,k in hit:
                loads[f]+=Q(1,len(obs));dirs[f].add(k in A)
        z1=sum(fractions);z2=sum(r*r for r in fractions);zinfty=sum(r==1 for r in fractions)
        assert z1==sum(loads.values())
        assert actual<=zinfty<=z2<=z1
        power_strict+=z2<z1
        same_contact_both+=sum(len(v)==2 for v in dirs.values())
        checks+=1
assert power_strict and same_contact_both
print("PASS",checks,"shared-contact normalized arrays; strict powers",power_strict,
      "contacts used from both orientations",same_contact_both)

# A narrow price atom at the *upper* raised endpoint must be
# counted; dropping <= in the receiving set is not safe.
old=Q(2,5);new=t=Q(3,5)
assert old<t<=new and not old<t<new
print("PASS closed receiving endpoint")

# Continuous uniform-rank intervals and exact atomic event price
# weights by color. Threshold constants may equal atom prices.
parts=[(Q(0),Q(1,4),Q(1,2)),(Q(1,4),Q(1,2),Q(3,4)),
       (Q(1,2),Q(3,4),Q(3,4)),(Q(3,4),Q(1),Q(1))]
atoms=[("AA",Q(1,4),Q(1,24)),("AA",Q(1,2),Q(1,8)),
       ("BB",Q(1,4),Q(1,24)),("BB",Q(1,2),Q(1,32)),
       ("AB",Q(3,4),Q(1,16))]
low={x:Q(0) for x in ("AA","BB","AB")};hi=dict(low)
ties=[]
for l,r,tau in parts:
    assert tau>=r
    for x,t,w in atoms:
        mass=max(Q(0),min(r,t)-l)*w
        if t<tau:low[x]+=mass
        if t<=tau:hi[x]+=mass
        if t==tau and mass:ties.append((x,mass))
cm=low["AA"]-hi["BB"];cp=hi["AA"]-low["BB"]
d=max(Q(0),cm,-cp)
# Check all extreme allocations of possible tie masses. Interim
# allocations lie in their convex hull; geometry may restrict them
# further. The pressure theorem needs genuine actual marked trials.
for flags in product((0,1),repeat=len(ties)):
    values=dict(low)
    for b,(x,v) in zip(flags,ties):values[x]+=b*v
    chi=values["AA"]-values["BB"]
    assert cm<=chi<=cp and abs(chi)>=d
assert d>0
print("PASS color-separated recovery interval",cm,cp,"distance",d,
      "true recovered mass bracket",sum(low.values()),sum(hi.values()))
# Illustrative inequality (not a constructed optimum).
L=Q(1,100);Uminus=Q(99,10000);kappa=Q(2);d=Q(1,100)
assert Uminus<L<Uminus+kappa*d*d
print("conditional recovered-pressure contradiction margin",Uminus+kappa*d*d-L)
