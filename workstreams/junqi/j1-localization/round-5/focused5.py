"""H26 extra continuous profiles, realizations and a residual test case."""
from concurrent.futures import ProcessPoolExecutor
from extreme5 import Q, jets, bl, envelope
from tails5 import L, H, amin, amax
from math import ceil

if not __debug__:
    raise RuntimeError("assertions required")

DATA=[
    (4535,4580,160,48,51,7,4,7,12,1,4),
    (4580,4610,160,48,51,7,4,7,12,1,4),
    (4610,4687,160,48,51,7,4,7,12,1,4),
    (4687,4750,300,72,96,108,7,7,20,18,108)]


def price(params):
    l,r,n,F,k,j,k0,l0,ea,eb,tau=params
    a,b=Q(l,10000),Q(r,10000)
    z,Z=a*(1-a),b*(1-b)
    d=int(10000*(1-H/z))
    D=ceil(10000*(1-L/Z))
    assert 0<Q(d,10000)<=1-H/z<=1-L/Z<=Q(D,10000)
    value=envelope(n,F,k,j,l,r,d,D,k0,l0,ea,eb,tau)
    top=jets(a)[0].hi-(z*d/10000)**2/2+max(z*value,Z*value)
    assert top<Q('.043715')<bl
    return (*params,'mean',d,D,'potential',value,'ceiling x 1e15',ceil(top*10**15))


def bilateral(t,w,m,n):
    a,b,r,D=map(Q,['.47','.53','.01','.009'])
    t,w,m,n=map(Q,(t,w,m,n))
    u,v=a-r-t,b-w
    assert 0<t*m<t*v and 0<w*n<w*u and 0<D-t*m-w*n<u*v
    g,j=(D-t*m)/u,(D-w*n)/v
    h=a*b-D
    profile=[(r,b),(t,b-m),(u,b-g),(w,a-n),(v,a-j)]
    sigma=h-sum(p*d*d for p,d in profile)
    assert L<h<H and Q('.007576368')<sigma<Q('.007636368')
    assert sum(p*d for p,d in profile)==2*h and all(Q('.15')<d<=b for p,d in profile)
    assert b-g>a and r<amin<amax<r+u
    R=h-4*h*h-sigma-(r*b+(amax-r)*(b-g)-2*h*amin)**2/(amin*(1-amin))
    af=sum(p*d*abs(d-(h-sigma)/(2*h)) for p,d in profile)/2
    assert R>Q('2e-8') and af>Q('.000112') and 2*b*h-h+sigma>Q('.000048')
    assert min(m/b,n/a)>Q('.20') and max(b-m,a-n)<Q('.4315')
    assert w-Q('.0011')>Q('.045')*b
    assert min(g,j)>0 and a-2*n>Q('.055') and b-m>Q('.055')
    if t==Q('.03'):
        assert all(x<=Q(y,300) for x,y in zip(
            [m/b,n/a,g/b,j/a,t/a,w/b],[96,108,7,7,20,18]))
        status='bilateral covered'
    else:
        assert m/b>Q(96,300) and n/a>Q('.04')
        assert t+w>Q('.055') and m-Q('.055')>Q('.1')*b and n-Q('.055')>Q('.1')*a
        assert L-Q(17,32)*Q('.047')>Q('.953')**2*Q('.945')/4
        assert min(b-m,a-n)>Q('.25')
        status='residual'
    print(status,t,w,m,n,'sigma',sigma,'R floor x 1e10',int(R*10**10))


if __name__=='__main__':
    assert all(x[1]==y[0] for x,y in zip(DATA,DATA[1:]))
    bilateral('.03','.03','.1472','.1472')
    bilateral('.013','.045','.244','.106')
    # One-sided example of tails5.py outside the pivot-cap argument.
    a,b,h,e,d,p,r=map(Q,['.45993','.54007','.2401','.02','.382','.531','.001'])
    t=(h-e*d-r*p)/(a-r-e)
    assert 1-d/b<Q(51,160) and 1-h/(a*b)<Q(7,160)
    assert 1-min(t,p)/b<Q(4,160) and e/a<Q(12,160) and e*(1-d/b)/a<Q(4,160)
    with ProcessPoolExecutor(2) as pool:
        for result in pool.map(price,DATA):
            print(*result,flush=True)
