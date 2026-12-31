"""M37. Reuse the parent rectangle enclosure with a stricter target."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("enable assertions")

B = Q(".04372729422144104836")
m = Q(".36365")
beta = Q(".000272")
b = Q(".284")
k0, k1 = Q(".23489"), Q(".235")


def root(f, bound):
    def floor_sqrt(x):
        return Q(isqrt(int(max(0, x)*10**12)), 10**6)

    def prod(c, l, r):
        p = min(r, max(l, c/2))
        return p*(c-p)

    q0,q1 = Q(0),Q(1)
    todo = [(q0,q1,q0,q1,0)]
    count = out = depth = 0
    peak = Q(0)
    while todo:
        t,T,p,P,n = todo.pop()
        if p>1-t or 2*P<1-T:
            out+=1
            continue
        M = min(Q(1,2),T*T/2+prod(q1,p,P))
        L = prod(1-t,p,P)
        x = min(f,floor_sqrt(1-2*M))
        y = min(q1,max(f,floor_sqrt(4*L)))
        v = M*x+(f-x)/2-(f**3-x**3)/6+(y**3-f**3)/12+L*(1-y)
        if v<=bound:
            count+=1
            peak=max(peak,v)
            depth=max(depth,n)
            continue
        assert n<20
        for a,A in [(t,(t+T)/2),((t+T)/2,T)]:
            for j,J in [(p,(p+P)/2),((p+P)/2,P)]:
                todo.append((a,A,j,J,n+1))
    assert (count+out)%3==1 and peak<=bound
    print("root", f, "ceiling",bound,"leaves",count,"empty",out,
          "depth",depth,"peak rounded up x1e15", -((-peak*10**15)//1))


if __name__ == "__main__":
    assert Q(4,11)<m<Q(1,2)
    root(m,Q(".17382"))
    assert (4-6*Q(".000001"))*(B-beta)>Q(".17382")
    assert Q(25,121)**2/2+Q(1,48)<B-Q(".001")
    assert Q(1,4)-m/2<Q(".262")**2<m*m
    assert Q(".158")>Q(".109")*Q(".432585")
    assert Q(".00737")>Q(".109")*(Q(".5")-Q(".432584"))
    assert 4*m/3-k1*Q(".262")>Q(".423")
    assert 4*(2*k1)**3<27*Q(".423")**2*Q(".109")
    assert 1-Q(".432584")<2*b
    assert k0*b*b>beta>Q(".004")*k1*b
    assert k0*beta/(beta+k0*b*b)>Q(".0033")
    print("sharp local radius 1/250, uniform coefficient 33/10000")
