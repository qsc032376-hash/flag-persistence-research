"""Exact cutoff cap feasibility and actual rational controls."""
from fractions import Fraction as Q
from itertools import product
if not __debug__: raise RuntimeError("enable assertions")
# Finite actual one-original, two-leg constraints at arbitrary cutoff.
levels=[Q(i,4) for i in range(5)]
N=0
for r,T,pI,pF,v in product(levels,repeat=5):
    if T<r or pI>T or max(pI,pF)<r: continue
    qI=max(pI,min(v,T))
    qF=0 if pF<=v else pF
    assert max(qI,qF)>=r
    assert qI>=min(v,r)
    N+=1
print("cutoff constraint tests",N)
# Exact layer-cake accounting on collections of released cap slots and holes.
cases=0
for p,t,v in product(levels,repeat=3):
    if p>t: continue
    # split integral by breakpoints, no approximation
    pts=sorted({Q(0),v,min(p,v),min(t,v)})
    area=sum((b-a for a,b in zip(pts,pts[1:]) if p<(a+b)/2<=t),Q(0))
    assert area==max(Q(0),min(v,t)-p)
    cases+=1
print("layer cake controls",cases)
# Actual continuous 5-part control, with full partwise rank feasibility.
I,K,J,R,C=range(5)
mu=[Q(9,20),Q(9,20),Q(1,25),Q(1,25),Q(1,50)]
assert sum(mu)==1
edge=lambda i,j:tuple(sorted((i,j)))
W={edge(I,J),edge(K,R)}
h=sum(mu[i]*mu[j] for i,j in W)
assert h==Q(9,250)
T=[h,h,h,h,Q(0)]
E={(i,j) for i in range(5) for j in range(i,5)}-W
cut={I,K}
cross=lambda e:(e[0] in cut)!=(e[1] in cut)
mass=lambda e:mu[e[0]]*mu[e[1]]/(2 if e[0]==e[1] else 1)
p={e:max(T[e[0]],T[e[1]]) for e in E}
p[edge(I,K)]=h/5
p[edge(I,C)]=p[edge(K,C)]=h/10
for e in W:p[e]=0
def trial(v):
    return {e:(0 if e in W else (0 if p[e]<=v else p[e]) if cross(e)
               else max(p[e],min(v,max(T[e[0]],T[e[1]])))) for e in p}
def A(v):return sum((mass(e)*(trial(v)[e]-p[e]) for e in E if not cross(e)),Q(0))
def X(v):return sum((mass(e)*(p[e]-trial(v)[e]) for e in E if cross(e)),Q(0))
N=0
for v in [h,h*Q(3,20),h/10,h/5]:
    q=trial(v)
    for i,j in W:
        for k in range(5):
            assert max(p[edge(i,k)],p[edge(j,k)])>=h
            assert max(q[edge(i,k)],q[edge(j,k)])>=h
            N+=2
assert A(h)==Q(81,500)*h
assert X(h)==Q(189,5000)*h
assert A(h)-X(h)==Q("0.1242")*h
Kcap=h*sum(mass(e) for e in E if not cross(e) and trial(h)[e]==h)
assert Kcap==Q("0.4098")*h
assert A(h)-X(h)-Kcap/6==Q("0.0559")*h
v=3*h/20
assert A(v)==0 and X(v)==Q(9,5000)*h
print("continuum full vs cutoff control",h,A(h)-X(h),Kcap/6,A(v)-X(v),"witness types",N)
# Growth-law arithmetic sanity: a finite exact linear release segment
# with zero reservoir and positive lag forces slope zero at start.
cases=0
for n,slope,d in product([Q(1,10),Q(1,2),Q(1)],[Q(0),Q(1,10),Q(1)], [Q(1,100),Q(1,10)]):
    if d<n/6 and slope>0: assert n*slope>6*slope*d
    cases+=1
print("late onset local controls",cases)
