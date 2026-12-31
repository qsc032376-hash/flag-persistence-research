"""H42. Joint degrees, overlap, unrestricted neighborhoods and one-cohort proof."""
from itertools import product
from math import lcm
import subprocess
from tempfile import TemporaryDirectory
from joint8 import Q, P, BLO, grid, profile, up
from attachment5 import retreat, prove_cells


def verify():
    x,y,d,u,z,w,h,q = map(Q,(".0115",".0229",".225",".280",".002",".065",".2401",".4405"))
    for p,bit in product([Q(".4999"),Q(".5001")],[0,1]):
        b = p + bit*Q(".0002")
        a = 1-b
        r = ((a-x-y)*p+x*d+y*u-h)/(p-q)-z
        f = h/b+z*(1-q/b)
        g = f-z*(b-q)/w
        assert 0<r<a-x-y-z and 0<(b-q)/w<1 and p<=b
        assert d<u<q<g<f<p
        assert (b-w)*f+w*g==h==(a-x-y-r-z)*p+x*d+y*u+(r+z)*q
        sig = h-((a-x-y-r-z)*p**2+x*d*d+y*u*u+(r+z)*q*q+(b-w)*f*f+w*g*g)
        assert Q(".007576368")<=sig<=Q(".007636368")
        assert 0<p*(1-p-h/b)<=Q(1,64) and bool(h*(1-p/b))==bool(bit)
        N=10**6*lcm(*(i.denominator for i in (p/b,d/b,u/b,q/b,(b-q)/w)))
        m,n=map(int,(N*d/b,N*u/b))
        assert N%10==0 and 0<m<n and n+N//10<N and n+m>N
        lo,hi,avg=(b*Q(i,N) for i in (m+n-N,m,Q(m*n,N)))
        assert lo==d+u-b>=Q(".0047") and hi==d and avg==d*u/b
        rect=b*(N-n-N//10+1)/N
        assert rect>Q(".169")
        k,l,mean=1-d/b,1-g/a,1-h/(a*b)
        assert min(a,b)>=Q(".4996") and k<Q(".551") and l<Q(".043")
        assert Q(".03959")<mean<Q(".03961")
        # One-cohort projection in the second proof
        c=1-x
        al=(a-x)/c
        assert Q(".4938")<al<Q(".4943") and x<Q(".020") and d/c<Q(".24")
        assert Q(".0274")<1-(h-x*d)/((a-x)*b)<Q(".0277")
        assert 1-u/b<Q(".445") and 1-(g-x*d/b)/(a-x)<Q(".035")
        name=("L" if p<Q(".5") else "H")+str(bit)+"L"
        print(name,"N",N,"sigma",sig,"caps",k,l,"mean",mean)
        print("joint neighbors min,max,mean",lo,hi,avg,"joint holes mean",b-d-u+avg,
              "common absent column mass",rect,"lower per full XY",x*d+y*u)
    # Common pullback within strict norm distance eps.
    eps=Q(1,10**7)
    e=Q(".00025")
    a0=Q(".4996")
    assert eps*(1/Q(".007")+1/Q(".001"))/a0 < e
    assert (a0-e)/(1-e)>Q(".497")
    assert Q(".558")/(1-e/a0)<Q(".56") and Q(".044")/(1-e/a0)<Q(".045")
    z0=a0*(1-a0)
    assert (Q(".03959")*z0-e-eps)*4>Q(".038")
    assert (Q(".03961")/4+eps)/(z0-e)<Q(".0415")
    U=Q(".043585")
    final=(1-e)**4*U+(1-(1-e)**4)/12
    assert final<Q(".043625")<BLO
    print("cut ball radius",eps/2,"discard <",e,"bound",up(final),"gap >",BLO-Q(up(final)))


def stop():
    args=(200,50,89,7,4938,4943,274,277)
    a,A,m,M=[Q(i,10000) for i in args[4:]]
    b=1-a
    k,l=Q(89,200),Q(7,200)
    assert m<M<l<k and a<A<Q(".5")
    with TemporaryDirectory() as work:
        exe=work+"/parent"
        subprocess.run(["g++","-std=c++17","-O3",str(P/"focus7_grid.cpp"),"-o",exe],check=True)
        with subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as sp:
            try:
                psi=grid(sp,args)
            finally:
                sp.stdin.close()
            assert sp.wait()==0
    z=a*b
    U=Q(up(profile(args[4])-(z*m)**2/2+max(z*psi,A*(1-A)*psi)))
    print("unchanged parent",*args,"psi",psi,"retained",up(U))
    d=Q(".24")
    T=(1-a/2)/4-z*m/2

    def fee(x,u,y,v):
        L=(1-x)*(1-y)+k*retreat(x,u,l)+l*retreat(y,v,k)
        return d*(M/4+(u*u/4+b*b*v*v)/2)-a*a*max(0,1-l-L)**2/4

    extra=Q(".009")
    prove_cells(fee,extra)
    W=T+extra
    assert d<Q(".5") and 4*U<W<Q(1,3)
    for e in [Q(".0115"),Q(".020")]:
        c=1-e
        upper=c**4*U+e*c**3*W+(1-c**4-4*e*c**3)/12
        assert Q(up(upper))<BLO
        print("e",e,"W",W,"U_full",up(upper),"gap >",BLO-Q(up(upper)))


def test_shared():
    # Two labels per cohort at one common column. Marks 2,1,0 are
    # original, installed fill, and absent, respectively.
    count=0
    for pairs in range(16):
        for marks in product(range(3),repeat=4):
            bill=Q(0)
            actual=0
            for i in range(4):
                if marks[i]!=2:
                    continue
                neigh=[j for j in range(4) if j//2!=i//2 and marks[j]]
                paid=sum((pairs>>(2*(min(i,j)%2)+max(i,j)%2))&1 for j in neigh)
                actual+=int(paid>0)
                if neigh:
                    bill+=Q(paid,len(neigh))
            assert bill<=actual
            if pairs==15 and min(marks)==2:
                assert actual==bill==4 and 2*4>actual
            count+=1
    print("PASS column charges",count,"raw multiplicity fails on full contact")


if __name__=="__main__":
    verify()
    stop()
    test_shared()
