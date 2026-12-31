"""A continuous all-order certificate for canonical E6 global ID 5."""
import csv
import sys
from collections import Counter
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import hashlib
import io

if not __debug__:
    raise RuntimeError("assertions required")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"round-4"))
from focused_history import bound

B=Q('.04372729422144104836')
C=Q('.044978')
S=Q(1,128)
T=[Q(i,1000) for i in [205,215,195,225,235,250,275,300]]
GOAL=Q('.043727')
M=10**12


def cell(p,P,h,H,lo,hi,table):
    # Capital letters are upper endpoints here. X is the crossing edge mass.
    z0,z1=P*(1-P),p*(1-p)
    c=1-p
    H=min(H,z1-p*lo)
    hi=min(hi,(z1-h)/p)
    if h>H or lo>hi:
        return "chart",0
    i=max(0,h+lo-z1)
    I=min(H+hi-z0,hi*c)
    if i>I or 4*i>c*c:
        return "Mantel",0
    x,X=z0-hi,z1-lo
    assert x>0
    r=(c+Q(isqrt(int(M*M*(c*c-4*i)))+1,M))/2
    assert p>r
    L=H*(H-z0)+P*S
    if L<0:
        return "weighted",0
    # c_actual-r_actual >= i/r by product of roots.
    u=min(S-i*x/r,L/(p-r))
    if u<0:
        return "incidence",0
    j=P*P*X/2-max(0,p*(x-I)-u)**2/(3*X)
    best=C
    for t in T:
        w=1-t
        dl=(h-t*X)/(1-p*t)**2
        du=(H-t*x)/(1-P*t)**2
        A=C
        if Q(223,1000)<=dl and du<=Q(229,1000):
            idx=max(0,-(-(du*10**6-223000)//200)-1)
            A=table[idx]
        price=A*(1-t*p)**4/w**2+t*(j-h*i/w-t*i*i/(2*w*w))
        best=min(best,price)
        if price<GOAL:
            return "price",price,t,A
    return None,best


def check(table):
    assert len(table)==30 and table==sorted(table) and max(table)<C
    start=(Q(5,8),Q(11,16),Q(1,5),Q(7,32),Q(1,32),Q(1,16))
    todo=[(start,0)]
    receipts=Counter()
    peak=depth=0
    digest=hashlib.sha256()
    fp=io.StringIO()
    writer=csv.writer(fp,lineterminator="\n")
    writer.writerow("p_low p_high h_low h_high D_low D_high reason t density_price score_upper window_extra rounding_extra".split())
    while todo:
        (p,P,h,H,l,u),k=todo.pop()
        kind,value,*params=cell(p,P,h,H,l,u,table)
        if kind:
            writer.writerow([p,P,h,H,l,u,kind,*(params if params else ["",""]),value if params else "",0,0])
            receipts[kind]+=1
            peak=max(peak,value)
            depth=max(depth,k)
            digest.update(repr((p,P,h,H,l,u,kind,value)).encode())
            continue
        assert k<60, (p,P,h,H,l,u,value)
        side=max(range(3),key=lambda j:[P-p,4*(H-h),u-l][j])
        left=[p,P,h,H,l,u]
        right=left.copy()
        left[2*side+1]=right[2*side]=(left[2*side]+left[2*side+1])/2
        todo.extend([(left,k+1),(right,k+1)])
    print("leaves",sum(receipts.values()),"depth",depth,sorted(receipts.items()),digest.hexdigest())
    print("peak price ceiling x 1e12",-(-peak*M//1),"uniform margin floor x 1e12",int((B-GOAL)*M))
    assert peak<GOAL<B
    dest=HERE/'certificates'/'row5_leaves.csv'
    if sys.argv[1:]==["--write"]:
        dest.write_bytes(fp.getvalue().encode())
    assert dest.read_bytes()==fp.getvalue().encode()


def main():
    path=HERE.parents[1]/'e6-chain'/'ledger.csv'
    r,=[r for r in csv.DictReader(path.read_text().splitlines())
        if r['chart']=='global' and r['id']=='5']
    assert r['status']=='OPEN' and r['indices']=='5 10 6 0 1 0 0'
    assert [r[s] for s in ('x','y','h','sigma','D')]==[
        '[5/16,3/8]','[5/8,11/16]','[3/16,7/32]','[1e-3704,1/128]','[1/32,1/16]']
    check([bound(24000,t,t+200) for t in range(223000,229000,200)])


if __name__=='__main__':
    main()
