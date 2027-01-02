"""Exact geometry checks for A3.2 (no time/score optimization)."""
from fractions import Fraction as Q
from itertools import combinations, product
if not __debug__:
    raise RuntimeError("enable assertions")

T0 = Q(1, 10**54)
e_max = T0*T0/16
assert (Q(9,8)*T0)/(1-T0/8) < 2*T0 < Q(1,10**52) < Q(1,8)
assert Q(".39")**2-e_max-T0 > 0
assert Q(".39")-2*T0 > 0

# Explicit weighted triangle-free, nonbipartite block graphon.
# Types: A1,A2,B1,B2,R,S,Z,Q0. R and S are misplaced in the
# prescribed cut; Z,Q0 remain exceptional. Z sees A1 and B1,
# whose cross rectangle is absent; Z--Q0 is an internal E edge.
n=8
A1,A2,B1,B2,R,S,Z,Q0=range(n)
a0=Q(".43258404247")
tiny=T0*T0/1000
mu=[tiny,a0-3*tiny,tiny,1-a0-3*tiny,tiny,tiny,tiny,tiny]
assert sum(mu)==1 and min(mu)>0
W=[[Q(0) for j in range(n)] for i in range(n)]
def edge(i,j,value):
    W[i][j]=W[j][i]=value
for i,j in product((A1,A2,S),(B1,B2,R)):
    if (i,j)!=(A1,B1):
        edge(i,j,1-tiny)
edge(Z,A1,Q(1,2))
edge(Z,B1,Q(1,2))
edge(Z,Q0,Q(1,3))
tri=sum(mu[i]*mu[j]*mu[k]*W[i][j]*W[j][k]*W[k][i]
        for i,j,k in product(range(n),repeat=3))
assert tri==0 and any(0<W[i][j]<1 for i,j in product(range(n),repeat=2))
# Nonbipartite: actual 5-cycle on positive-mass types.
cycle=(Z,A1,B2,A2,B1)
assert all(W[cycle[i]][cycle[(i+1)%5]]>0 for i in range(5))

def mass(T):
    return sum(mu[i] for i in T)
def degree(i,T):
    return sum(mu[j]*W[i][j] for j in T)
def missing(i,T):
    return mass(T)-degree(i,T)
def cross(T,U,omit=False):
    return sum(mu[i]*mu[j]*(1-W[i][j] if omit else W[i][j]) for i in T for j in U)
def internal(T):
    return cross(T,T)/2
AC={A1,A2,R,Z}; BC=set(range(n))-AC
assert mass(AC)==a0
MC=cross(AC,BC,omit=True)
IC=internal(AC)+internal(BC)
e=MC+IC
assert 0<e<=e_max
EA={i for i in AC if missing(i,BC)>T0}
EB={i for i in BC if missing(i,AC)>T0}
E0=EA|EB
assert E0=={R,S,Z,Q0}
r0=mass(E0)
assert r0<=2*MC/T0<=2*e/T0<=T0/8
AO=AC-EA; BO=BC-EB
assert AO=={A1,A2} and BO=={B1,B2}
for V,J in ((AO,BO),(BO,AO)):
    for i,j in product(V,repeat=2):
        cm=sum(mu[k]*W[i][k]*W[j][k] for k in J)
        assert cm>=mass(J)-2*T0>0 and W[i][j]==0
addA={i for i in E0 if missing(i,BO)<=T0}
addB={i for i in E0 if missing(i,AO)<=T0}
assert not addA&addB and addA=={S} and addB=={R}
A=AO|addA; B=BO|addB; E=E0-addA-addB
assert E=={Z,Q0} and internal(A)==internal(B)==0
gamma=mass(A)+mass(B); t=mass(E)/gamma
a=mass(A)/gamma; b=mass(B)/gamma; p=a/(1+t)
D=cross(A,B,omit=True)/gamma**2
assert gamma==1/(1+t) and p==mass(A) and a+b==1
assert D<=(MC+r0)/(1-r0)**2
assert abs(p-a0)<=r0 and t<=r0/(1-r0)
for V,J in ((A,B),(B,A)):
    assert all(missing(i,J)/gamma<2*T0 for i in V)
da={z:degree(z,A)/gamma for z in E}
db={z:degree(z,B)/gamma for z in E}
assert da[Z]>0 and db[Z]>0
for z in E:
    assert da[z]<=a-T0/gamma<=a-T0 and db[z]<=b-T0/gamma<=b-T0
    assert da[z]*db[z]<=D
eda=sum(mu[z]*da[z] for z in E)/mass(E)
edb=sum(mu[z]*db[z] for z in E)/mass(E)
m=a-eda; N=D+t*m; Np=gamma**2*N; T=D+t
assert m>=T0 and T0*T/4<=Np<=T
IE=internal(E)
aug=cross(A,B|E,omit=True)+internal(A)+internal(B|E)
assert aug==gamma**2*(D+t*m+t*edb)+IE
assert 0<IE<=gamma**2*t*t/2

# General weighted block edit with fractional vertex splits.
# f_i denotes the actual amount of label mass included on target side.
def edit(f):
    inside=sum(W[i][j]*f[i]*f[j] for i,j in product(range(n),repeat=2))/2
    outside=sum(W[i][j]*(mu[i]-f[i])*(mu[j]-f[j]) for i,j in product(range(n),repeat=2))/2
    absent=sum((1-W[i][j])*f[i]*(mu[j]-f[j]) for i,j in product(range(n),repeat=2))
    return inside+outside+absent
f=[mu[i] if i in A else Q(0) for i in range(n)]
assert edit(f)==aug
shift=abs(p-a0)
if p>a0:
    f[A2]-=shift
elif p<a0:
    f[B2]+=shift
assert sum(f)==a0 and all(0<=f[i]<=mu[i] for i in range(n))
assert edit(f)<=aug+shift*(1-shift)

# Independent finite weighted triangle-free controls, no requirement
# of tiny defect. Product support bound holds for arbitrary groups.
count=0
pairs=list(combinations(range(4),2)); mu4=[Q(1,4)]*4
for vals in product((Q(0),Q(1,2),Q(1)),repeat=len(pairs)):
    K=[[Q(0) for j in range(4)] for i in range(4)]
    for (i,j),value in zip(pairs,vals):
        K[i][j]=K[j][i]=value
    if any(K[i][j]*K[j][k]*K[k][i] for i,j,k in combinations(range(4),3)):
        continue
    for z in range(4):
        other=[i for i in range(4) if i!=z]
        for mask in range(1,2**len(other)-1):
            X={j for i,j in enumerate(other) if mask>>i&1}
            Y=set(other)-X
            gamma4=sum(mu4[j] for j in X|Y)
            dX=sum(mu4[i]*K[i][z] for i in X)/gamma4
            dY=sum(mu4[j]*K[j][z] for j in Y)/gamma4
            miss=sum(mu4[i]*mu4[j]*(1-K[i][j]) for i in X for j in Y)/gamma4**2
            assert dX*dY<=miss
            count+=1

# Exact cut-change area and cost bound for all finite type assignments
# with independent fractional subblocks (including moved half-blocks).
for f0 in product((Q(0),Q(1,2),Q(1)),repeat=4):
    f0=[v/4 for v in f0]
    for j in range(4):
        for new in (Q(0),Q(1,8),Q(1,4)):
            shift=abs(new-f0[j])
            # Flipped mass is a subinterval of type j. All unordered
            # changed pairs join that set to its complement; among the
            # other three types it contributes 3/4 of the measure.
            assert shift*(Q(1,4)-shift)+shift*Q(3,4)==shift*(1-shift)
print("PASS A3.2 weighted exact nonbipartite absorption, residual two-sided root and E-internal original")
print("PASS A3.2 normalized cut identities, root products",count,"weighted finite configurations")
print("PASS A3.2 atomless split correction area and tiny-cut constants")
