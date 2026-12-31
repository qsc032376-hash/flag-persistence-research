"""H37 directional stop comparison, interval cells and twelve applications."""
from fractions import Fraction as Q
from tempfile import TemporaryDirectory
from pathlib import Path
from math import ceil
from itertools import product
import subprocess
from focus7 import grid, profile, HERE, BLO, UNIT
from attachment5 import retreat, prove_cells, up

if not __debug__:
    raise RuntimeError("assertions required")

a,k,l,m,M=map(Q,(".493",".40",".04",".025",".027"))
b=1-a
z=a*b
args=(400,100,160,16,4930,5000,250,270)
assert tuple(Q(i,args[0]) for i in args[2:4])==(k,l)
assert tuple(Q(i,10000) for i in args[4:])==(a,Q(".5"),m,M)
with TemporaryDirectory() as work:
    engine=Path(work)/"grid"
    subprocess.run(["g++","-std=c++17","-O3",str(HERE/"focus7_grid.cpp"),"-o",str(engine)],check=True)
    with subprocess.Popen([str(engine)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as sp:
        try:
            psi=grid(sp,args)
        finally:
            sp.stdin.close()
        assert sp.wait()==0
U=Q(ceil(UNIT*(profile(4930)-(z*m)**2/2+max(z*psi,psi/4))),UNIT)
print("psi",psi,"retained",up(U))
T=(1-a/2)/4-z*m/2
print("T",T)
assert M<l<k
for r, degree, fee, domains in [
    (k, ".20", ".0305", [(".013", "0")]),
    (l, ".225", ".003", [(".023", ".02"), (".027","0")])]:
    d,target=Q(degree),Q(fee)
    def f(x,u,y,v):
        L=(1-x)*(1-y)+k*retreat(x,u,l)+l*retreat(y,v,k)
        return d*(M/4+(u*u/4+b*b*v*v)/2)-a*a*max(0,1-r-L)**2/4
    f.__name__=f"stop {r} d {d}"
    prove_cells(f,target)
    for E,B in domains:
        e,c=Q(E),1-Q(E)
        W=T+target+Q(B)*(Q(".5")-z*(1-M))
        assert 4*U<W<Q(1,3)
        upper=c**4*U+e*c**3*W+(1-c**4-4*e*c**3)/12
        assert Q(up(upper))<BLO
        print("e",E,"remaining degree",B,"one-root",W,"ceiling",up(upper),"gap >", BLO-Q(up(upper)))

# Exact inputs for the third row of the Focus 2 witness table.
for p,bit in product((Q(".4999"),Q(".5001")),(0,1)):
    col=p+bit*Q(".0002")
    row=1-col
    e,d,t,u,w,q,h=map(Q,(".0115",".192",".002",".311",".065",".4405",".2401"))
    fmin=h/col+t*(1-q/col)-t*(col-q)/w
    aspect=(row-e)/(1-e)
    mean=1-(h-e*d)/((row-e)*col)
    rowcap=1-u/col
    colcap=1-(fmin-e*d/col)/(row-e)
    assert a<aspect<Q(".5") and m<mean<M and rowcap<k and colcap<l
    assert e<Q(".013") and d/(1-e)<Q(".20")
    print("selective",p,bit,aspect,mean,rowcap,colcap)
print("PASS targeted deletion")
