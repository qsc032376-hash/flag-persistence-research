"""H58 structural controls. Rational checks of the D, E, F and G prefixes."""
from fractions import Fraction as Q
from itertools import product
from math import lcm

if not __debug__:
    raise RuntimeError("assertions required")


def vals(s):
    return tuple(map(Q, s.split()))


def check(name, p, delta, odd=False):
    h = Q(".2401")
    b, a = p+delta, 1-p-delta
    t, x, m, y, n = vals(".00175 .015 .300 .042 .142" if name=="D"
                         else ".0053 .0138 .303 .042 .142" if name=="E"
                         else ".0057 .0133 .308 .042 .142" if name=="F"
                         else ".0063 .0132 .311 .042 .142")
    r = Q(".010")
    U = a-r-x
    z = x-t
    population = z if name=="D" else t
    I = population**2/40 if odd else Q(0)
    d1 = b-Q(".390" if name in ("D","G") else ".398")
    d2 = (x*(b-m)-t*d1)/z
    s = r*(1-p/b)
    G = a*b-h+I-r*(b-p)-x*m-y*(n-x-s)
    rows = r, t, z, U
    cols = y, b-y
    F = ((p/b, p/b), (0, d1/(b-y)), (0, d2/(b-y)),
         (1-(n-x-s)/U, 1-G/(U*(b-y))))
    assert min(*rows, *cols)>0 and sum(rows)==a and sum(cols)==b
    assert all(0<=v<=1 for row in F for v in row)
    N = lcm(40, *(Q(v).denominator for row in F for v in row))
    assert all((v*N)%1==0 for row in F for v in row)
    assert N%40==0 and 2*(N//2-19*N//40)==N//20
    assert 3*19>40 and (d2 if name=="D" else d1)/(b-y)<Q(19,40)
    left = [sum(v*f for v, f in zip(cols, row)) for row in F]
    right = [sum(v*f for v, f in zip(rows, col)) for col in zip(*F)]
    assert left[:3]==[p, d1, d2] and right[0]==a-n
    assert sum(v*f for v, f in zip(rows,left))==sum(v*f for v,f in zip(cols,right))==h-I
    assert Q(".4996")<min(a,b)<=max(a,b)<Q(".5004")
    wa = [1-v/b for v in left]
    wb = [1-v/a for v in right]
    assert max(wa)<Q(".97") and max(wb)<Q(".30")
    assert sum(v for v,f in zip(rows,wa) if f>Q(".025"))==x<a*Q(".035")
    assert sum(v for v,f in zip(rows,wa) if f>Q(".61"))==t<a*Q(".015")
    assert sum(v for v,f in zip(cols,wb) if f>Q(".020"))==y<b*Q(".090")

    if name=="D":
        assert max(wa)<Q(".80") and max(wb)<Q(".286")
        assert x<a*Q(".032") and y<b*Q(".086") and wb[1]<Q(".019")
        assert t<a*Q(".005")
    elif name=="E":
        assert t>Q(".005")*Q(".5004")
        assert max(wa)<Q(".80") and max(wb)<Q(".285")
        assert x<a*Q(".028") and y<b*Q(".085") and wb[1]<Q(".018")
        assert t<a*Q(".011") and wa[3]<Q(".025") and wa[2]<Q(".49")
        assert d1<Q(".39")*Q(".4996")<Q(".575")*Q(".4996")

    else:
        assert t>Q(".011")*Q(".5004")
        assert d2-Q(".027")>Q(".225")
        if name=="F":
            assert max(wa)<Q(".80") and max(wb)<Q(".285")
            assert x<a*Q(".028") and y<b*Q(".085") and wb[1]<Q(".018")
            assert t<a*Q(".0125") and wa[3]<Q(".025") and wa[2]<Q(".49")
        else:
            assert t>Q(".0125")*Q(".5004")
            assert max(wa)<Q(".7825") and max(wb)<Q(".285")
            assert x<a*Q(".0275") and y<b*Q(".085") and wb[1]<Q(".0175")
            assert t<a*Q(".015") and wa[3]<Q(".025") and wa[2]<Q(".48")

    # Earlier color and degree obstructions, on arbitrary retained cuts.
    assert min(left)>Q(".060") and 2*min(right)-a>Q(".060")
    assert min(a,b)-Q(".0011")>Q(".48") and max(a,b)<Q(".53")
    if name not in ("F","G"):
        assert b-(Q(".027")-x)>a-x
    u = a-n
    assert max(d2,u)<Q(".80")*(min(a,b)-Q(".050")) and x+y>Q(".050")
    assert u<Q(".88")*(a-Q(".055")) and x+y>Q(".055")
    assert u<Q(".975")*(a-Q(".060")) and u-Q(".060")>Q(".269")
    assert d1<d2<Q(".555")*(b-Q(".027")) and x>Q(".010")
    assert b-(Q(".026")-x)>a-x and y>Q(".027") and u<Q(".96")*(a-Q(".027"))
    assert h<Q(".432")*Q(".567")*(1-Q(".00001"))
    assert Q(".945")/4 < (Q(".24007")-Q(17,32)*Q(".047"))/(1-Q(".047"))**2
    left[2 if name=="D" else 1] += 2*I/population
    blocks = list(zip(rows+cols, left+right))
    assert sum(v*f for v,f in blocks)==2*h
    assert min(left+right)==left[1]>=d1>Q(".10") and max(left[1:]+right)<p
    assert max(left[1:3]+right[:1])<Q(".471")
    side = Q(".497")*(1-Q(".0004"))
    assert Q(".95")*side>Q(".471") and 2*Q(".471")>Q(".503")
    assert side-max(a-x,b-y)>Q(".0004")
    assert min(abs(left[2]-v) for v in vals(".225 .280 .44"))>Q(".011")
    assert z*Q(".011")/2>Q(".00000005")
    assert (x+y-Q(".015"))*(Q(".44")-Q(".416"))>Q(".0005")
    assert left[1]<Q(".111")<Q(".25")*Q(".4996")
    assert t*(Q(".25")*Q(".4996")-left[1])>Q("2e-8")
    assert sum(v for v,f in zip(rows+cols,wa+wb) if f>Q(".184"))==x+y

    # Canonical pivot, thresholds and degree moments.
    s2 = sum(v*f*f for v,f in blocks)
    sig = h-s2
    D = p*(1-p-(h-I)/b)
    chart = h-(h-I)*p/b
    assert min(p,1-p)>Q(15,32) and max(p,1-p)<Q(17,32)
    assert 0<D<Q(1,64) and chart==h+D-p*(1-p)
    assert 0<=chart<min(D/2,(1-p)*D,(1-p)**2/4) and bool(chart)==bool(delta or odd)
    assert Q(".007576368")<sig<Q(".007636368") and 2*h<p
    assert 2*p*h-s2>Q(".000048") and 1-left[2]/p>Q(".36")
    assert sum(v*f*abs(f-s2/(2*h)) for v,f in blocks)/2>Q(".000112")
    alpha = Q(".432584")
    assert s2-4*h*h-(Q(".432585")*(p-2*h))**2/(alpha*(1-alpha))>Q(".001")
    assert sum(v for v,f in blocks if f<Q(".416"))==x+y>Q(".035")
    assert all(f<Q(".416") or f>Q(".44") for v,f in blocks)
    assert sum((2*h-f)*v for v,f in blocks if f<=Q(".44"))>Q(".0008")
    if name in ("F","G"):
        assert sum(v for v,f in blocks if f<=Q(".28"))==x<Q(".0135")
    label = ("L" if p<=Q(".5") else "H")+("1" if chart else "0")+"L"
    print(name, label, "odd", int(odd), "N", N, "h", h, "sigma", sig,
          "pivot D,I", D, chart, "min degree", left[1], "caps", max(wa), max(wb))


if __name__ == "__main__":
    for name, p, delta in product(("D","E","F","G"), vals(".4999 .5001"), vals("0 .0002")):
        check(name, p, delta)
        if not delta:
            check(name, p, delta, True)
    print("PASS H58 structural controls. Sixteen proper and eight odd inputs. No temporal feasibility inferred.")
