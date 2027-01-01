"""H63. Interval checks on joint structural survivors, with exact rational centers."""
from fractions import Fraction as Q
from itertools import product
from math import lcm

if not __debug__:
    raise RuntimeError("enable assertions")


class Box:
    """Closed interval with rational endpoints. All comparisons certify the entire box."""
    def __init__(self, a, b=None):
        self.l, self.r = Q(a), Q(a if b is None else b)
        assert self.l<=self.r

    def __add__(self,other):
        other=iv(other)
        return Box(self.l+other.l,self.r+other.r)
    __radd__=__add__

    def __neg__(self):
        return Box(-self.r,-self.l)

    def __sub__(self,other):
        return self+(-iv(other))

    def __rsub__(self,other):
        return -self+other

    def __abs__(self):
        if self.r<0:
            return -self
        return Box(max(0,self.l),max(self.r,-self.l))

    def __mul__(self,other):
        other=iv(other)
        v=[i*j for i,j in product((self.l,self.r),(other.l,other.r))]
        return Box(min(v),max(v))
    __rmul__=__mul__

    def __truediv__(self,other):
        other=iv(other)
        assert other.l>0
        return self*Box(1/other.r,1/other.l)

    def __lt__(self,other):
        return self.r<iv(other).l

    def __gt__(self,other):
        return self.l>iv(other).r

    def __le__(self,other):
        return self.r<=iv(other).l

    def __ge__(self,other):
        return self.l>=iv(other).r


def iv(n):
    return n if isinstance(n,Box) else Box(n)


def box(v,e):
    return Box(Q(v)-e,Q(v)+e)


def sq(t):
    return t*t


def bounds(t):
    scale=10**12
    return (int(t.l*scale),-(-t.r*scale//1))


# x, t, w, y, m1, n0, n1
inputs={
    "I": ".016 .0035 .010 .0295 .390 .190 .141",
    "II": ".016 .003 .010 .0295 .398 .198 .141",
    "III": ".017 .0025 .010 .0285 .398 .198 .142",
    "IV": ".016 .0025 .010 .0295 .390 .211 .141",
}


def family(name,anchor,offset,odd,eps):
    p,h,r,m2,x,t,w,y,m1,n0,n1=(box(v,eps) for v in
        [anchor,".2401",".010",".24",*inputs[name].split()])
    delta=box(".0002",eps) if offset else Box(0)
    a,b=1-p-delta,p+delta
    U,z,c = a-r-x,x-t,b-w-y
    I=sq(t)/40 if odd else Box(0)
    d1,d2=b-m1,b-m2
    s=r*delta/b
    G=a*b-h+I-r*delta-t*m1-z*m2-w*(n0-x-s)-y*(n1-x-s)
    # First row fraction represented as 1-delta/b to keep the full-row face exact.
    rect=(1-delta/b,d1/c,d2/c,1-(n0-x-s)/U,1-(n1-x-s)/U,1-G/(U*c))
    assert all(0<v<=1 for v in rect)
    assert all(v>0 for v in (r,t,z,U,w,y,c,G))
    assert d1/c < Q(19,40)
    d3=(h-I-r*p-t*d1-z*d2)/U
    u0,u1=a-n0,a-n1
    g3=(h-I-w*u0-y*u1)/c
    f1=d1+2*I/t
    blocks=((r,p),(t,f1),(z,d2),(U,d3),(w,u0),(y,u1),(c,g3))
    if not eps:
        N=lcm(40,*(v.l.denominator for v in rect))
        assert all(v.l==v.r and (v.l*N)%1==0 for v in rect)
        assert N%40==0 and 2*(N//2-19*N//40)==N//20
        assert sum(m.l*f.l for m,f in blocks)==2*h.l
        assert r.l*rect[0].l+U.l*rect[3].l==u0.l
        assert r.l*rect[0].l+U.l*rect[4].l==u1.l
        assert r.l*rect[0].l+t.l*rect[1].l+z.l*rect[2].l+U.l*rect[5].l==g3.l
        assert w.l*rect[3].l+y.l*rect[4].l+c.l*rect[5].l==d3.l

    # Canonical pivot with a possibly different test split.
    assert Q(".4996")<a<Q(".5004") and Q(".4996")<b<Q(".5004")
    assert Q(".10")<d1 and f1<Q(".111")<d2<u0<u1<Q(".416")
    assert Q(".485")<d3<p and Q(".485")<g3<p
    assert (p<Q(".5"))==(anchor==".4999") and (p>Q(".5"))==(anchor==".5001")
    assert Q(".24007")<h<Q(".24013") and h*2<p<Q(".501")
    assert p>Q(15,32) and p<Q(17,32)
    s2=sum(m*f*f for m,f in blocks)
    sigma=h-s2
    chart=(h*delta+p*I)/b
    D=chart-h+p*(1-p)
    assert 0<D<Q(1,64) and chart>=0
    assert chart<D/2 and chart<(1-p)*D and chart<sq(1-p)/4
    assert (chart>0)==bool(offset or odd)
    assert Q(".007576368")<sigma<Q(".007636368")
    assert 2*p*h-s2>Q(".000048") and 1-d2/p>Q(".36")
    assert sum(m*f*abs(f-s2/(2*h)) for m,f in blocks)/2>Q(".000112")
    assert s2-4*sq(h)-sq(Q(".432585")*(p-2*h))/(Q(".432584")*(1-Q(".432584")))>Q(".001")
    tail=x+w+y
    assert Q(".055")<tail<Q(".08")
    assert tail*(2*h-Q(".416"))>Q(".0008")

    # Earlier retained cut tests and cut balls.
    assert 2*u0-a>Q(".060")
    assert a-Q(".0011")>Q(".48") and b-Q(".0011")>Q(".48")
    assert h<Q(".432")*Q(".567")*(1-Q(".00001"))
    assert Q(".945")/4<(Q(".24007")-Q(17,32)*Q(".047"))/sq(1-Q(".047"))
    for m in (a,b):
        assert u1<Q(".80")*(m-Q(".050"))
        assert u1<Q(".88")*(m-Q(".055"))
    assert d2<Q(".555")*(b-Q(".027")) and x>Q(".010")
    assert b-(Q(".027")-x)>a-x and w+y>Q(".027") and u1<Q(".96")*(a-Q(".027"))
    assert u1<Q(".975")*(a-Q(".060")) and u1-Q(".060")>Q(".269")
    side=Q(".497")*(1-Q(".0004"))
    assert Q(".95")*side>Q(".471") and 2*Q(".471")>Q(".503")
    assert side-(a-x)>Q(".0004") and side-(b-w-y)>Q(".0004")
    assert all(abs(d2-Q(v))>Q(".011") for v in (".225",".280",".44"))
    assert z*Q(".011")/2>Q("5e-8") and (tail-Q(".015"))*(Q(".44")-Q(".416"))>Q(".0005")
    assert t*(Q(".25")*Q(".4996")-f1)>Q("2e-8")

    # R11, including H57's observed-tail alternative and independent retained theorem.
    assert u0<Q(".486")*Q(".975")*(1-Q(".3425")) and x+w>Q(".025")
    assert u0<Q(".70")*Q(".4996") and x+w>Q(".035")*Q(".5004")
    assert f1<Q(".575")*Q(".4996")
    assert h<Q(".98")*Q(".432")*Q(".567999")

    # H63 overlap. All medium vertices share high neighbors even after dropping all X.
    assert Q(".014")<x<Q(".021") and t*f1+z*d2<x*Q(".24")
    assert u0>Q(".288") and 2*(u0-x)>a-x

    # H62 tests on the displayed split.
    if name in ("I","II","III"):
        assert 1-d1/b<Q(".80") and 1-u0/a<Q(".40")
        assert 1-d2/b<Q(".49") and 1-u1/a<Q(".285")
        assert 1-p/b<Q(".025") and 1-d3/b<Q(".025") and 1-g3/a<Q(".0175")
        assert t<a*Q(".0075") and w<b*Q(".0225") and w+y<b*Q(".080")
        if name!="III":
            assert x<a*Q(".0325")
        else:
            assert x>Q(".5004")*Q(".0325") and d2<Q(".60")*Q(".4996")
            assert x<a*Q(".035")
    if name=="IV":
        assert u0<Q(".58")*Q(".4996") and x+w>Q(".035")*Q(".5004")

        # H62 W. The column cap is strictly above .42 here.
        assert max((1-d1/b).r,(1-d2/b).r)<Q(500,640)
        assert 1-d2/b<Q(308,640) and t<a*Q(4,640) and x<a*Q(21,640)
        assert 1-p/b<Q(16,640) and 1-d3/b<Q(16,640)
        assert 1-u0/a<Q(271,640) and 1-u1/a<Q(181,640)
        assert 1-g3/a<Q(11,640) and w<b*Q(13,640) and w+y<b*Q(51,640)
    signature=("L" if p<Q(".5") else "H")+str(int(odd or offset))+"L"
    print(name,signature,"odd",int(odd), "sigma scaled" if eps else "sigma",
          *bounds(sigma) if eps else (sigma.l,"N",N),
          "G lower",G.l,"pivot I lower",chart.l)


if __name__=="__main__":
    for eps in (Q(0),Q("1e-7")):
        print("radius",eps)
        for key,p,choice in product(inputs,(".4999",".5001"),(0,1,2)):
            family(key,p,choice==1,choice==2,eps)
    print("PASS 24 rational centers and 24 interval families, sigma intervals on scale 1e-12.")
