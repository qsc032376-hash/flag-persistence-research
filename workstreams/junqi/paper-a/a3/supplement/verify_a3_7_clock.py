"""Independent exact adversarial clock arithmetic, not an exhaustive continuum proof."""
from fractions import Fraction as F
from itertools import combinations


def primitive(c, x):
    return c*x*x/2-x**3/3


def ref_integrals():
    cases=0
    for a in (F(54,125),F(173,400),F(433,1000)):
        b=1-a; h=a*b
        for t in (F(1,1000),F(1,100),F(1,50),F(1,4)):
            for places in combinations(range(6),3):
                path=set(places); x=y=F(0)
                old=h*h/2
                new=(h+a*t)**2/2+a*((b+t)*t*t/2-t**3/3)
                root=a*h
                for i in range(6):
                    if i in path:
                        nxt=x+a/3
                        old+=(b-y)*(primitive(a,nxt)-primitive(a,x))
                        new+=(b-y)*(primitive(a,nxt)-primitive(a,x))
                        x=nxt
                    else:
                        nxt=y+b/3
                        old+=(a-x)*(primitive(b,nxt)-primitive(b,y))
                        # Direct larger-side integral in augmented radius z.
                        z0,z1=t+y,t+nxt
                        new+=(a-x)*(primitive(b+t,z1)-primitive(b+t,z0))
                        root+=(a-x)*(b*(nxt-y)-(nxt*nxt-y*y)/2)
                        y=nxt
                assert (x,y)==(a,b)
                assert new==old+t*root+a*t*t/2+a*t**3/6
                cases+=1
    print("PASS",cases,"exact direct-reference integral/path decompositions")


def competing_delay():
    a=F(54,125);r=F(1,4)
    for n in range(2,100):
        t=F(1,n);delta=t**3;d=a-delta
        if d<0:continue
        # Event delay deficit and own-original credit are distinct.
        loss=a*r*r/2
        restored=d*r*r/2
        assert loss-restored==delta*r*r/2>0
        assert t*(loss-restored)/t**2==t*t*r*r/2
        # Radial weighted moment of the exact constant control.
        M=t; width=F(1,3)
        assert (M*width)**2/(M*width*width/2)==2*M
    print("PASS delayed near-perfect root scale and radial moment controls")


def fill_order():
    a=F(54,125);h=a*(1-a)
    cases=0
    for pnum in range(1,11):
        p=F(pnum,11)
        for rnum in range(1,12):
            r=F(rnum,12)
            U=p*a*r;V=(1-p)*a*(1-r)
            Up=p*a*(1-r);Vp=(1-p)*a*r
            d=U+V
            pref=h/2+d*d/2
            upper=a/2-(a-d)**2/2
            # Original root classes alive before each fill begins.
            qs=[]
            for order in ((1,2),(2,1)):
                live={1:U,2:V};extra=F(0)
                for filling in order:
                    other=3-filling
                    live[other]=F(0)
                    extra+=sum(live.values())*(Up if filling==1 else Vp)
                qs.append(pref+extra)
            assert qs[0]==pref+U*Up and qs[1]==pref+V*Vp
            assert max(qs)<=upper
            assert qs[0]-qs[1]==(2*p-1)*a*a*r*(1-r)
            cases+=1
    p=F(2,3);r=F(1,3)
    assert (p*p-(1-p)**2)*a*a*r*(1-r)==2*a*a/27
    print("PASS",cases,"asymmetric actual fill-order coefficient controls")


def shortage():
    a=F(54,125);b=1-a;h=a*b
    for n in range(2,200):
        # Its B width meets the row cap; A height meets the column cap.
        width=F(1,10**53*n);height=F(1,10*n);D=width*height
        d=a*F(2,3);t=F(1,n)
        actual_prefix_contact=a*(h-D)
        original_fill=d*D
        assert t*(actual_prefix_contact+original_fill-a*h)==-t*(a-d)*D
        assert width<F(1,10**52) and height<F(1,8)
        assert 4*t*D<=(t+D)**2
        assert (D+t*(a-d))**2/2==D*D/2+t*(a-d)*D+t*t*(a-d)**2/2
    print("PASS exact designated shortage after completion and mixed-square controls")


if __name__=="__main__":
    ref_integrals()
    competing_delay()
    fill_order()
    shortage()
