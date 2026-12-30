"""L01 and H12. Verify all fixed slabs and the discrete changing-threshold rule."""
import csv
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import runpy
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

HERE=Path(__file__).resolve().parent
H=Q(".1997")
HIGH=Q(4,11)
LOW=Q(10,29)
B=Q(".04372729422144104836")
fixed=(HIGH,Q(".365"),Q(".37"),Q(".375"),Q(".38"))


def floorroot(x):
    return isqrt(x*10**18//1)


def templates():
    for k in range(2,10):
        n=3*k-1
        def edge(i,j,k=k):
            return k<=(i-j)%(3*k-1)<=2*k-1
        for i in range(n):
            for j in range(n):
                assert sum(edge(j,v) for v in (i-k,i,i+k))==1+(i==j)
                if i*j and edge(i,j):
                    def t(u):
                        return u-1-int(u>k-1)-int(u>2*k-1)
                    assert 0<=t(i)<3*(k-1)-1 and edge(t(i),t(j),k-1)
    print("PASS Jin targets 2..9, all missing-class folds up to rotation")


def uniform(m):
    # Reuse the independent score evaluator at the fixed thresholds.
    old=runpy.run_path(str(HERE.parent/"contacts/verify.py"))
    C=1-4*m+5*m*m
    assert HIGH<=m<=Q(".38")
    assert (3*m-1)*Q(".84")>=Q(".075")
    assert (2-5*m)>0 and C-Q(".194")<Q(".013")
    assert m/2+(C-m/2)*Q(".84")**2<H<C and H>m/2
    assert Q(23,121)<H
    # The inherited check of m<.143*3 covers this whole interval.
    xs=(0,1,2,3,4)
    gs=(30,50,60,70,75)
    def top(r):
        return m/2+(C-m/2)*r*r
    pending=[(Q(".84"),Q(1),Q(0),C-H,0)]
    peak=0
    scored=density=0
    while pending:
        a,b,l,u,depth=pending.pop()
        y=top(b)-l-Q(".194")
        if y<H-Q(".194"):
            density+=1
            continue
        v=Q(".0434")+y*y/2
        for i,g in zip(xs,gs):
            p=Q(i,1000)
            q=Q(i+1,1000) if i<4 else y
            gamma=Q(g,1000)
            v+=old["integral"](p,q,gamma)+(q-p)*old["mixed"](m,gamma,a,b,u)
        if v<=Q(".043726"):
            peak=max(peak,v)
            scored+=1
            continue
        assert depth<45
        if b-a>=12*(u-l):
            c=(a+b)/2
            pending.extend(((a,c,l,u,depth+1),(c,b,l,u,depth+1)))
        else:
            c=(l+u)/2
            pending.extend(((a,b,l,c,depth+1),(a,b,c,u,depth+1)))
    bound=(H-m/2)/(Q(1,4)-m/2)
    assert scored and peak<=Q(".043726")<B
    return [str(x) for x in (m,bound,floorroot(bound),density,scored,old["ceil12"](peak))]


def staged():
    # 1/10000 size slabs; 1/100000 degree lattice plus 10/29.
    debt=Q(0)
    count=0
    prev=HIGH
    N=10000
    scale=10**5
    strict=None
    for i in range(N,0,-1):
        r=Q(i,N)
        budget=(H-debt)/(r*r)
        if budget>Q(1,4):
            break
        if budget<=1-4*HIGH+5*HIGH**2:
            m=HIGH
        else:
            # Smallest available m with 1/5+5(2/5-m)^2 < budget.
            t=(budget-Q(1,5))*scale**2/5
            j=isqrt((t.numerator-1)//t.denominator)
            m=max(LOW,min(HIGH,Q(2,5)-Q(j,scale)))
        assert LOW<=m<=prev
        prev=m
        if m<HIGH:
            excess=H-debt-r*r*(1-4*m+5*m*m)
            assert excess>0
            strict=min(strict or excess,excess)
            if count==0:
                print("first lowered threshold, upper r",m,r)
            count+=1
        if m==LOW:
            break
        debt+=m*(r*r-Q((i-1)**2,N*N))/2
    assert m==LOW and r>Q(".7")
    rho=(H-debt-m*r*r/2)/(Q(1,4)-m/2)
    print("final constant starts at",r,"prior debt",debt)
    print("lowered slabs through first 10/29",count,"least strict slack",strict)
    print("retained mass squared",rho,"floor /1e9",floorroot(rho))
    assert r==Q(".7462") and debt==Q(17568412407993,220000000000000)
    assert r*r>rho==Q(152106156168203,495000000000000)>Q(".55433")**2
    for h in (Q(".24007"),Q(".24013")):
        rho=(h-HIGH/2)/(Q(1,4)-HIGH/2)
        print("focus h",h,"retained square",rho,"floor /1e9",floorroot(rho))
    print("PASS staged retention > .55433")


if __name__=="__main__":
    templates()
    table=[["threshold","liminf_square_lower","mass_floor_1e9","density_leaves",
            "score_leaves","high_density_upper_ceil_1e12"]]+[uniform(m) for m in fixed]
    for row in table:
        print(*row)
    file=HERE/"threshold_sensitivity.csv"
    if sys.argv[1:]==["--write"]:
        with file.open("w") as out:
            csv.writer(out,lineterminator="\n").writerows(table)
    with file.open() as inp:
        assert list(csv.reader(inp))==table
    staged()
