"""Rational bounds on continuously weighted X,C,Y,U, with and without delay of X*Y."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"global-structural-theory"))
sys.path.insert(0,str(HERE.parent/"exceptional-vertex-rigidity"))
from weighted_templates import Model,block_lower,rational_weights
from exception_hierarchy import discrete

EDGES={(0,3),(1,3),(1,2)}


def fill_grid(weights,m):
    s,c,e,u=weights
    a,b=s+c,e+u
    h=a*b-s*e
    def L(x,y):
        return (a-x)*(b-y)-max(0,s-x)*max(0,e-y)
    xs=[a*i/m for i in range(m+1)]
    ys=[b*j/m for j in range(m+1)]
    ll=[[L(x,y) for y in ys] for x in xs]
    def envelope(upper):
        row=[F(0)]*(m+1)
        for i,x in enumerate(xs):
            for j,y in enumerate(ys):
                moves=[]
                if i:
                    live=ll[i-1][max(0,j-1)] if upper else ll[i][j]
                    moves.append(row[j]+(x*x-xs[i-1]**2)*live/2)
                if j:
                    live=ll[max(0,i-1)][j-1] if upper else ll[i][j]
                    moves.append(row[j-1]+(y*y-ys[j-1]**2)*live/2)
                if moves: row[j]=max(moves)
        return h*h/2+h*s*e+row[-1]
    lo,hi=envelope(False),envelope(True)
    err=a*b*(a*a+b*b)/m
    assert 0<=hi-lo<=err
    return lo,hi,err


def certify(case):
    al,ar=map(F,case["a"]); sl,sr=map(F,case["s"]); el,er=map(F,case["e"])
    if not (0<=al<=ar<=1 and 0<=sl<=sr<=al and 0<=el<=er<=1-ar):
        raise ValueError("require a box in 0<=s<=a, 0<=e<=1-a")
    low=[sl,al-sr,el,1-ar-er]
    high=[sr,ar-sl,er,1-al-el]
    slots=case["slots"]
    c=list(map(F,[1,0,0,0,0]))
    ds=[discrete(["C"]*4,EDGES,slots,w,c,20) for w in (low,high)]
    arbitrary_upper=F(ds[1]["support"])+F(ds[1]["collision"][0])
    m=case["grid"]
    if type(m)!=int or m<1: raise ValueError("grid must be a positive integer")
    front_lower,_,_=fill_grid(low,m)
    _,front_upper,err=fill_grid(high,m)
    # Zero coordinates may be retained as ghosts. Postponing their suffix edges preserves
    # every credited positive edge pair. A whole-block order remains a feasible lower witness.
    block_order=[]
    blocked=F(0)
    if sum(low):
        active=[i for i,v in enumerate(low) if v]
        ix={v:i for i,v in enumerate(active)}
        ed={(ix[a],ix[b]) for a,b in EDGES if a in ix and b in ix}
        v,order,_=block_lower(Model(rational_weights([low[i] for i in active]),ed),12)
        block_order=[[active[a],active[b]] for a,b in order]
        blocked=v*sum(low)**4
    guaranteed=max(F(ds[0]["support"]),blocked,front_lower)
    assert guaranteed<=arbitrary_upper
    return {"corner_masses":[list(map(str,w)) for w in (low,high)],"disjoint_corners":ds,
            "arbitrary_lower":str(guaranteed),"arbitrary_upper":str(arbitrary_upper),
            "block_lower":str(blocked),"block_order":block_order,"fill_lower":str(front_lower),
            "fill_upper":str(front_upper),"upper_corner_fill_grid_width_bound":str(err),
            "strict_arbitrary_gain_over_fill_at_least":str(max(0,guaranteed-front_upper))}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input",type=Path)
    ap.add_argument("--check",type=Path)
    args=ap.parse_args()
    res={case["name"]:certify(case) for case in json.loads(args.input.read_text())}
    data=json.dumps(res,indent=2,sort_keys=True)+"\n"
    if args.check:
        assert args.check.read_text()==data
        for n,c in res.items():
            print(n,"certified advantage >=",c["strict_arbitrary_gain_over_fill_at_least"])
    else: print(data,end="")


if __name__=="__main__":
    if not __debug__: raise SystemExit("run without -O")
    main()
