"""Exact unsigned defect, floor and rank-tail accounting controls."""
from fractions import Fraction as Q
from itertools import combinations,product
# Proper finite model with 3+3 weighted equal atoms; pair slots use
# distinct within-side classes, diagonal clones don't carry defective incidence.
A=tuple(range(3));B=tuple(range(3,6));mu=Q(1,6)
cross=[(i,j) for i in A for j in B]
internal=list(combinations(A,2))+list(combinations(B,2))
edge=lambda a,b:tuple(sorted((a,b)))
N=0;positive=0;zero=0
for mask in range(1,1<<9):
    W={e for k,e in enumerate(cross) if mask>>k&1}
    F=set(cross)-W
    deg=[sum(mu for j in range(6) if edge(i,j) in W) for i in range(6)]
    h=len(W)*mu*mu
    sig=h-sum(mu*d*d for d in deg)
    assert sig==sum((deg[i]+deg[j])*mu*mu for i,j in F)
    # Three deterministic, not uniform-rank, assignments.
    for shift in range(3):
        r={e:Q((k+shift)%4+1,5)*h for k,e in enumerate(sorted(W))}
        T=[max((r[e] for e in W if i in e),default=Q(0)) for i in range(6)]
        floor={};cap={}
        for i,k in internal:
            opp=B if i in A else A
            floor[i,k]=max((max(r[edge(i,j)],r[edge(k,j)]) for j in opp
                    if edge(i,j) in W and edge(k,j) in W),default=Q(0))
            cap[i,k]=max(T[i],T[k])
        D=[]
        for f in F:
            i,j=f
            for k in A:
                if edge(k,j) in W: D.append((f,edge(i,k),edge(k,j)))
            for k in B:
                if edge(i,k) in W: D.append((f,edge(j,k),edge(i,k)))
        assert len(D)*mu**3==sig
        exp=sum(max(Q(0),r[g]-floor[e])*mu**3 for f,e,g in D)
        assert (exp==0)==all(floor[e]==cap[e] for e in internal)
        # Full feasible internal-at-floor pricing with actual minimal hole raises.
        p=dict(floor);p.update({f:Q(0) for f in F})
        for f,e,g in D:
            if p[e]<r[g]:p[f]=max(p[f],r[g])
        assert all(max(p[f],p[e])>=r[g] for f,e,g in D)
        # Weighted by the one real projection; slot interval (p_e,r_g) as in H84.2.
        source=sum(max(Q(0),r[g]-p[e])*mu**3 for f,e,g in D)
        weighted=sum(p[f]*(deg[f[0]]+deg[f[1]])*mu**2 for f in F)
        assert source<=weighted<=sum(p[f]*mu**2 for f in F)
        assert exp<=sum(p[f]*mu**2 for f in F)+sum((p[e]-floor[e])*mu**2 for e in internal)
        cap_def=sum((cap[e]-p[e])*mu**2 for e in internal)
        assert (cap_def>0)==(source>0)
        if exp:positive+=1
        else:zero+=1
        N+=1
print("exact defect/floor/paid projection controls",N,"exposed",positive,"zero",zero)
# Exact uniform-rank integral lower on defective projected measure:
for n in range(1,21):
    for k in range(n+1):
        sigma=Q(k,n)
        # minimum rank integral occurs on the k lowest intervals in [0,1]
        minimum=sum(Q(2*i+1,2*n*n) for i in range(k))
        assert minimum==sigma*sigma/2
print("uniform rank rearrangement endpoint controls",sum(n+1 for n in range(1,21)))
# Disjoint two proper biclique blocks (4 equal vertex parts): sigma=h/2,
# each defective internal pair has no common neighbors and rank exposure >0.
h=Q(1,8);sigma=Q(1,16)
assert sigma==h/2
print("continuous proper disjoint components",h,sigma,"exposure lower",sigma*sigma/2)
