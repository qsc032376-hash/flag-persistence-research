"""H53 rational constructions and cut/deletion obstructions. No search."""
from fractions import Fraction as Q
from itertools import product
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from focus10 import PROFILES

if not __debug__:
    raise RuntimeError("assertions required")


def vals(s):
    return tuple(map(Q,s.split()))


H = Q(".2401")
epsilon,drop,budget = vals(".0000000205 .0017 .00005")


def balls():
    c = 1-budget
    assert Q(".00000002")<epsilon and 2*epsilon<drop*Q(".4996")*budget
    assert (Q(".4997")-budget)/c>Q(".4996")
    assert H+epsilon/2<Q(".5")
    assert (H-epsilon/2-budget)/c**2>Q(".24007")
    assert (H+epsilon/2)/c**2<Q(".24013")
    for name,(_,_,bound) in PROFILES.items():
        u = c**4*Q(bound)+(1-c**4)/12
        assert u<Q(".043716")
        print(name,"ball upper",u)


def check(name,p,delta,odd=False):
    b = p+delta
    a = 1-b
    assert Q(".4996")<min(a,b)<=max(a,b)<Q(".5004")
    k,l,ka,lb,ea,eb = vals(PROFILES[name][1])
    if name=="A":
        assert not odd
        x,d,y,u,z,w,q = vals(".031 .251 .005 .414 .008 .062 .4405")
        r = ((a-x-y)*p+x*d+y*u-H)/(p-q)-z
        high = a-x-y-r-z
        rows = (high,x,y,r,z)
        cols = (w,b-w)
        F = ((p/b,p/b),(0,d/(b-w)),(u/b,u/b),(q/b,q/b),(1-(b-q)/w,1))
        I = Q(0)
        assert r>Q(".055")-x-y and r*(1-q/b)<Q(".90")*b-q
        assert d<Q(".60")*(b-Q(".027")) and d<Q(".555")*(b-Q(".020"))
        assert x>Q(".027") and d-(Q(".047")-x)>Q(".230")
        assert u<Q(".90")*(b-(Q(".055")-x))
        assert u<Q(".975")*(b-Q(".060")) and u-Q(".060")>Q(".269")
    else:
        x,m,y,n,r = vals(".015 .300 .042 .142 .010")
        high = r
        w = y
        t = Q(".001") if name=="C" else Q(0)
        I = (x-t)**2/20 if odd else Q(0)
        d = b-m
        U = a-r-x
        s = r*(1-p/b)
        G = a*b-H+I-r*(b-p)-x*m-y*(n-x-s)
        rows = (r,x,U)
        cols = (y,b-y)
        F = ((p/b,p/b),(0,d/(b-y)),(1-(n-x-s)/U,1-G/(U*(b-y))))
        if t:
            d1 = b-Q(".367")
            d = (x*d-t*d1)/(x-t)
            rows = (r,x-t,U,t)
            F = (F[0],(0,d/(b-y)),F[2],(0,d1/(b-y)))
            assert (m*x-t*Q(".367"))/(x-t)==b-d
            assert Q(".1")<d1<Q(".14") and d1<d
            assert t*(Q(".187")-d1)>Q("2e-8")
            assert t<Q(".0025")*(a-budget)
            assert (b-d+drop*b)/(b-budget)<Q(".61")
            assert Q(".375")*Q(".4996")>Q(".187")
        assert d/(b-y)<Q(".45") and 3*Q(".45")>1
        u = a-n
        assert max(d,u)<Q(".80")*(min(a,b)-Q(".050")) and x+y>Q(".050")
        assert u<Q(".88")*(a-Q(".055")) and x+y>Q(".055")
        assert u<Q(".975")*(a-Q(".060")) and u-Q(".060")>Q(".269")
        assert d<Q(".555")*(b-Q(".027")) and x>Q(".010")
        assert b-(Q(".027")-x)>a-x and y>Q(".027") and u<Q(".96")*(a-Q(".027"))
    assert min(*rows,*cols)>0 and sum(rows)==a and sum(cols)==b
    assert all(0<=t<=1 for row in F for t in row)
    N = lcm(20, *(Q(t).denominator for row in F for t in row))
    assert all((t*N)%1==0 for row in F for t in row)
    assert N%20==0 and (not odd or (N//20)*2==N//10)
    left = [sum(v*t for v,t in zip(cols,fs)) for fs in F]
    right = [sum(v*t for v,t in zip(rows,fs)) for fs in zip(*F)]
    assert left[0]==p and left[1]==d
    assert right[0] == (a-n if name!="A" else high*p/b+y*u/b+r*q/b+z*(1-(b-q)/w))
    assert sum(v*f for v,f in zip(rows,left))==sum(v*f for v,f in zip(cols,right))==H-I
    wa = [1-t/b for t in left]
    wb = [1-t/a for t in right]
    assert max(wa)<k and max(wb)<l
    assert sum(v for v,t in zip(rows,wa) if t>ka)==x<ea*a
    assert sum(v for v,t in zip(cols,wb) if t>lb)==w<eb*b
    bad = sum(v for v,t in zip(rows+cols,wa+wb) if t>Q(".184"))
    # Keep each original designation of ordinary and exceptional classes.
    for side,t,ordinary,cap,weight,mass in ((wa,b,ka,k,ea,x),(wb,a,lb,l,eb,w)):
        assert (max(side)+drop)*t/(t-budget)<cap
        assert (max(t0 for t0 in side if t0<=ordinary)+drop)*t/(t-budget)<ordinary
        assert mass<weight*(1-t-budget)
    assert bad==(Q(".031") if name=="A" else Q(".057"))
    assert min(left)>Q(".060") and 2*min(right)-a>Q(".060")
    assert min(a,b)-Q(".0011")>Q(".48") and max(a,b)<Q(".53")
    left[1] += 2*I/rows[1]
    blocks = list(zip(rows+cols,left+right))
    assert sum(v*f for v,f in blocks)==2*H
    assert min(left+right)>Q(".1") and max(left[1:]+right)<p
    assert right[0]<Q(".471") and left[1]<Q(".471")
    side = Q(".497")*(1-Q(".0004"))
    assert Q(".95")*side>Q(".471") and 2*Q(".471")>Q(".503")
    assert side-max(a-x,b-w)>Q(".0004")
    assert min(abs(left[1]-t) for t in vals(".225 .280 .44"))>Q(".018")
    assert rows[1]*Q(".018")/2>Q(".00000005")
    s2 = sum(v*f*f for v,f in blocks)
    sig = H-s2
    D = p*(1-p-(H-I)/b)
    chart = H-(H-I)*p/b
    assert min(p,1-p)>Q(15,32) and max(p,1-p)<Q(17,32)
    assert 0<D<Q(1,64) and chart==H+D-p*(1-p)
    assert 0<=chart<min(D/2,(1-p)*D,(1-p)**2/4) and bool(chart)==bool(delta or odd)
    assert Q(".007576368")<sig<Q(".007636368") and 2*H<p
    assert 2*p*H-s2>Q(".000048") and 1-left[1]/p>Q(".36")
    assert sum(v*f*abs(f-s2/(2*H)) for v,f in blocks)/2>Q(".000112")
    t = Q(".432584")
    assert s2-4*H**2-(Q(".432585")*(p-2*H))**2/(t*(1-t))>Q(".001")
    for level in vals(".416 .430 .4315 .439 .43925 .44"):
        assert sum(v for v,f in blocks if f<level)==x+y>Q(".035")
        assert all(f!=level for v,f in blocks)
    assert sum((2*H-f)*v for v,f in blocks if f<=Q(".44"))>Q(".0008")
    assert (x+y-Q(".015"))*(Q(".44")-Q(".416"))>Q(".0005")
    assert Q(".945")/4 < (Q(".24007")-Q(17,32)*Q(".047"))/(1-Q(".047"))**2
    assert H<Q(".432")*Q(".567")
    label = ("L" if p<=Q(".5") else "H")+("1" if chart else "0")+"L"
    print(name,label,"odd",int(odd),"N",N,"h",H,"sigma",sig,"pivot D,I",D,chart,
          "low tail",x+y,"mass above .184",bad,"caps",max(wa),max(wb))


if __name__ == "__main__":
    for p,delta in product(vals(".4999 .5001"),vals("0 .0002")):
        check("A",p,delta)
        check("B",p,delta)
        check("C",p,delta)
        if not delta:
            check("B",p,delta,True)
            check("C",p,delta,True)
    balls()
    print("PASS H53. Twelve proper and four odd prefixes. No optimal-history assumption tested.")
