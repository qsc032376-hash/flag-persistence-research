"""Symmetric hole prices on the pentagon. Also verify the sharp repair example."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy
import sys
import csv

if not __debug__:
    raise RuntimeError("enable assertions")
HERE=Path(__file__).resolve().parent
rank=runpy.run_path(str(HERE.parent/"contacts/verify.py"))
levels=runpy.run_path(str(HERE.parents[1]/"e6-chain/levels/verify.py"))
base=levels["bound"](18000,191999,192000)
assert base==Q(".043275095520603902")
X=Q(".192")
B=rank["B"]
w=[Q(x,20) for x in [6,5,3,3,3]]
H=sum(t*w[i-1] for i,t in enumerate(w))
assert H==Q(".2025")


def price(g):
    assert 0<g<min(w)
    row=[w[i]/(w[i-1]+w[(i+1)%5]-g) for i in range(5)]
    p=[row[i]+row[(i+1)%5]+w[(i+2)%5]/(w[(i+1)%5]-g)
       +w[i-1]/(w[i]-g) for i in range(5)]
    z=max(sum(p)/2,*(p[i]+p[(i+2)%5] for i in range(5)))
    assert z>Q(1,2)
    return z


rows=[["cut_radius","kept","retained_upper","rank_intervals","rational_upper",
       "ceiling_1e12","strict_margin_vs_floor","window","rounding"]]
gs=[Q(k,1000) for k in (25,40,55,65,75,80,85,85,90,95,95,100)]
for eps in map(Q,(".0018",".00185",".0019",".002",".0021",".00213")):
    assert H-eps/2>X
    y=H+eps/2-X
    upper=base+y*y/2
    for j,g in enumerate(gs):
        length=y/len(gs)
        upper+=length*eps*(price(g)-Q(1,2))+rank["integral"](length*j,length*(j+1),g)
    assert upper<B
    print("radius",eps,"ceiling /1e12",rank["ceil12"](upper),"margin",B-upper)
    rows.append([str(u) for u in (eps,X,base,len(gs),upper,rank["ceil12"](upper),B-upper,0,0)])
path=HERE/"pentagon_radius.csv"
if sys.argv[1:]==["--write"]:
    with path.open("w") as fp:
        csv.writer(fp,lineterminator="\n").writerows(rows)
with path.open() as fp:
    assert list(csv.reader(fp))==rows

def repair(col):
    p,q=col.count(1),col.count(2)
    cut=sum({col[i],col[i-1]}=={1,2} for i in range(5))
    return Q(5+p*q-2*cut,25)


h=Q(1,5)
i=h-Q(2,5)**2
R=i*(h-i)
Z=2*h*Q(2,5)
cost=min(repair(c) for c in product(range(3),repeat=5))
assert cost==Q(3,25)==3*R/Z
for c in map(Q,("2.95","2.9","2.8","2.75")):
    print("repair coefficient",c,"fails by",cost-c*R/Z)
    assert cost>c*R/Z
