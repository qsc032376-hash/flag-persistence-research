"""Exact endpoint substitutions for the edit and degree-residual theorem."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError('enable assertions')

AL=Q('.43258404247')
AU=Q('.43258404248')
BU=Q('.04372729422144104837')
BL=Q('.04372729422144104836')
# H, Lambda, E, root(E) upper, m, t
BANDS = """
.230   0  .00000023 .00048 .453 .0050
.235   0  .00000125 .00112 .454 .0050
.240   0  .00000325 .00181 .454 .0049
.245   0  .00000580 .00241 .455 .0048
.235 .01  .00000028 .00053 .457 .0038
.240 .01  .00000130 .00115 .458 .0042
.240 .02  .00000031 .00056 .462 .0036
.245 .02  .00000130 .00115 .462 .0035
.245 .03  .00000035 .00060 .466 .0029
.246 .04  .00000005 .00023 .470 .0024
"""

def verify(h,lam,E,S,m,t):
    assert 0<E<=S*S and 0<=lam and 0<t<1 and Q('.4')<m<Q('.5')
    delta=2*h-lam*AU-m-(Q('.25')-m/2)*t
    assert delta>0 and E<t*delta**2/(1-t)
    a=Q('.5')-(lam/2+S+m*t)/(4*h*(1-t))
    assert a>Q('.46') and m>Q('.9')*(1-a)
    u=BU-Q('.2116')*(a-AU)**2
    assert 0<u<Q(1,12)
    return (1-t)**4*u+(1-(1-t)**4)/12

def check():
    limits=[]
    for row in BANDS.strip().splitlines():
        u=verify(*map(Q,row.split()))
        assert u<Q('.043675')<BL-Q('.000052')
        limits.append(u)
        print(row, 'q upper in trillionths', -(-u*10**12//1))
    print("exact largest upper",max(limits))

    # A strict test box with a nonbipartite interior witness.
    h0,h1=Q('.240098'),Q('.240102')
    v0,v1=Q('.00009810'),Q('.00009825')
    s0,s1=Q('.060282'),Q('.060284')
    z0,z1=AL*(1-AL),AU*(1-AU)
    lam=Q('.02')
    upper=v1-lam*(h1*(1-4*AU)+z0-s1)+lam*lam*z1
    assert upper<Q('.00000012') and h0>Q('.24')
    assert v0>Q('.00000325')
    assert h1-4*h1*h1-v1>Q('.25')*s1*s1
    assert h0-4*h0*h0-v0<Q('.03875')
    assert s1+Q('1.6')*(h1-Q('.1997'))<Q('.14758')
    print("box residual upper", upper)

    H=Q('.2401')
    g=Q('.00000005')
    d=2*H-lam*AU
    u=d+lam
    y=H/d
    w=1-AU-y-5*g
    v=(AU*u+w*d)/y
    assert 0<2*g<v<d<u<y and w>0
    law=[(AU,u),(w,d),(y,v),(5*g,2*g)]
    h=sum(x*f for x,f in law)/2
    V=sum(x*(f-2*h)**2 for x,f in law)
    assert h0<h<h1 and v0<V<v1
    sm=h+z0-2*AU*u
    sp=h+z1-2*AL*u
    assert s0<sm<sp<s1
    print("witness h",h,"V",V,"s interval",sm,sp)
    print("PASS ten degree residual bands and a joint box")

if __name__=="__main__":
    check()
