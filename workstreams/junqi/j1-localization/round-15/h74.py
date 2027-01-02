"""Finite exact accounting controls; the continuous proof is in H74.md."""
from fractions import Fraction as Q
from itertools import product, combinations
# All permissible floor and unpaid combinations, including one-floor penalty.
rows=[]
for a,b,fe,fb in product(range(2),repeat=4):
    if a*fe or b*fb: continue
    dn=1-a-fe; do=1-b-fb; f1=fe+fb-2*fe*fb
    actual=dn-do-f1
    assert actual == b-a-2*fe*(1-fb)
    assert (actual>0)==bool(b and not a and not fe)
    rows.append(actual)
assert sorted(set(rows)) == [-2,-1,0,1]
print("signed floor cases",len(rows),sorted(set(rows)))
# Actual five-part proof: binary type check of every original/witness.
parts=range(5); K,I,J,L0,L1=parts
edge=lambda u,v:tuple(sorted((u,v)))
originals={edge(I,J),edge(K,L0),edge(K,L1)}
old0={edge(K,J),edge(I,L0),edge(I,L1)}
new0={edge(K,I),edge(J,L0)}
for old_or_new in (old0|originals,new0|originals):
    for u,v in originals:
        for k in parts:
            assert not (edge(u,k) in old_or_new and edge(v,k) in old_or_new)
for u,v in (edge(K,I),edge(K,J),edge(J,L1),edge(I,L1)):
    assert not any(edge(u,k) in originals and edge(v,k) in originals for k in parts)
raises=old0
# For theorem's original ranks each endpoint has full conditional support.
for u,v in raises:
    supports=[]
    for k in parts:
        if edge(u,k) in new0 and edge(v,k) in originals: supports.append((u,k))
        if edge(v,k) in new0 and edge(u,k) in originals: supports.append((v,k))
    assert supports, (u,v)
    if edge(u,v)==edge(K,J): assert len(supports)==2
print("feasible block controls",2*len(originals)*len(parts),"minimal raised blocks",len(raises))
h=Q(3,25); delta=h/4; c=h/(16*25); q=c/16
t0,t1=h/16,h/8; s0,s1=h/4,5*h/16; y0,y1=3*h/8,h/2
assert t1+delta<=h/2 and t1+delta/2<=s0 and s1<=t0+delta
assert y0>=t1+delta/2 and y1<=h/2
assert max(c*25/(t1-t0),c*25/(s1-s0),c*25/(y1-y0))<=1
assert 25*c<Q(1,2)-h
m=n=h/25; L=len(raises)*h/25-m-n
assert L==h/25 and q>0
print("continuous control rational mass",q,"price loss",L,"direction",q)
# Weighted-cover bounds and actual signed lower, finite weighted subset controls.
count=0
for v in product(rows,repeat=3):
    for weights in product((Q(0),Q(1,8),Q(1,4)),repeat=3):
        p=sum((z for x,z in zip(v,weights) if x>0),Q(0))
        neg=sum(((-x)*z for x,z in zip(v,weights) if x<0),Q(0))
        mass=sum(weights); nonpos=sum((z for x,z in zip(v,weights) if x<=0),Q(0))
        H=sum((x*z for x,z in zip(v,weights)),Q(0))
        assert H==p-neg and max(Q(0),mass-nonpos)-neg==H
        count+=1
print("signed lower controls",count)
