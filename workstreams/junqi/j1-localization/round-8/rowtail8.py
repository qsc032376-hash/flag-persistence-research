"""H42/H43. Small mass of rows with unbounded omission, one common column budget."""
from joint8 import Q, P, BLO, G, grid, profile, up, subprocess, TemporaryDirectory
from attachment5 import retreat, prove_cells, root
from itertools import product

a,k,l,m,M,d,E=map(Q,(".4935",".45",".0475",".0154",".040",".28",".012"))
z=a*(1-a)
b=1-a
a0=Q(".4996")
b0=1-a0
h,H=Q(".24007"),Q(".24013")
assert (a0-E)/(1-E)>=a
assert Q(".045")*a0/(a0-E)<=l
assert Q(".55")*b0/(1-E)<=d
assert 4*(a0*b0-H-b0*E)>m
assert 1-4*h<M<k
tiny=Q(".0008")
assert (a0-tiny)/(1-tiny)>Q(".4990")
assert 4*(a0*b0-H-b0*tiny)>Q(".037")
assert Q(".25")>3*d*d and l>M
cuts=[154,180,210,240,280,320,360,400]
assert cuts[0]==G*m and cuts[-1]==G*M and cuts==sorted(cuts)
main=[(400,100,180,19,4935,5000,i,j) for i,j in zip(cuts,cuts[1:])]
flip=(400,100,19,180,4990,5000,370,400)
assert k*400==180 and l*400==19 and a*G==4935
U=Q(".043387")
with TemporaryDirectory() as folder:
    exe=folder+"/grid"
    subprocess.run(["g++","-std=c++17","-O3",str(P/"focus7_grid.cpp"),"-o",exe],check=True)
    with subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as sp:
        for args in main+[flip]:
            raw=grid(sp,args)
            t=Q(args[4],G)
            j=t*(1-t)
            ceiling=Q(up(profile(args[4])-(j*args[-2]/G)**2/2+max(raw*j,raw/4)))
            print("retained",*args,"psi",raw,"U",up(ceiling))
            assert ceiling<=U
        sp.stdin.close()
        assert sp.wait()==0
assert (1-tiny)**4*U+(1-(1-tiny)**4)/12<Q(".04352")


def stop(x,u,y,v):
    L=(1-x)*(1-y)+k*retreat(x,u,l)+l*retreat(y,v,k)
    r=max(0,d*d-b*b*(1-y*y))
    return d*(M/4+(u*u/4+b*b*v*v)/2)-r*root(r)/3-a*a*max(0,1-l-L)**2/4


fee=Q(".013")
prove_cells(stop,fee)
W=(1-a/2)/4-z*m/2+fee
c=1-E
assert 4*U<W<Q(1,3)
upper=Q(up(c**4*U+E*c**3*W+(1-c**4-4*E*c**3)/12))
assert upper==Q(".043720012416069")<BLO
print("one-vertex",up(W),"all orders",up(upper),"gap >",BLO-upper)

# Beyond all five H43 conditions, yet covered by this all-order comparison.
x,y,d,u,q,w,j,h=map(Q,(".005",".031",".185",".28",".4405",".065",".002",".2401"))
for p,bit in product(map(Q,(".4999",".5001")),[0,1]):
    b=p+bit*Q(".0002")
    a=1-b
    e=x+y
    total=x*d+y*u
    r=((a-e)*p+total-h)/(p-q)-j
    f=h/b+j*(1-q/b)
    low=f-j*(b-q)/w
    hi=a-e-r-j
    assert a0<=a<=b0 and hi>0 and 0<b-q<w and p<=b
    assert d<Q(".55")*b<u<Q(".416")<Q(".44")<q<low<f<p
    assert x<E and e>Q(".035") and 1-low/a<Q(".045")
    assert hi*p+(r+j)*q+total==w*low+(b-w)*f==h
    sig=h-hi*p*p-(r+j)*q*q-x*d*d-y*u*u-w*low*low-(b-w)*f*f
    I=h*(1-p/b)
    D=p*(1-p-h/b)
    assert bool(I)==bool(bit) and 0<D<Q(1,64) and 0<=I<min(D/2,(1-p)*D,(1-p)**2/4)
    assert Q(".007576368")<sig<Q(".007636368")
    assert d<Q(".44")*Q(".497") and x*(Q(".225")-d)>Q("5e-8")
    assert 2*p*h-h+sig>Q(".000048")
    mid=(h-sig)/(2*h)
    assert (x*d*abs(d-mid)+hi*p*abs(p-mid))/2>Q(".000112")
    R=h-4*h*h-sig-(Q(".432585")*(p-2*h))**2/(Q(".432584")*(1-Q(".432584")))
    assert R>Q(".001") and 1-d/p>Q(".54")
    assert (e-Q(".015"))*(Q(".44")-u)>Q(".0006") and 2*e*h-total>Q(".0008")
    assert 2*low-a>Q(".055") and Q(".10")<d
    assert u<Q(".88")*(b-Q(".055")) and u-Q(".047")>Q(".23")
    assert u<(1-Q(23,140))*(b-Q(".0073"))
    assert r>Q(".055")-e and r*(1-q/b)<Q(".90")*b-q
    assert u<Q(".60")*(b-Q(".027"))
    print(("L" if p<Q(".5") else "H")+str(bit)+"L","tails",e,"sigma",sig,"pivot I",I,
          "low-row mass",x,"column cap",1-low/a)
