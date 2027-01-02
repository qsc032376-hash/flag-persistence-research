"""H78 explicit partial bilateral retention witnesses; exact closed-box controls."""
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
        [anchor,".24007511",".010",".23825851",".0168",".00235868",".00854791",
         ".0185",".39869697",".21098217",".14100835",".0123",".3468"])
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

    # Both H67 profiles fail for all permitted R; both medium orientations
    # remain bigger than the tiny-profile A limit. All are below .4.
    assert v-Q(".002")>Q(".013")*Q(".6")
    assert w+y-Q(".002")>Q(".013")
    assert u1<Q(".4")
    assert Q(".014")<x<Q(".021")
    assert t*f1+z*d2<x*Q(".24")

    # H68's *entire* smaller medium assignment removal is no longer eligible.
    # Neither whole orientation can be removed together with L under .021.
    d_row=x+v; d_col=x+w+y
    assert Q(".029")<d_row<Q(".0292") and Q(".0438")<d_col<Q(".0439")
    assert d_row>Q(".021") and d_col>Q(".021")
    assert d_row<d_col

    # Check the precise old one-union formula with the previous clock
    # ceilings beyond their original deletion allowance. A nonpositive
    # comparison is only failure of this sufficient numerical test.
    low=Q(".04372729422144104836")
    for d,upper in [(d_row,Q(".043489371930236")),
                    (d_col,Q(".043516208991461"))]:
        # Concavity in multiplier: for every multiplier xi>1, the lower
        # gap estimate numerator is <=(xi-1)*this nonpositive derivative.
        # Use the lower endpoint of d, since derivative decreases in d.
        dd=d.l
        assert (1-4*dd)*low-(1-dd)**4*upper < 0

    # Actual retained masses and caps, deleting L only; no medium removed.
    A=a-x
    H=h-I-t*d1-z*d2
    alpha=A/(1-x); k=1-H/(A*b)
    gret=(H-w*u0-y*u1)/c
    assert A<b
    assert Q(".491")<alpha<Q(".492") and k>=0 and k<Q(".023")
    # S fails the ordinary row-tail allowance on the unique proper cut.
    # T fails its strongest mandatory maximum cap on the same low-only cut.
    assert v/A>Q(".025") and 1-dm/b>Q(".305")>Q(".035")
    # Actual one-union fractional retention using independent atomless tags.
    # Larger deletion is beyond .030, but meets H78 on [.493,.495].
    # Smaller deletion is included honestly: H73 already permits it.
    for ta,tb,kind in [(Q(".55"),Q(".60"),"new"),(Q(".9"),Q(".85"),"small")]:
        aa=a-x-(1-ta)*v
        bb=b-(1-tb)*(w+y)
        dd=x+(1-ta)*v+(1-tb)*(w+y)
        hh=H-(1-ta)*v*dm-(1-tb)*(w*u0+y*u1)
        al=aa/(1-dd)
        kk=1-hh/(aa*bb)
        p_ret=p-(1-tb)*(w+y)*pivot_share
        d3_ret=d3-(1-tb)*(w*(u0-r*pivot_share)+y*(u1-r*pivot_share))/U
        c_ret=gret-(1-ta)*v*dm/c
        # Independent crossed-hole product calculation: medium/medium
        # originals absent but their missing rectangle is nonzero.
        okk=r*c*(1-pivot_share)+G
        omk=v*(c-dm)
        okm=w*(r+U-u0)+y*(r+U-u1)
        omm=v*(w+y)
        o=okk+ta*omk+tb*okm+ta*tb*omm
        if not eps:
            assert aa.l+bb.l==1-dd.l
            assert o.l==aa.l*bb.l-hh.l
        assert omm>0 and ta>0 and tb>0 and aa<bb
        assert kk>=0 and kk<Q(".024")
        assert 1-dm/bb<Q(".305")
        assert 1-u0/aa<Q(".410") and 1-u1/aa<Q(".410")
        assert 1-p_ret/bb<Q(".025") and 1-d3_ret/bb<Q(".025")
        assert 1-c_ret/aa<Q(".025")
        assert ta*v/aa<Q(".035") and tb*(w+y)/bb<Q(".065")
        if kind=="new":
            assert Q(".03315")<dd<Q(".03316") and Q(".030")<dd<Q(".0365")
            assert Q(".493")<al<Q(".495") and kk<Q(".0137")
            assert 1-dm/bb<Q(".292") and 1-u0/aa<Q(".396")
            assert 1-p_ret/bb<Q(".010") and 1-d3_ret/bb<Q(".010")
            assert 1-c_ret/aa<Q(".0041")
            assert ta*v/aa<Q(".0142") and tb*(w+y)/bb<Q(".0333")
            Dmax=Q(".0365"); xi=Q("1.012"); Utab=Q(".043320695610820")
            assert xi>(1+(xi-1)*Dmax)**4
            gap=((xi-(1+(xi-1)*Dmax)**4)*low-(xi-1)*(1-Dmax)**4*Utab)/xi
            assert gap>Q("6.05e-8")
        else:
            assert Q(".021")<dd<Q(".030")
            assert Q(".491")<al<Q(".493")
        sig=("L" if anchor==".4999" else "H")+str(int(odd or offset))+"L"
        print("partial",kind,sig,"radius",eps,"d*1e12",*bounds(dd),
              "alpha*1e12",*bounds(al),"kappa*1e12",*bounds(kk),
              "row exc*1e12",*bounds(ta*v/aa),"col exc*1e12",*bounds(tb*(w+y)/bb))

    # Actual aspect and normalized omission for both full orientation cuts.
    Hr=H-v*dm; Ar=a-d_row
    ac=Ar/(1-d_row); kc=1-Hr/(Ar*b)
    assert Q(".478")<ac<Q(".486") and kc>=0 and kc<Q(".027")
    assert 1-d3/b<=Q(26,280) and 1-u0/Ar<=Q(123,280)
    Hc=H-w*u0-y*u1; Ac=a-x; Bc=b-w-y
    ap=Bc/(1-d_col); kp=1-Hc/(Ac*Bc)
    assert Bc<Ac
    assert Q(".493")<ap<Q(".500") and kp>=0 and kp<Q(".027")
    assert 1-gret/Ac<=Q(19,280)
    # The surviving medium row contacts C only. High rows have their
    # previous degree minus at most w+y deleted columns.
    assert 1-dm/Bc<=Q(128,280)
    assert 1-(d3-w-y)/Bc<=Q(128,280)
    assert 1-(p-w-y)/Bc<=Q(128,280)

    sig = ("L" if anchor==".4999" else "H")+str(int(odd or offset))+"L"
    print("radius",eps, "pivot",anchor,"delta",int(offset),"odd",int(odd),"signature",sig,
          "sigma*1e12",*bounds(sigma),"chart*1e12",*bounds(chart),
          "D*1e12",*bounds(D),"alpha*1e12",*bounds(alpha),
          "kappa*1e12",*bounds(k), "G lower",G.l)
    if not eps:
        print("step bins",N,"full row deletion",d_row.l,"full col deletion",d_col.l)
    print("full row aspect*1e12",*bounds(ac),"full col aspect*1e12",*bounds(ap),
          "low-only row exc*1e12",*bounds(v/A),"low-only col exc*1e12",*bounds((w+y)/b))

if __name__=="__main__":
    for eps in (Q(0),Q("1e-7")):
        for p,ch in product((".4999",".5001"),(0,1,2)):
            family(p,ch==1,ch==2,eps)
    print("PASS H78 six rational centers and six closed boxes; inherited gates and low-only failures; actual partial retained incidence.")
