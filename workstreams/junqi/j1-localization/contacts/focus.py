"""Contact corollaries and three realizable, strictly interior E6 points."""
from fractions import Fraction as Q
from pathlib import Path
import csv
from collections import Counter
import json

if not __debug__:
    raise RuntimeError("enable assertions")

ROOT=Path(__file__).resolve().parents[2]
split=json.loads((ROOT/"effective-local-radius/curvature_certificate.json").read_text())
amin,amax=Q(".432584"),Q(".432585")
B,Bup=Q(".04372729422144104836"),Q(".04372729422144104837")
k=Q(".2116")
assert amin<Q(split["alpha_star"][0])<Q(split["alpha_star"][1])<amax
assert B<Q(split["B_star"][0])<Q(split["B_star"][1])<Bup
assert Q(split["split_bands"]["whole_smaller_side"]["sharp_quadratic_gap"][0])>k
assert k/(2*k+1)>Q(".148")
dmax=Q(".025")
c=1-dmax**2
a0,b0=Q(".21"),Q(".34")
assert c**4*k>a0 and c**4/2-4*(Q(1,12)-B)>b0
assert a0*b0/(b0+a0*(1+dmax)**2)>Q(".127")
print("edit coefficients direct .148, deletion up to D^2 .127")


def g(a):
    return a*(1-a)


def ceiling(x):
    return -(-x*10**12//1)


for e,target in [(Q(0),Q(".043713925")),(Q(".00008"),Q(".043726794"))]:
    c=1-e
    diff=g(amin)-Q(".24013")/c**2
    assert diff>0 and 1-2*Q(".42")==Q(".16")
    upper=Bup-c**4*k*diff**2/(2*k+Q(".16")**2)+(1-c**4)*(Q(1,12)-B)
    assert upper<target<B
    print("focus deletion",e,"upper",upper,"ceiling /1e12",ceiling(upper),"margin at target",B-target)


def matvec(mat,vec):
    return [sum(x*y for x,y in zip(row,vec)) for row in mat]


def sample(a,l,t,cell):
    b=1-a
    z,h=a*b,Q(".2401")
    r=(l,t,1-l-t)
    col=(t,Q(".04")-t,Q(".96"))
    d=1-h/z
    v=(d-Q(".85")*(1-l-r[2]*(1-t))-Q(".15")*t*Q(".04"))/(r[2]*(1-t))
    assert Q(".42")<=a<Q(".50") and 0<v<1 and min(r)>=0 and min(col)>0
    assert sum(r)==sum(col)==1
    w=[[1,1,1],[0,0,Q(".15")],[Q(".15"),1-v,1-v]]
    rows=matvec(w,col)
    cols=matvec(zip(*w),r)
    assert min(rows)<Q(".16") and min(cols)<Q(".16")
    assert z*sum(x*y for x,y in zip(rows,r))==z*sum(x*y for x,y in zip(cols,col))==h
    support=[[int(x>0) for x in row] for row in w]
    assert min(matvec(support,col)+matvec(zip(*support),r))==Q(".96")
    holes=t*Q(".04")
    assert Q(".02")<d-holes<Q(".05") and holes<Q(".114")*(d-holes)
    sigma=h-z*(b*sum(x*y*y for x,y in zip(r,rows))+a*sum(x*y*y for x,y in zip(col,cols)))
    i=0 if l else 2
    p=b*rows[i]
    assert p>max([a*x for x in cols]+[b*x for j,x in enumerate(rows) if j!=i and r[j]>0])
    off=z*sum((1-x)*y*m for x,y,m in zip(w[i],cols,col))
    canon=g(p)+off-h
    assert Q(".24007")<h<Q(".24013") and Q(".007576368")<sigma<Q(".007636368")
    x,y,j0,k0,d0,P,K=map(int,cell.split())
    assert j0==k0==P==K==0
    assert x<32*min(p,1-p)<x+1 and y<32*max(p,1-p)<y+1 and d0<64*canon<d0+1
    D=z-h
    upper=Bup-k*(a-amax)**2-D**2/2-Q(".9993")*D**3/(6*a*a)
    assert a>amax and upper<Q(".043713925")
    print("cell",cell,"a,l,t",a,l,t,"v",v)
    print("  sigma",sigma,"pivot",p,"canonical holes",canon)
    print("  support holes",holes,"inside",d-holes,"upper /1e12",ceiling(upper))


inputs=[(".464",".01",".004248"),(".490","0",".010894"),(".461","0",".002951")]
chart=(ROOT/"e6-final/focused.chart.txt").read_text().splitlines()[1:]
assert len(chart)==len(inputs)
for triple,cell in zip(inputs,chart):
    sample(*map(Q,triple),cell)
with (ROOT/"e6-chain/ledger.csv").open() as fp:
    ledger=list(csv.DictReader(fp))
assert len(ledger)==79
for name,count in [("focused",3),("global",76)]:
    rows=[r for r in ledger if r["chart"]==name]
    assert [int(r["id"]) for r in rows]==list(range(1,count+1))
    if name=="global":
        assert min(Q(r["sigma"].split(",")[0][1:]) for r in rows)==Q(1,10**3704)
        assert Counter(r["status"] for r in rows)=={"OPEN":52,"STRICT":15,"STRUCTURAL":9}
    else:
        assert [r["indices"] for r in rows]==chart and all(r["status"]=="OPEN" for r in rows)
    print("unchanged",name,"open IDs",*(r["id"] for r in rows if r["status"]=="OPEN"))
