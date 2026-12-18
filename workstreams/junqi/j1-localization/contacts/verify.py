"""Independent fixed-tape replay. No call to the core subdivision generator."""
import csv
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import runpy

if not __debug__:
    raise RuntimeError("enable assertions")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CUT, X, U = map(Q, (".1997", ".194", ".0434"))
LOW, B = Q(".043725083654649687"), Q(".04372729422144104836")
M4, M3 = Q(4,11), Q(3,8)


def ceil12(x):
    return -(-x*10**12//1)


def inputs():
    old = runpy.run_path(str(ROOT/"e6-chain/levels/verify.py"))
    pts = [190000,193000,195000,197000,198500,199000,199300,199390,199500,199600,199700]
    with redirect_stdout(StringIO()):
        low = max(old["bound"](24000 if a>=198500 else 12000,a,b)
                  for a,b in zip(pts,pts[1:]))
        base = old["bound"](14000,193999,194000)
    assert low==LOW<B and base==Q(".043399378833354607")<U
    assert Q(1,48)+Q(22,7*128)-Q(".06")**2/2<LOW
    print("density ceilings", low, base, "low margin", B-low)


def images():
    # Derive the relabelled template and test all eight omitted vertices.
    for n in (8,5):
        edges = {(i,j) for i,j in product(range(n), repeat=2)
                 if (3*(j-i))%8 in (3,4,5)} if n==8 else {
                     (i,j) for i,j in product(range(5),repeat=2) if (j-i)%5 in (1,4)}
        for i,j in product(range(n),repeat=2):
            assert sum(((i+d)%n,j) in edges for d in (-1,0,1))==1+(i==j)
        if n==8:
            for omit in range(8):
                color = {(omit+j)%8:j%5 for j in range(1,8)}
                for i,j in edges:
                    if omit not in (i,j):
                        assert (color[i]-color[j])%5 in (1,4)
    assert (M4+Q(2,11)*(3-8*M4))/2==Q(23,121)<CUT
    print("PASS template identities and all rotations")


def integral(a,b,g):
    """Integrate each polynomial separately on the intersection."""
    v = g*g
    assert 0<=a<=b and g>0
    result = 0
    for lo,hi,c0,c1,c2 in [
        (0,4*v/5,0,0,1/(2*v)), (4*v/5,v,-2*v,3,0), (v,b,0,-1,2/v)
    ]:
        x,y = max(a,lo),min(b,hi)
        if x<y:
            result += (y-x)*(c0+c1*(x+y)/2+c2*(x*x+x*y+y*y)/3)
    return result


def mixed(m,g,a,b,d):
    e,lam,f = 1-a,Q(3,80),Q(83,100)
    assert a>=Q(".84") and m>(m+Q(1,2))*e
    mass = max(Q(0),(1-b)*(m*(1+b)/2-(1-b)/4)-d)
    offset = g/(m+g/b)
    denom = m*(1-f*(1-b))-g/(m+g/a)
    assert a*(3*m-1)>=g>0 and denom>=m*(1-f*e)-offset>0
    assert m*(1-f*e)>Q(".315") and offset<Q(".172") and m<Q(".143")*3
    slope = min((m*a+g)/((2-5*m)*b+lam),(m*a+g)/(g+2*lam),
                max(0,m*a-d/lam)/denom)
    direct = (a*(m*mass-g*e)+g*mass)/(m-g)
    clipped = slope*max(0,mass-e*(offset+m*f*f*e/2))
    both = max(0,mass**2/b-g*e**2)/(2*m-2*g)
    return max(0,(1-m)*e*(1+a)/2+d-max(direct,clipped)-both)


def core(m,rows,target,counts):
    H = (m+(1-2*m)*(2-5*m))/2
    def top(r):
        return (1-r*r)*m/2+H*r*r
    left = Q(21,25)
    assert top(left)<CUT<H and m/2<CUT and H-X<Q(".013")
    assert 2*Q(".013")+(m/2+Q(1,1000))/2+Q(1,8000)<1
    assert 3*m<2
    pts = sorted({x for a,b,_,_,_ in rows for x in (a,b)})
    assert pts[0]==left and pts[-1]==1
    # Every vertical slab has a contiguous exact tiling. All faces are closed.
    for l,r in zip(pts,pts[1:]):
        here=0
        for bottom,end in sorted((u,v) for a,b,u,v,_ in rows if a<=l and b>=r):
            assert here==bottom<end
            here=end
        assert here==H-CUT
    scores=[]
    for a,b,l,u,value in rows:
        assert left<=a<b<=1 and 0<=l<u<=H-CUT
        h=top(b)-l
        if value=="density":
            assert h<CUT
            continue
        assert h>=CUT
        y=h-X
        cuts=[Q(i,1000) for i in range(5)]+[y]
        score=U+y*y/2
        for i,j in enumerate([30,50,60,70,75]):
            g=Q(j,1000)
            p,q=cuts[i:i+2]
            score+=integral(p,q,g)+(q-p)*mixed(m,g,a,b,u)
        assert score==Q(value)<=target<B
        scores.append(score)
    assert (len(rows)-len(scores),len(scores))==counts
    prop=(CUT-m/2)/(Q(1,4)-m/2)
    exact,claim = (Q(1967,7500),Q(".512")) if m==M4 else (Q(122,625),Q(".441"))
    assert prop==exact>claim**2
    print("core",m,"density,score",*counts,"max /1e12",ceil12(max(scores)),
          "margin at target",B-target,"retained square",prop)


def ball():
    w=[Q(t,20) for t in (6,5,3,3,3)]
    d=[w[i-1]+w[(i+1)%5] for i in range(5)]
    h=sum(x*y for x,y in zip(w,d))/2
    assert h==Q(".2025") and min(w+d)==Q(".15")
    static = runpy.run_path(str(ROOT/"e6-final/envelope/verify.py"))
    x=Q(".17")
    base=Q(static["density"](x,Q("1.35")),10**18)
    assert base==Q(".041826775817387145")
    exact=base+(h-x)**2/2+integral(0,h-x,Q(".15"))
    assert ceil12(exact)==42873605448
    eps=Q(".0018")
    assert h-eps/2>X
    y=h+eps/2-X
    upper=U+y*y/2
    for j,k in enumerate((25,45,55,70,75,80,85,90)):
        g=Q(k,1000)
        assert min(w)>g
        factor=sum(w[i]/(d[i]-g)+max(w[(i+2*s)%5]/(w[(i+s)%5]-g)
                   for s in (-1,1)) for i in range(5))
        assert factor>Q(1,2)
        upper+=y*eps*(factor-Q(1,2))/8+integral(y*j/8,y*(j+1)/8,g)
    assert upper<Q(".043723")<B
    print("pentagon only",exact,"ceiling /1e12",ceil12(exact))
    print("cut radius",eps,"upper",upper,"ceiling /1e12",ceil12(upper),
          "margin",B-upper)


if __name__=="__main__":
    inputs()
    images()
    with (HERE/"leaves.csv").open() as fp:
        tape=csv.reader(fp)
        assert next(tape)==["m","r_min","r_max","d_min","d_max","upper"]
        rows={M4:[], M3:[]}
        for m,a,b,l,u,value in tape:
            rows[Q(m)].append((Q(a),Q(b),Q(l),Q(u),value))
    core(M4,rows[M4],Q(".043723"),(30,710))
    core(M3,rows[M3],Q(".04365"),(12,34))
    ball()
