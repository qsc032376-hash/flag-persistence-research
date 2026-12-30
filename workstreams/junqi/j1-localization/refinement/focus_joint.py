"""Recheck closed Focus strips, their embedded boxes and both ledgers."""
import csv
import sys
from pathlib import Path
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("enable assertions")
here=Path(__file__).resolve().parent
old=here.parents[1]/"e6-chain"/"ledger.csv"
with old.open() as f:
    rows=[r for r in csv.DictReader(f) if r["chart"]=="focused"]
assert len(rows)==3
indices=(here.parents[1]/"e6-final"/"focused.chart.txt").read_text().splitlines()
assert indices==["x y h sigma D P kappa"]+[r["indices"] for r in rows]


def check(name, table):
    path=here/name
    if sys.argv[1:]==["--write"]:
        with path.open("w") as out:
            csv.writer(out,lineterminator="\n").writerows(table)
    with path.open() as inp:
        assert list(csv.reader(inp))==table


def seg(pair):
    return "["+str(pair[0])+","+str(pair[1])+"]"


def g(x):
    return x*(1-x)


L,U,d,e=map(Q,(".24007",".24013",".007576368",".007636368"))
B0,B1=map(Q,(".04372729422144104836",".04372729422144104837"))
a,A=Q(".432584"),Q(".432585")
r0=Q(".924315963")
assert 2*L>Q(15,32) and Q(25,121)<L
assert r0*r0<(L-Q(2,11))/(Q(1,4)-Q(2,11))
V0,V1=U-4*U*U-e,L-4*L*L-d
assert (V0,V1)==(Q(".0018439644"),Q(".0019592124"))
assert L>Q(".24") and U<g(a) and U*(g(A)-L)/g(A)<d
assert (1-d/U)**2<4*L
c=g(a)-U+2*(1-2*A)*L-Q(".0262035")
assert c>0 and c*c>4*g(A)*V1
assert U+g(A)-a*(1-e/L)<Q(".0667613")
assert d>Q(".25")*Q(".0667613")**2
print("all rows  .0262035 < edit < .0667613, core > .924315963, V",V0,V1)
# Row 1, normalized variance gate with all original edges allowed.
lo,hi=Q(".5448"),Q(".5457")
d0,k,price=Q(".0078"),Q(".032"),Q(".0000006")
E=Q(".00068")
assert price< E*((1-hi)*(Q(".0998")-k))**2
assert Q(".0998")/(1-E/(1-hi))<Q(".1")
m=Q(".4539")
assert (1-hi-E)/(1-E)>m>Q(".44")>A
assert d0>hi*E
u=(1-E)**4*(B1-Q(".2116")*(m-A)**2)+(1-(1-E)**4)/12-(d0-hi*E)**2/2
assert u<Q(".043712")<B0-Q(".000015")
print("row 1 raw upper",u)
# Closed box under the row 1 gate
l,r=Q(".54519995"),Q(".54520005")
H0,H1=Q(".24009999"),Q(".24010001")
D0,D1=Q(".00785699"),Q(".00785701")
s0,s1=Q(".00760786"),Q(".00760790")
assert Q(17,32)<lo<l<r<hi<Q(9,16)
assert d0<D0<D1<Q(1,64) and D1/g(r)<k
assert L<H0<H1<U and d<s0<s1<e
assert H1+2*D1-g(r)-s0-D0**2/g(l)<price
# Row 1 realized witness
b,p,h,j,v=map(Q,(".5452001",".5452",".2401",".000001",".0000004"))
w=(h-j*p)/((1-b-j-v)*b)
y=(1-b-j-v)*w
assert 0<w<1 and 0<p<b and 0<y<y+j<p and 0<b*w<p
I=(b-p)*y
D=g(p)-h+I
sig=h-(j*p*p+(1-b-j-v)*(b*w)**2+p*(y+j)**2+(b-p)*y*y)
assert l<p<r and H0<h<H1 and D0<D<D1 and s0<sig<s1
assert 0<D+I-sig-D*D/g(p)<price
print("row 1 witness D",D,"I",I,"sigma",sig)
# Rows 2,3. Delta increases in p and sigma, decreases in h here.
l2,r2=Q(".4841599"),Q(".4841601")
h2,h3=Q(".2400999"),Q(".2401001")
s2,s3=Q(".007606168"),Q(".007606568")
assert Q(15,32)<l2<r2<Q(1,2) and L<h2<h3<U and d<s2<s3<e
assert (2*r2-1)*h2+s3<Q(".000048")
assert Q(".043708")<B0-Q(".000019")
# Named regions are exact predicates in FOCUS_JOINT, complements retain prior bounds.
keys="id indices x y h sigma D P kappa".split()
sub=[keys+["predicate","p_box","h_box","sigma_box","D_box","upper","window","rounding","signed_margin","status"]]
matrix=[["row","method","status","evidence_or_obstacle"]]
for i,row in enumerate(rows,1):
    x=14 if i==1 else 15
    z=int(i==3)
    ds=seg((Q(z,64),Q(z+1,64)))
    assert [row[t] for t in keys]==[str(i),f"{x} {31-x} 0 0 {z} 0 0",
        seg((Q(x,32),Q(x+1,32))),seg((Q(31-x,32),Q(32-x,32))),
        seg((L,U)),seg((d,e)),ds,"[0,0]","[0,0]"]
    assert row["status"]=="OPEN" and Q(row["total_upper"])==Q(".044946420793777187")
    gate="G1" if i==1 else "G23"
    upper=Q(".043712" if i==1 else ".043708")
    box=([seg((l,r)),seg((H0,H1)),seg((s0,s1)),seg((D0,D1))] if i==1
         else [seg((l2,r2)),seg((h2,h3)),seg((s2,s3)),ds])
    for key,rect,cap in [(gate,["*"]*4,upper),("nested_box",box,upper),
                        ("outside_"+gate+"_and_projection",["*"]*4,Q(row["total_upper"]))]:
        sub.append([row[t] for t in keys]+[key]+rect+
                   [str(cap),"0","0",str(B0-cap),"EXCLUDED" if cap<B0 else "OPEN"])
    if i<3:
        cap=Q(".043724")
        sub.append([row[t] for t in keys]+["R<=2e-8"]+["*"]*4+
                   [str(cap),"0","0",str(B0-cap),"EXCLUDED"])
    else:
        sub.append([row[t] for t in keys]+["R<=1e-5"]+["*"]*4+
                   ["NA","0","0","NA","IMPOSSIBLE"])
    for method,status,reason in [
        ("Moment exclusion","PARTIAL",gate+" in FOCUS_JOINT.md"),
        ("Degree caps","PARTIAL","retained slice only in "+gate),
        ("Contact accounting","PARTIAL","asymmetric_caps.md on the extracted cut"),
        ("Core retention","PARTIAL","FOCUS_JOINT.md gives size only beyond "+gate),
        ("Pivot repair","UNKNOWN","continuation/REPAIR.md needs R/Z not in the chart"),
        ("Transport estimate","NOT_APPLICABLE","continuation/TRANSPORT.md would force h below .24007"),
        ("Density exclusion","FAILED","h interval inside (.1997,.24925)"),
        ("First-death capacity","UNKNOWN","contacts/RANK.md needs strong-pair tails")]:
        matrix.append([str(i),method,status,reason])
assert Q(".21")*Q(".58")*(Q(".82")+Q(".86"))+Q(1,1000)<L
assert 2*Q(".21")*Q(1,10**7)<Q(".001")**2
check("focus_subregions.csv",sub)
check("focus_obstacle_matrix.csv",matrix)
print("3 closed strips, 3 nested witness boxes, 3 projection tests, 3 open complements, 24 method entries")
print("minimum certified strip margin",B0-Q(".043724"))
