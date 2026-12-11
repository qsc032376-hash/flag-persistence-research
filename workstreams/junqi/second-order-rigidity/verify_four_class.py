"""Replay weighted disjoint certificates, reverse fill-grid bounds, and the skew-box schedule."""
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"exceptional-vertex-rigidity"))
from verify_exception_hierarchy import corner


def backward(weights,m,upper):
    s,c,e,v=weights
    a,b=s+c,e+v
    h=a*b-s*e
    # Integer radii in common mass units permit a different, backwards calculation.
    from math import lcm
    z=lcm(*(w.denominator for w in weights))
    A,B,S,E=[int(z*w) for w in (a,b,s,e)]
    def live(i,j):
        return (A*(m-i)*B*(m-j)-max(0,S*m-A*i)*max(0,E*m-B*j))
    row=[0]*(m+1)
    for i in range(m,-1,-1):
        for j in range(m,-1,-1):
            val=[]
            if i<m:
                v=live(i,max(0,j-1)) if upper else live(i+1,j)
                val.append(row[j]+(2*i+1)*A*A*v)
            if j<m:
                v=live(max(0,i-1),j) if upper else live(i,j+1)
                val.append(row[j+1]+(2*j+1)*B*B*v)
            row[j]=max(val,default=0)
    return h*h/2+h*s*e+Q(row[0],2*(m*z)**4)


def main():
    cases=json.loads((HERE/"four_class_boxes.json").read_text())
    data=json.loads((HERE/"four_class_certificates.json").read_text())
    for case in cases:
        row=data[case["name"]]
        lo,hi=[list(map(Q,w)) for w in row["corner_masses"]]
        for w,rec in zip((lo,hi),row["disjoint_corners"],strict=True):
            corner(dict(slots=case["slots"],groups=["C"]*4,direction=[1,0,0,0,0],
                        edges=[(0,3),(1,3),(1,2)]),w,rec)
        assert backward(lo,case["grid"],False)==Q(row["fill_lower"])
        assert backward(hi,case["grid"],True)==Q(row["fill_upper"])
        print(case["name"],"checked both slot DPs and both directed fill envelopes")
    r=data["skew-strict-delay"]
    s,c,e,v=map(Q,r["corner_masses"][0])
    a=s+c;h=a*v+c*e
    attainable=h*h/2 + a*v*e*e/2+c*e**3/6+e*v**2*(s+c/2)+s*v*c*c/2+s*v**3/6
    assert attainable==Q(r["block_lower"])
    margin=attainable-Q(r["fill_upper"])
    assert margin==Q(r["strict_arbitrary_gain_over_fill_at_least"]) and margin>Q("0.0007663")
    assert Q(r["arbitrary_upper"])<Q("0.03247")
    print("Closed skew-box attainable advantage exceeds 0.0007663. Arbitrary upper below 0.03247.")


if __name__=="__main__":
    if not __debug__: raise SystemExit("run without -O")
    main()
