"""Exact arithmetic for integrated threshold direction and logical scope."""
from fractions import Fraction as Q
from itertools import product
n=0;obstruct=0
for a,b,c in product(range(4),repeat=3):
    qA,qB1,qB2=Q(a,100),Q(b,100),Q(c,100)
    q=qA+qB1+qB2; qB=qB1+qB2;fB=qB1+2*qB2
    if not q:continue
    for old,new,gap,short in product(range(3),repeat=4):
        Do,Dn=Q(old,2)*(q-qB2),Q(new,2)*(q-qB2)
        Eact=Do+Dn+fB
        J=Do+Q(gap,100)
        s=min(Eact,Q(short,100));E=Eact-s
        dc=Q(1,1000)
        Phi=2*(dc+J+qB)-E
        assert Phi==2*dc+Do-Dn+qB1+2*(J-Do)+s
        assert (Phi<=0)==(Dn-Do>=2*dc+qB1+2*(J-Do)+s)
        if Dn<=Do:
            assert Phi>0;obstruct+=1
        # If threshold holds, one-sided actual gap loss certifies strict L.
        if Phi<=0: assert Dn-J>=2*dc+qB1+(J-Do)+s>0
        n+=1
print("PASS",n,"exact directional slack controls;",obstruct,"certified obstructions")
# Exact residual capacity threshold interval, arithmetic only.
T=Q(912,10000);Bminus=Q(437,10000);F=Q(4,100)
arho=Q(25,10000);qB=Q(1,10000);E=Q(7,10000)
need=T-Bminus-F-arho+qB-E/2
Mlo,Mhi=need-Q(3,100000),need+Q(2,100000)
assert need-Mhi<0<need-Mlo
print("first residual shortfall interval",need-Mhi,need-Mlo)
# Midpoint family: old price restricted-neutral, not globally attaining.
for M in (2,4,16,64,256):
    q=Q(1,16384);Do=q;Dn=(1-Q(1,M))*q;E=Do+Dn
    assert Do-E/2==q/(2*M)>0
print("PASS actual-price midpoint obstruction q/(2M)")
# Logic controls: positive L-G can coexist with global consistency.
L=Q(1,50);Z=Q(1,100);Uminus=Q(1,200);pressure=Q(1,1000)
assert L-Z>0 and Uminus+pressure<=L
# Different actual data violating global pressure, without forcing
# an improving unweighted trial.
L=Q(1,100);Uminus=Q(99,10000);pressure=Q(2,10000)
assert Uminus<=L<Uminus+pressure
print("PASS isolation vs actual recovered-root contradiction arithmetic")
