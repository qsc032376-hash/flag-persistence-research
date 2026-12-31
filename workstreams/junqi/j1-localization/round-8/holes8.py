"""H40 continuous profile certificate. Run with python3 -BS."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("run with assertions enabled")
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"refinement"))
import asymmetric as ac
N,S = ac.N,ac.S
assert N==200 and S==10**6
P = Q(3,4)
R = Q(3,16)


def ratio(a):
    return Q(a*a,(100-a)**2)


def crossing(c):
    """Lower y_star within 10^-8."""
    d=1-3*c/4
    return (1+Q(isqrt(d.numerator*10**16//d.denominator),10**8))/2


def profile(lo,hi,k,l,xx,Y0=None):
    """Equations (5)-(6). Cover intervals of y with rational upper estimates."""
    c=ratio(hi)
    k,l=Q(k,N),Q(l,N)
    lower=crossing(c)
    upper=crossing(ratio(lo))+Q(1,10**8)
    assert not Y0 or Y0<lower
    Y=Y0 or upper
    maximum=0
    least=1
    for i in range(1000):
        u=Q(i,1000)
        if u>=Y:
            break
        v=min(Q(i+1,1000),Y)
        pi=R if v<=P else v*(1-v)
        if u>=P and not Y0:
            x=min(k/lower,l)*u/(u+lower-1)
        else:
            assert pi>R*c
            x=v*min(k/Y,l)*(Y-u)/(pi-R*c)
        maximum=max(maximum,x)
        gap=pi-c*(x/2-x*x/3)-v*min(2*k,1-u)
        least=min(least,gap)
    assert maximum < min(P,1-3*l,Q(xx,N)) and least>0
    print("profile",lo,hi,k,l,Y0 or "crossing","X upper ppm",ac.up(
        maximum.numerator*S,maximum.denominator),"slack ppm >=",int(S*least))


def near_half():
    xmax=Q('.10')*Q(5,2)**2*Q('.51')**2/(4*R)
    ymax=Q('.354')
    assert Q(5,2)**2*Q('.02')<ymax**2
    assert xmax<Q('.7')
    margin=R-xmax/2+xmax*xmax/3-ymax/5
    assert margin>0
    print("profile 49 50 open right, X upper",xmax,"slack >=",margin)


def verify(lo,hi,k,l,ra,rb,xx):
    """Upper envelope of original rates and new vertical replacements."""
    assert 42<=lo<hi<=50 and 0<k<100 and 0<l<100
    assert 0<xx<=150
    ac.reserve(lo,k,*ra)
    ac.reserve(100-hi,l,*rb)
    X=[ac.trim(i,l) for i in range(N)]
    Y=[ac.trim(j,k) for j in range(N)]
    a2,b2=hi**2,(100-lo)**2
    z=lo*(100-lo)
    A,B=[[[0]*N for _ in range(N)] for _ in range(2)]
    for i in range(N):
        for j in range(N):
            u,v=N-1-i,N-1-j
            f=min(X[i]+Y[j], X[i]+ac.strip(j,l,k,u), Y[j]+ac.strip(i,k,l,v),
                  ac.strip(i,k,l,v,2)+ac.strip(j,l,k,u,2))
            H=ac.price_y(j,i,l,k,100-hi,hi,rb[0],ra[0],ra[1],f)
            V=ac.price_y(i,j,k,l,lo,100-lo,ra[0],rb[0],rb[1],f)
            assert 0<=min(H,V)<=max(H,V)<ac.INF
            if i<=xx and (u-2*l)*j<=u*k:
                V=max(V,S)
            A[i][j],B[i][j]=H,V
    # Scale by 2*N^2*S*100^2. Check each incoming edge on both sides.
    p=[[0]*(N+1) for _ in range(N+1)]
    worst=0
    for i in range(N+1):
        for j in range(N+1):
            if i:
                p[i][j]=p[i-1][j]+a2*(2*i-1)*max(A[i-1][max(j-1,0):min(j+1,N)])
            if j:
                p[i][j]=max(p[i][j],p[i][j-1]+b2*(2*j-1)*max(
                    B[r][j-1] for r in range(max(i-1,0),min(i+1,N))))
            if not (i and j and i+j>2):
                continue
            x,y,e=i-1,j-1,min(k,l)
            w=max(S*(N-2*k)*x,S*(N-2*l)*y,
                  S*((N-e)*N-(N-x)*(N-y))-e*N*(X[x]+Y[y]),
                  S*(N-k)*x-k*ac.retreat(x,l),S*(N-l)*y-l*ac.retreat(y,k))
            assert w>0
            worst=max(worst,ac.up(p[i][j]*S,2*z*w))
    assert max(A[0][0],B[0][0])<=2*S
    assert (a2+b2)*S<worst*z*(N-2*max(k,l))
    assert worst<=990000
    print("debit",lo,hi,k,l,ra,rb,xx,"upper ppm",worst)


symmetric=[case for case in ac.CASES if case[2:4]==(20,20)]
assert [x[:2] for x in symmetric]==[(42,43),(43,44),(44,45),(45,46),(46,47),(47,49),(48,50)]
for case in symmetric:
    verify(*case,150)
for lo,y in enumerate([79,79,79,77,70,60,45],42):
    profile(lo,lo+1,20,20,150,Q(y,100))
    cap=8 if lo in (42,48) else (10 if lo<46 else 12)
    profile(lo,lo+1,cap,cap,150)
near_half()

for lo,(k,r,t,v,s) in enumerate([
        (5,194,104,178,29),
        (6,193,101,176,28),
        (6,193,104,174,27),
        (6,193,107,171,25),
        (6,193,110,168,23),
        (6,193,113,165,21)],42):
    verify(lo,lo+1,k,46,(r,t,v),(151,s,150),55)
    profile(lo,lo+1,k,46,55)

for lo,t,v,s in [(43,120,176,28),(44,122,174,26)]:
    verify(lo,lo+1,3,48,(196,t,v),(151,s,150),40)
    profile(lo,lo+1,3,48,40)
# The stated example uses alpha_* < .433.
assert crossing(ratio(Q('43.3')))>Q('.87')
assert Q('.01')+Q('.84')*Q('.02')<Q('.03')
assert Q('.01')+Q('.84')<Q('.87')
print("PASS H40 profile certificate")
