"""Exact constants for the anchored induced bipartite extension theorem."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("enable assertions")

m=Q(4,11)
k=1-2*m
c=Q(".1997")
rho=(c-m/2)/(k/4)
R=Q(".598")
N=10**6
eps=Q(1,N)
L=Q(1,2)+2*m
assert rho==Q(1967,7500) and Q(".512")**2<rho<R**2

# Reverse Cauchy for the required attachment degree and the purity margin.
def check_lower(a,b2,floor):
    assert a>0 and b2>=0 and a*a>b2
    low2=rho*(a*a-b2)
    assert low2>floor**2
    print("reverse Cauchy lower square",low2,"exceeds",floor,"squared")

eta0=Q(".17263")
check_lower(m,k*k/4,eta0+eps)
check_lower(L,(4*k+1)*k/4,R+2*eps)

# Mixed contact with the original retained labels.
cut=Q(".02")
for high,A in [(False,Q(".03")),(True,Q(".023"))]:
    J=1/(k/2+(cut if high else 0))+k/(4*A)
    if high:
        C=1/(4*J)
    else:
        assert 2*J*cut<1
        C=cut-J*cut**2
    W=J*k/4
    M=L-A-C-W
    assert M>0 and W>0
    assert 4*M*W*rho>(R+eps)**2
    print("mixed contact high asymmetry",high,"AM-GM lower square",4*M*W*rho)

assert eta0>R-Q(".512")
assert R**2-rho<(1-R-2*eps/k)**2 and 1-R>2*eps/k
assert eps**2/k>k/(4*N*N)
for target,beta in [(Q(".55"),Q(".313")),(Q(".5841"),Q(".295")),(R,Q(".288"))]:
    assert beta*(target+eps)<eta0 and beta<m
    print("target",target,"relative minimum degree exceeds",beta)
print("PASS anchored extension from a bipartite 4/11 terminal graph")

# Second set of parameters, using the certified lower bound in the last stage.
m=Q(10,29)
k=1-2*m
rho=Q(".55433")**2
L=Q(1,2)+2*m
R=Q(".6175")
eta0=Q(".17069")
check_lower(m,k*k/4,eta0+eps)
check_lower(L,(4*k+1)*k/4,R+2*eps)
for high,A in [(False,Q(".039")),(True,Q(".032"))]:
    J=1/(k/2+(cut if high else 0))+k/(4*A)
    if high:
        C=1/(4*J)
    else:
        assert 2*J*cut<1
        C=cut-J*cut**2
    W=J*k/4
    M=L-A-C-W
    assert M>0 and 4*M*W*rho>(R+eps)**2
    print("mixed, staged, high asymmetry",high,"lower square",4*M*W*rho)
assert eta0>R-Q(".55433")
assert R**2-rho<(1-R-2*eps/k)**2 and 1-R>2*eps/k
assert eps**2/k>k/(4*N*N)
assert Q(".276")*(R+eps)<eta0
print("PASS staged anchored extension .6175, relative minimum .276")
