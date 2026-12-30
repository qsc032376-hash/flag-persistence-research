"""H13 scalar inequalities. L03 explicit counterstates for the unchanged proof."""
from fractions import Fraction as Q
from pathlib import Path
import csv
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

A,B,K,k=map(Q,(".42",".58",".05",".0499"))
ratio=Q(5,2)
d=K/4
e=ratio*d*d
assert e<Q(".0004") and k/(1-e/A)<K and Q(".421")-e>A
slope=Q(27,1024)
assert Q(9,16)*(Q(".432585")-A)<slope
lo=Q(".0427")
assert Q(1051,24576)>lo and Q(".04372729")-slope*(Q(".432585")-A)>lo
cost=4*(Q(1,12)-lo)+slope*B
assert cost<Q(".18")
t=1-B*ratio*d
assert t**2/2-ratio*Q(".18")>Q(".03")
assert 2*t**3/3>Q(".6")
print("deletion price",cost,"fraction of original D left",t)
print("quadratic lower",t**2/2-ratio*Q(".18"),"cubic lower",2*t**3/3)
for cap in map(Q,(".01",".02",".03",".04",".045")):
    print("mean cap",cap,"allowed centered ratio >=",ratio*A*A*(k-cap)**2)
# A genuine imbalanced cut example with rare zero rows, binary graphon.
a=Q(".45")
b=1-a
u=Q("1e-9")
delta=Q(".02")
mean=u+(1-u)*delta
D=a*b*mean
excess=a*b*b*u*(1-u)*(1-delta)**2
assert A<a and mean<k and excess<ratio*a*a*(k-mean)**2*D**2
print("nonuniform example, hole D, centered mass",D,excess)
# Wrong balanced cut of a balanced biclique.
assert (Q(1,4)**2)/(Q(1,8)**2)==4
print("wrong cut, moment ratio 4, strict same-cut penalty impossible")

x=Q(".15")
rows=[["relative_cap","x","strong_w","weak_v","surplus_t","v_minus_2t",
       "live_minus_2Kt","unchanged_step","test","new_sufficient_aspect"]]
for cap in map(Q,(".05",".055",".06",".07",".08",".09",".10")):
    w=cap
    v=(x*x-w*w)/(2*w)
    t=w+v-x
    assert 0<t and w+v<1 and w*w+2*w*v==x*x
    assert (v==2*t if cap==K else v>2*t)
    rows.append(list(map(str,[cap,x,w,v,t,v-2*t,cap*(v-2*t)]))+
                ["CONTACT section 2 after (5)","EQUALITY" if cap==K else "FAILED",
                 "[.42,.50]"])
    print("original proof at x=.15",cap,"v-2t",v-2*t)
path=Path(__file__).with_name("contact_cap_scan.csv")
if sys.argv[1:]==["--write"]:
    with path.open("w") as out:
        csv.writer(out,lineterminator="\n").writerows(rows)
with path.open() as inp:
    assert list(csv.reader(inp))==rows

# Both simultaneous generalizations using the new directional grid.
for lo,cap,gate in [(".421",".09",".08965"),(".421",".10",".0996")]:
    a,K,k=map(Q,(lo,cap,gate))
    d=K/4
    e=ratio*d*d
    assert k/(1-e/a)<K and a-B*e/(1-e)>a-Q(".001")
    t=1-B*ratio*d
    assert t*t/2-Q(".18")*ratio>Q(".014") and 2*t**3/3>Q(".59")
    print("broader test",a,K,k,"excess allowance at .04",ratio*a*a*(k-Q(".04"))**2)
