"""H68 two-sided medium structural witnesses and independent retained test."""
from fractions import Fraction as Q
from itertools import product
from math import lcm
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("enable assertions")

# Reuse the exact rational interval arithmetic, not the previous gate decisions.
B = runpy.run_path(str(Path(__file__).resolve().parent.parent / "round-12" / "focus12.py"))
Box, box, sq, bounds = [B[n] for n in ("Box", "box", "sq", "bounds")]

def family(anchor, offset, odd, eps):
    p,h,r,m2,x,t,w,y,m1,n0,n1,v,dm = (box(k,eps) for k in
        [anchor,".2401",".010",".23781",".01668",".00268",".010",
         ".02530",".39143",".21117",".14128",".00304",".34394"])
    delta = box(".0002",eps) if offset else Box(0)
    a,b = 1-p-delta,p+delta
    U,z,c = a-r-x-v,x-t,b-w-y
    I = sq(t)/40 if odd else Box(0)
    d1,d2 = b-m1,b-m2
    u0,u1 = a-n0,a-n1
    pivot_share = 1-delta/b
    G = U*c-(h-I-r*p-t*d1-z*d2-v*dm-w*(u0-r*pivot_share)-y*(u1-r*pivot_share))
    rect = (pivot_share,d1/c,d2/c,dm/c,(u0-r*pivot_share)/U,(u1-r*pivot_share)/U,1-G/(U*c))
    assert all(0<rr<=1 for rr in rect)
    assert all(rr>0 for rr in (r,t,z,v,U,w,y,c,G))
    assert d1/c < Q(19,40)
    d3 = (h-I-r*p-t*d1-z*d2-v*dm)/U
    g3 = (h-I-w*u0-y*u1)/c
    f1 = d1+2*I/t
    blocks = ((r,p),(t,f1),(z,d2),(v,dm),(U,d3),(w,u0),(y,u1),(c,g3))
    if not eps:
        N = lcm(40,*(rr.l.denominator for rr in rect))
        assert all(rr.l==rr.r and (rr.l*N)%1==0 for rr in rect)
        assert N%40==0 and 2*(N//2-19*N//40)==N//20
        assert sum(m.l*f.l for m,f in blocks)==2*h.l
        assert r.l*rect[0].l+U.l*rect[4].l==u0.l
        assert r.l*rect[0].l+U.l*rect[5].l==u1.l
        assert r.l*rect[0].l+t.l*rect[1].l+z.l*rect[2].l+v.l*rect[3].l+U.l*rect[6].l==g3.l
        assert w.l*rect[4].l+y.l*rect[5].l+c.l*rect[6].l==d3.l

    # Pivot and original chart.
    assert Q(".4996")<a<Q(".5004") and Q(".4996")<b<Q(".5004")
    assert Q(".10")<d1 and f1<Q(".111")<d2<u0<dm<u1<Q(".416")
    assert Q(".485")<d3<p and Q(".485")<g3<p
    assert (p<Q(".5"))==(anchor==".4999") and (p>Q(".5"))==(anchor==".5001")
    assert Q(".24007")<h<Q(".24013") and h*2<p<Q(".501")
    assert p>Q(15,32) and p<Q(17,32)
    s2 = sum(m*f*f for m,f in blocks)
    sigma = h-s2
    chart = (h*delta+p*I)/b
    D = chart-h+p*(1-p)
    assert 0<D<Q(1,64) and chart>=0
    assert chart<D/2 and chart<(1-p)*D and chart<sq(1-p)/4
    assert (chart>0)==bool(offset or odd)
    assert Q(".007576368")<sigma<Q(".007636368")
    assert 2*p*h-s2>Q(".000048") and 1-d2/p>Q(".36")
    assert sum(m*f*abs(f-s2/(2*h)) for m,f in blocks)/2>Q(".000112")
    assert s2-4*sq(h)-sq(Q(".432585")*(p-2*h))/(Q(".432584")*(1-Q(".432584")))>Q(".001")
    tail = x+w+y+v
    assert Q(".055")<tail<Q(".08")
    assert tail*(2*h-Q(".416"))>Q(".0008")

    # All inherited Round XII structural audit assumptions, with the extra
    # medium row included in the total low tail and excluded from good rows.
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
    side = Q(".497")*(1-Q(".0004"))
    assert Q(".95")*side>Q(".471") and 2*Q(".471")>Q(".503")
    assert side-(a-x-v)>Q(".0004") and side-(b-w-y)>Q(".0004")
    assert all(abs(d2-Q(k))>Q(".011") for k in (".225",".280",".44"))
    assert z*Q(".011")/2>Q("5e-8") and (tail-Q(".015"))*(Q(".44")-Q(".416"))>Q(".0005")
    assert t*(Q(".25")*Q(".4996")-f1)>Q("2e-8")
    assert u0<Q(".486")*Q(".975")*(1-Q(".3425")) and x+w>Q(".025")
    assert u0<Q(".70")*Q(".4996") and x+w>Q(".035")*Q(".5004")
    assert f1<Q(".575")*Q(".4996")
    assert h<Q(".98")*Q(".432")*Q(".567999")

    # All U/U+/V fail regardless of cut orientation; W fails by X alone.
    assert f1<d2<Q(".58")*Q(".4996") and u0<Q(".58")*Q(".4996")
    assert x+w>Q(".035")*Q(".5004")
    assert d2<(1-Q(271,640))*Q(".4996") and x>Q(21,640)*Q(".5004")
    assert d2<(1-Q(16,640))*Q(".4996")
    # Both medium orientations survive every removal of mass at most .002.
    assert d2<Q(".288")<u0<dm<u1<Q(".485")
    assert v>Q(".002") and w+y>Q(".002")
    assert w+y-Q(".002")>Q(".0332")>Q(".013") and dm<Q(".4")

    # Separate stronger direct retention, not the H63 input criterion.
    # The low and medium rows have no edges into either low column class.
    d=x+v; c_ret=1-d; A=a-d
    H=h-I-t*d1-z*d2-v*dm
    alpha=A/c_ret; k=1-H/(A*b)
    assert Q(".014")<d<Q(".021") and A<b
    assert Q(".486")<alpha<Q(".493") and k>=0 and k<Q(".027")
    assert d3>Q(".485") and p>Q(".485")
    assert u0>Q(".288") and g3-d>Q(".288")
    # Round XII retained proof table cap numerators for this aspect row.
    assert 1-Box(".485")/b<=Q(22,280)
    assert 1-Box(".288")/A<=Q(126,280)
    # The inherited H63 v=1.30 comparison for d<=.021 works with its weaker
    # uniform U=.043517; this exact endpoint is independent of the box.
    vb=Q("1.30"); db=Q(".021"); cb=1-db
    low=Q(".04372729422144104836"); score=Q(".043517")
    assert vb>(1+(vb-1)*db)**4
    gap=((vb-(1+(vb-1)*db)**4)*low-(vb-1)*cb**4*score)/vb
    assert gap>Q("1.02e-5")

    sig = ("L" if anchor==".4999" else "H")+str(int(odd or offset))+"L"
    print("radius",eps, "pivot",anchor,"delta",int(offset),"odd",int(odd),"signature",sig,
          "sigma*1e12",*bounds(sigma),"chart*1e12",*bounds(chart),
          "D*1e12",*bounds(D),"alpha*1e12",*bounds(alpha),
          "kappa*1e12",*bounds(k), "G lower",G.l)
    if not eps:
        print("step bins",N,"retained gap endpoint",gap)

if __name__=="__main__":
    for eps in (Q(0),Q("1e-7")):
        for p,ch in product((".4999",".5001"),(0,1,2)):
            family(p,ch==1,ch==2,eps)
    print("PASS six rational centers plus six closed interval boxes; exact inherited retention margin.")
