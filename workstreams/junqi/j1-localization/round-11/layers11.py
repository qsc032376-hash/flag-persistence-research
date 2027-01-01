"""H57. Two-sided removal, a shared residual moment, matched controls and signed grids."""
from contextlib import ExitStack
from fractions import Fraction as Q
from itertools import product
from math import ceil
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("assertions required")

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/"round-10"))
from focus10 import grid, oracle, profile, BLO, up, forward_source, reverse_source

aMax, bMin, maxf, hMin = Q('.501'), Q('.499'), Q('.501'), Q('.24007')
E, v, row, col = Q('.025'), Q('1.001'), Q('.460'), Q('.338')
xMin, jMax, theta, alpha, delta = Q('.0135'), Q('.0008'), Q('.490'), Q('.486'), Q('.0255')
k, l = Q('.095'), Q('.3425')


def arithmetic():
    # Tail budget conversion, retained orientation and common neighbor test.
    assert (theta-row)**2 == Q('.0009') < (theta-col)**2-(theta-Q('.341'))**2
    assert Q('.20') < Q('.28') and 2*(theta-Q('.28'))==Q('.42')
    rem = E-xMin
    assert rem==Q('.0115') and row-rem==Q('.4485')
    assert 2*(row-rem-aMax+col)>aMax
    assert 2*(row-rem)>aMax
    assert (bMin-E)/(1-E)>alpha
    # The internal-neighbor bound is inverted on [0,E].
    c0 = Q('.20')+row-aMax
    assert c0-2*Q(5,4)*E>0
    p0 = Q('.0053')
    assert p0*(c0-Q(5,4)*p0)>jMax
    assert (aMax-row+p0)/(bMin-rem)<k
    assert (aMax-col)/(aMax-E)<l
    # The mass paying the exterior fee is counted on its union.
    tariff = Q('.00331')-(maxf-row)*jMax/Q('.4485')
    # Lower retained density is increasing up to E.
    assert 2*(hMin+tariff)>row*(1+E)
    Dmax = 1-4*(hMin+tariff-row*xMin)/(1-xMin)**2
    assert 2*xMin-E>=aMax-bMin and Dmax<delta
    print("relative mean upper", Dmax)
    assert 4*BLO*(3-3*E)/v>Q(1,4)


def retained_clock():
    with TemporaryDirectory() as folder, ExitStack() as stack:
        def build(name, src):
            exe = Path(folder)/name
            cpp = exe.with_suffix(".cpp")
            cpp.write_text(src)
            subprocess.run(["g++","-std=c++17","-O3","-fsanitize=signed-integer-overflow",
                            "-fno-sanitize-recover=all",str(cpp),"-o",str(exe)],check=True)
            return stack.enter_context(subprocess.Popen([str(exe)],stdin=subprocess.PIPE,
                                                       stdout=subprocess.PIPE,text=True))
        forward, reverse = build("in",forward_source()), build("out",reverse_source())
        slow = oracle()
        for n in (20,40,400):
            K,L = ceil(n*k),ceil(n*l)
            assert K<=L<n//2
            args = (n,n//4,K,L,4860,5000,0,255,K,L,n,n,255)
            psi = grid(forward,args)
            print(*args,file=reverse.stdin,flush=True)
            assert psi==Q(int(reverse.stdout.readline()),48*n**4*10**19*(n//4)**2)
            if n<400:
                assert slow(args)==psi
                continue
            z=alpha*(1-alpha)
            U=Q(up(profile(4860)+max(z*psi,psi/4)))
            print("clock",*args,"psi",psi,"retained upper",up(U))
            assert U<Q('.043525')<BLO and v>(1+(v-1)*E)**4
            P0=hMin-(1-E)**2/4
            gap=((v-(1+(v-1)*E)**4)*BLO-(v-1)*(1-E)**4*U)/v+(v-1)*P0**2/2
            print("fee lower",gap)
            assert P0>0 and gap>Q("2e-8")
        for sp in (forward,reverse):
            sp.stdin.close()
            assert sp.wait()==0
    print("PASS H57 retained clock, two propagations and small Python grids")


def total(blocks, power=0):
    return sum(x*f**power for x,f in blocks)


def tails(A,B,h,sigma,I,xx,yy):
    # Nested thresholds sorted on each side, working with whole-space masses.
    for side,tags in [(A,xx),(B,yy)]:
        m=0
        for size,threshold in sorted(tags,key=lambda x:x[1]):
            assert 0<size and 0<=threshold<=theta
            m+=size
            assert sum(w for w,f in side if f<=threshold)>=m
    x=total(xx)
    assert xMin<=x and row*x-total(xx,1)>=Q('.00331') and max(v for _,v in xx)<=Q('.28')
    assert all(Q('.341')<=t<=theta for _,t in yy)
    d0=h-sigma-4*h*theta+theta**2
    T=d0-sum(m*(theta-t)**2 for m,t in xx+yy)
    cost=x+T/Q('.0009')+I/Q('.4485')
    fee=I+sum(m*max(0,Q('.20')-t) for m,t in xx)+T/Q('.42')
    assert 0<=T and cost<E and fee<jMax
    return T,cost,fee


def family(name,p,offset,odd=False):
    # Reconstruct only from H58 masses and incidences, then use the ACTUAL pivot.
    b=p+offset
    a=1-b
    r,t,x,y,h=Q('.01'),Q('.00175'),Q('.015'),Q('.042'),Q('.2401')
    dmax,dm=Q('.390'),Q('.300')
    if name=='E':
        t,x,dmax,dm=Q('.0053'),Q('.0138'),Q('.398'),Q('.303')
    U, z, V = a-r-x,x-t,b-y
    w=z if name=='D' else t
    I=w*w/40 if odd else Q(0)
    degree1=b-dmax
    degree2=(x*(b-dm)-t*degree1)/z
    col1=a-Q('.142')
    degree3=(h-I-r*p-t*degree1-z*degree2)/U
    col2=(h-I-y*col1)/V
    if name=='D':
        degree2+=2*I/z
    else:
        degree1+=2*I/t
    A=[(r,p),(t,degree1),(z,degree2),(U,degree3)]
    A+=[(offset*w/b,f) for w,f in ((y,col1),(V,col2))]
    B=[(p*w/b,f) for w,f in ((y,col1),(V,col2))]
    assert total(B)==p and total(A)==1-p and total(A+B,1)==2*h
    assert max(f for m,f in A+B)==p<=maxf
    I0=h-total(B,1)
    assert I0==h-(h-I)*p/b
    sigma=h-total(A+B,2)
    assert Q('.007576368')<sigma<Q('.007636368')
    def upper(f):
        return Q(ceil(f*10**4),10**4)
    xx=[(t,upper(degree1)),(z,upper(degree2))]
    yy=[(y*p/b,upper(col1))]
    T,cost,fee=tails(A,B,h,sigma,I0,xx,yy)
    print(name,p,offset,int(odd),"pivot I",I0,"layers",*map(str,(v for _,v in xx+yy)),
          "T",T,"removal",up(cost),"reserve",up(fee))


def pair():
    # Common proper construction. First rows are full, X × Y is empty.
    r,h=Q('.01'),Q('.2401')
    def realize(x,d,y,t):
        u,w=Q('.49')-x,Q('.5')-y
        f=(h-r/2-x*d)/u
        g=(h-y*t)/w
        cross=h-r/2-x*d-y*(t-r)
        M=((1,1),(0,d/w),((t-r)/u,cross/(u*w)))
        assert min(x,y,u,w)>0 and all(0<=i<=1 for row0 in M for i in row0)
        A=[(r,Q('.5')),(x,d),(u,f)]
        B=[(y,t),(w,g)]
        assert all(v==sum(z*c for (z,_),c in zip(B,F)) for (_,v),F in zip(A,M))
        assert all(v==sum(z*c for (z,_),c in zip(A,F)) for (_,v),F in zip(B,zip(*M)))
        assert total(A)==total(B)==Q('.5') and total(A,1)==total(B,1)==h
        assert max(d,t,f,g)<Q('.5')
        return A,B
    A,B=realize(Q('.015'),Q('.20'),Q('.042'),Q('.358'))
    s,t=total(A,2),total(B,2)
    sigma=h-s-t
    assert Q('.007576368')<sigma<Q('.007636368')
    print("pair moments",s,t,"defect",sigma)
    T,cost,fee=tails(A,B,h,sigma,0,[(Q('.015'),Q('.20'))],[(Q('.042'),Q('.358'))])
    print("passing member T",T,"removal",up(cost),"reserve",up(fee))
    va=(s-r/4)/Q('.49')-((h-r/2)/Q('.49'))**2
    vb=t/Q('.5')-(h/Q('.5'))**2
    d,f=Q('.291'),Q('.290')
    x=Q('.49')*va/(va+((h-r/2)/Q('.49')-d)**2)
    y=Q('.5')*vb/(vb+(h/Q('.5')-f)**2)
    X,Y=realize(x,d,y,f)
    assert total(X,2)==s and total(Y,2)==t
    print("second member x y",x,y,"forced removal",x+y)
    assert x+y>Q('.05') and d<min((1-l)*alpha*(1-E),Q('.80')*Q('.475')*Q('.95'))
    assert not any(v<=Q('.28') for m,v in X+Y)
    assert x<Q('.5')*Q('.065') and y<Q('.5')*Q('.038')
    assert min(d,f)>(1-Q('.425'))*Q('.5')
    assert X[-1][1]>(1-Q('.015'))*Q('.5') and Y[-1][1]>(1-Q('.026'))*Q('.5')
    print("second member ordinary caps",1-2*X[-1][1],1-2*Y[-1][1])
    print("PASS H57 same low moments, retained cut obstruction and H58 P caps")


def rectangle():
    # Closed intervals with independent endpoint enclosures.
    r=Q('.01')
    eps=Q('.00001')
    def span(z,e=eps):
        return Q(z)-e,Q(z)+e
    hl,hu=span('.2401',eps/10)
    xl,xu=span('.019')
    yl,yu=span('.036')
    dl,du=span('.2215')
    tl,tu=span('.358')
    ul,uu=Q('.49')-xu,Q('.49')-xl
    wl,wu=Q('.5')-yu,Q('.5')-yl
    assert r<tl<tu<r+ul and 0<dl<du<wl
    assert 0<hl-r/2-xu*du-yu*(tu-r)
    assert hu-r/2-xl*dl-yl*(tl-r)<ul*wl
    fl,fu=(hl-r/2-xu*du)/uu,(hu-r/2-xl*dl)/ul
    gl,gu=(hl-yu*tu)/wu,(hu-yl*tl)/wl
    assert tu<min(fl,gl) and max(fu,gu)<Q('.5')
    sl=hl-r/4-xu*du**2-uu*fu**2-yu*tu**2-wu*gu**2
    su=hu-r/4-xl*dl**2-ul*fl**2-yl*tl**2-wl*gl**2
    assert hMin<hl<hu<Q('.24013')
    assert Q('.007576368')<sl<su<Q('.007636368')
    assert xl>xMin and xl*(row-du)>Q('.00331')
    assert Q('.20')<dl<du<Q('.28') and Q('.341')<tl<tu<theta
    T=r*(Q('.5')-theta)**2+uu*max((fl-theta)**2,(fu-theta)**2)
    T+=wu*max((gl-theta)**2,(gu-theta)**2)
    assert xu+T/Q('.0009')<E and T/Q('.42')<jMax
    assert tu<Q('.475')*Q('.95')*Q('.8') and xl+yl>Q('.050')
    assert du<Q('.4996')*Q('.475') and xl>Q('.5004')*Q('.035')
    print("rectangle defect enclosure", Q(sl*10**15//1,10**15), up(su), "removal", up(xu+T/Q('.0009')),
          "reserve",up(T/Q('.42')))
    print("PASS H57 continuous family outside H49, H53 and H58 D/E/F/G/P/T cut tests")


if __name__=="__main__":
    arithmetic()
    pair()
    rectangle()
    for name,p,offset in product(("D","E"),(Q('.4999'),Q('.5001')),(Q(0),Q('.0002'))):
        family(name,p,offset)
        if not offset:
            family(name,p,offset,True)
    retained_clock()
