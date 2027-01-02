"""H83 actual escape from all S/T retained profiles; exact closed-box controls."""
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
        [anchor,".24007511",".010",".23768662",".01868120",".00235868",".00636",
         ".02090081",".3987",".2111",".10115610",".01316334",".32305992"])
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

    # H83 simultaneous necessary obstruction for arbitrary deletion, all cuts.
    # Use D=.037, stronger than all explicit tabulated H78 budgets.
    Dmax=Q(".037"); lo=Q(".488"); hi=Q(".495")
    assert f1<d2<Q(".580")*lo*(1-Dmax)
    assert 2*u0-a>Dmax
    assert min(p.l,dm.l,d3.l)>Dmax
    assert b>Dmax
    assert a-x<(1-hi)*(1-Dmax)
    assert dm<Q(".665")*(1-hi)*(1-Dmax)
    assert a-x-v<lo*(1-Dmax)
    # Known earlier gate failure; not claiming to pass the full H68 list.
    assert u1>Q(".80")*(a-Q(".050"))
    assert u1>Q(".80")*(b-Q(".050"))
    # Still both low/medium orientation complete deletions exceed H68 budget;
    # both opposite-assigned medium groups survive the .002 removal.
    assert x+v>Q(".021") and x+w+y>Q(".021")
    assert v>Q(".002") and w+y>Q(".002")
    assert d2<Q(".288")<u0<dm<u1<Q(".4")
    sig=("L" if anchor==".4999" else "H")+str(int(odd or offset))+"L"
    print("radius",eps,"signature",sig,"sigma*1e12",*bounds(sigma),
          "G lower",G.l,"row max*1e12",*bounds(a-x-v),
          "chart*1e12",*bounds(chart))
if __name__=="__main__":
    for eps in (Q(0),Q("1e-7")):
        for p,ch in product((".4999",".5001"),(0,1,2)):
            family(p,ch==1,ch==2,eps)
    print("PASS H83 six rational centers and six closed boxes; all H73/H78 S/T arbitrary retained profiles obstructed, earlier gates not all verified.")
