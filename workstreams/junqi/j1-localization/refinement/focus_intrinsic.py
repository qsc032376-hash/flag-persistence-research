"""H14. Exact endpoints and nonbipartite interior witnesses for two chart cells."""
from fractions import Fraction as Q


if not __debug__:
    raise RuntimeError("enable assertions")


def check():
    h0,h1 = Q(".24007"),Q(".24013")
    s0,s1 = Q(".007576368"),Q(".007636368")
    delta=Q(".000048")
    pl=Q(".484095")
    pu=Q(".484325")
    assert pl < (h0-s1)/(2*h0)
    assert pu > (h1-s0+delta)/(2*h1)
    r=Q(".46")
    v=delta/(pl-r)
    w=delta/r
    e=1-(2*h0-v)/pu
    a=(h0-v)/(2*h0-v+w)
    bmax=(h1+w)/pl
    assert 0<e<Q(".0128")
    assert r-e>Q(".90")*bmax>Q(".4")
    assert Q(".4978")<a<Q(".5")
    B=Q(".04372729422144104837")
    Blow=Q(".04372729422144104836")
    F=B-Q(".2116")*(a-Q(".432585"))**2
    rate=3*bmax**3/2
    assert 0<4*F<rate<Q(1,3)
    split=Q(".2")
    assert 0<r*(pl-r)<split*(pl-split)
    cost=max(1/(2*(pl-split)), (Q(1,3)-rate)/(r*(pl-r)))
    upper=(1-e)**4*F+rate*e+h1*e**2/2+cost*delta
    assert upper<Q(".043708")<Blow-Q(".000019")
    print("intrinsic rows 2,3 e<.0128 a>.4978 upper<.043708 gap>.000019")
    print("exact upper",upper)
    # mass and degree laws of the type construction in the note
    p=Q(".48416")
    x=Q(".2401")/p
    base=p-Q(".0000001")
    j=Q(".00001")
    g=Q(".00005")
    for row,t in [(2,Q(".0002")),(3,Q(".001"))]:
        idle=1-2*x-t-5*g
        assert idle>0 and 0<p-t<base<x
        y=((x-j)*base+j*(p-t))/x
        law=[(j,p),(x-j,base),(x,y),(t,j),(idle,0),(5*g,2*g)]
        assert all(0<f<p for f in (base,y,j,2*g))
        assert sum(u for u,f in law)==1
        h=sum(u*f for u,f in law)/2
        sigma=h-sum(u*f*f for u,f in law)
        assert h0<h<h1 and s0<sigma<s1
        assert Q(".2400999")<h<Q(".2401001")
        assert Q(".007606168")<sigma<Q(".007606568")
        gap=2*h*p-h+sigma
        assert 0<gap<delta
        T=(p-t)*y+t*j
        D=p*(1-p)-T
        assert Q(15,32)<p<Q(1,2)
        assert Q(row-2,64)<D<Q(row-1,64)
        print("witness",row,"h",h,"sigma",sigma,"delta",gap,"D",D)


if __name__=="__main__":
    check()
