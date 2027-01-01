"""H56. Integer advance potential and independent exact scalar implications."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import inspect
import sys

if not __debug__:
    raise RuntimeError("assertions required")

N, S = 200, 10**6
K = 4  # relative cap K/N
INF = 10**12
LAG = ((40,178), (60,150))
R = 192


def up(a,b):
    assert a>=0 and b>0
    return (a+b-1)//b


def trim(i):
    if not i:
        return INF
    d = (N-K)**2+i*i-N*N
    if d <= 0:
        return up((2*N-i)*S, i)
    return up(S*(i-K)-isqrt(S*S*d),K)


def strip(i,v,d):
    if i>K and v*(i-K)>=d*K*(i+K):
        return 0
    if v>=2*d*K:
        return S
    m = v-d*K
    if m<=0:
        return INF
    return up((m*m+(d*K)**2)*S,2*m*d*K)


def rates(i,j):
    x,y = (i,j)
    u,v = (N-1-i,N-1-j)
    C,D = trim(i),trim(j)
    fee = min(C+D,C+strip(y,u,1),D+strip(x,v,1),
              strip(x,v,2)+strip(y,u,2))
    def at(a,b,i,j,t):
        # Advancing index i. Reserve through t, with the opposite
        # clock j already ahead. Opposite priority at least that of b.
        if i<t and j>=R:
            assert strip(j,N-i-1,1) == 0
            return 0
        if strip(i,N-j-1,1)>0:
            return fee
        p = max(0,3*N//4-j-2)
        J = 0 if i<R else max(0,3*b*b*N*N-16*a*a*i*(N-i))
        cap = min(K,N-i)
        cost = 48*a*a*(i+1)*cap
        split = 2*b*b*p*p
        retreat = K*trim(j) if j*j>2*K*N-K*K else INF
        if cost<=split or (retreat<INF and cost*retreat<=split*j*S):
            return 0
        upper = cost*min((j+1)*S,retreat)
        paid = (split*j+(3*J*p)//8)*S
        assert upper>0 and (paid>=upper or fee<INF)
        return up(fee*max(0,upper-paid),upper)
    row = at(44,56,x,y,LAG[0][0])
    col = at(57,43,y,x,LAG[1][0])
    assert max(row,col)<INF
    return row,col


def potential():
    for (t,v),a in zip(LAG,(43,56)):
        def ant(j):
            y = Q(j,N)
            return 3*y/16-Q((100-a)**2,a**2)*(y*y/2-y**3/3)
        assert 16*(100-a)**2*v*(N-v)<=3*a*a*N*N
        assert (Q('.74')-Q(t,N))*(ant(R)-ant(v))/8>Q(K,N)*Q(t,N)**3/3
    cells = [[rates(i,j) for j in range(N)] for i in range(N)]
    def fees(i,j,r):
        return cells[max(0,min(N-1,i))][max(0,min(N-1,j))][r]
    prev = [0]*(N+1)
    high = 0
    for i in range(N+1):
        row = [0]*(N+1)
        for j in range(N+1):
            if j:
                c = max(fees(i-1,j-1,1),fees(i,j-1,1))
                row[j] = row[j-1]+57**2*(2*j-1)*c
            if i:
                c = max(fees(i-1,j-1,0),fees(i-1,j,0))
                row[j] = max(row[j],prev[j]+44**2*(2*i-1)*c)
            if i and j and max(i,j)>1:
                # Only the elementary, one-side active estimate for dead mass.
                charge = 2*43*57*(N-2*K)*max(i-1,j-1)*S
                ratio = up(row[j]*S,charge)
                if ratio > high:
                    high,where = ratio,(i,j)
        prev = row
    assert max(cells[0][0])<=2*S
    assert 1000*(44**2+57**2)<685*43*57*(N-2*K)
    print("maximum advance fee in ppm",high,"at",where,flush=True)
    return cells,high



def second_reader(cells):
    # Reuse the upstream directional implementation after the J multiplier
    # and the single-cell safety margin for the comparator's enlarged side.
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"refinement"))
    import asymmetric as base
    assert (base.N,base.S,base.INF)==(N,S,INF)
    src = inspect.getsource(base.price_y)
    for left,right in [("3*N//4-i-1","3*N//4-i-2"),
                       ("16*a*a*p*p","2*a*a*p*p"),
                       ("3*p*J","(3*p*J)//8")]:
        assert src.count(left)==1
        src = src.replace(left,right)
    env = vars(base).copy()
    exec(src,env)
    fee_y = env["price_y"]
    for i in range(N):
        for j in range(N):
            U,V = N-1-i,N-1-j
            X,Y = base.trim(i,K),base.trim(j,K)
            x,y = (i,K,K,V),(j,K,K,U)
            fair = min(X+Y,Y+base.strip(*x),X+base.strip(*y),
                       base.strip(*x,2)+base.strip(*y,2))
            a = fee_y(j,i,K,K,56,44,R,R,40,fair)
            b = fee_y(i,j,K,K,43,57,R,R,60,fair)
            assert (a,b)==cells[i][j]
    print("R2 cross-check on",N**2,"signed-history cells and both directions")

def check():
    u,U,b,B = Q('.432'),Q('.433'),Q('.567'),Q('.568')
    z,Z,r,e = Q('.244'),Q('.25'),Q('.02'),Q('1e-6')
    assert Q('.01999')<r==Q(K,N)
    assert U<B and U*(1-U-e)>u*(1-u-e)>Q('.43')*Q('.57')>z
    assert (1-r)*u*(1-u-e)==Q('.24046805664')>Q('.24013')
    assert e/b<1/Q(N)
    # Receipts for internal events.
    assert (U**2+B**2)/2<Q('.256') and (U**2+B**2)/(2*(1-2*r)**2)<Q('.278')
    assert r<Q('.05') and B+(Q('.20')*Q('.278')+Q('.001')*Q('.05'))/z < Q('.80')
    assert Q(1,8)+Q('.8')+Q('.05')<1

    # Early priority gap and splitting.
    def primitive(t):
        return b**2*(t**2/2-t**3/3)-3*U**2*t/16
    assert b**2*Q('.87')*Q('.13')>3*U**2/16
    assert primitive(Q('.87'))-primitive(Q('.85'))>Q('.00007')
    assert primitive(Q('.87'))-primitive(Q('.75'))>Q('.00165')
    assert e/Q('.00007')<Q('.015') and e/Q('.00165')<Q('.00061')
    assert Q('.851')<1 and Q('.85')+e/b<Q('.87')
    splitting = 3/(u**2*(Q('.75')-Q('.015'))**2)
    xarea = (Q('.00061')**2+Q('.25')**2*Q('.015')**2)/2+e*splitting
    assert B*(Q(1,2)+e*splitting+Q('.15')**2/2)<Q('.291')
    assert Q('.05')*b**2*((Q('.20')-Q('.015'))**2-Q('.15')**2)/2>e
    costB = 2*e/(b*(Q('.27')-Q('.015')+Q('.15')))
    assert r*(Q('.15')+r)/(Q('.15')-r)<Q('.03')
    assert Q('.03')/Q('.97') < Q('.42')/(u-Q('.42'))==35
    err = 35*(B*xarea+costB)
    assert err < Q('.00108')
    print("early error integral upper",err)
    assert Q('.00108')/Q('.045')+B*Q('.045')/2<Q('.037')
    assert Q('.00108')/Q('.015')+B*Q('.015')/2<Q('.077')
    assert B*Q('.27')+Q('.037')<Q('.191') and b*Q('.35')-Q('.037')>B-u
    def lower(s,cost):
        return Q('.42')*s+b*(Q('.85')-Q('.85')**2/2-s**2/2)-cost*s-Q('.00108')-Q('.42')*r
    lo = min(Q('.42')*Q('.835'),lower(Q('.27'),Q('.037')),lower(Q('.805'),Q('.037')),
             lower(Q('.805'),Q('.077')),lower(Q('.835'),Q('.077')))
    print("large withheld price including padding lower",lo)
    assert lo>Q('.349') and (Q('.349')-Q('.291'))*z>(Q('.278')+Q('.001'))*Q('.05')
    assert (1-r)*u>Q('.42') and U-Q('.42')<Q('.05')
    assert Q('.20')*Q('.05')/z+r<Q('.27') and U*r/Q('.20')+Q('.90')<1
    assert Q('.90')*Q('.20')*((1-r)*u-Q('.191')-Q('.10'))>Q('.278')*Q('.27')**2+Q('.001')
    assert Q('.84')*b*z/(2*Q('.20'))>Q('.278')

    # Imbalanced residual tails
    assert (u-B*Q('.03'))**2>Q('.35')*Z
    assert Q('1.03')*Q('.1') < u/4
    assert Q('.97')*(b-Q('.1'))-Q('1.03')*U >= Q('.007')
    assert Q('.097')*(b-Q('.097'))-3*U**2/16>Q('.007')*B
    assert Q('.03')**2*Q('.007')>Q('6e-6')
    assert e/Q('6e-6')<Q('.17')

    # Late live strip, scalar occupancy charges
    assert 2*B*r/u<Q('.06')
    assert (2/Q('.15')-1)+(2/Q('.01')-1)<213
    assert 213**2*4*Q('.35')/(Q('.63')**2*z)<820**2
    assert (Q('.02')*Z/(Q('.98')*u))**2*2/Q('.63')<Q('.022')**2
    assert Q('.022')**2*r/(4*Q('.05'))<Q('.00005')
    assert (5+820)*e+Q('.05')<Q('.051')
    assert Q('.685')+Q('.051')+Q('.20')<1
    assert u*(12)/4>Q('1.06') and Q('.15')*b/4>e
    assert Q('1.06')*72*U*Z<9
    jcost = e*B/Q('.00007')+Q('.17')+3*e*(Q('1.06')*U+r*B/Q('.98'))/(u**2*(Q('.75')-Q('.02'))**2)
    assert jcost<Q('.20')
    print("small-loss residual J coefficient upper",jcost)
    assert u**2/2-9*e-Q('.00005')>Q('.0932')
    assert Q('.0932')-Q('.256')/4-Q('.025')-Q('.025')**2/2>Q('.003')
    assert Q('.0932')-Q('.05')-Q('.05')**2/2>Q('.041')
    assert Q('.568')+e<Q('.569') and U+e<Q('.569')
    assert Q('.009')*Q('.569')**2<Q('.003') and Q('.010')*Q('.569')<Q('.006') and Q('.018')*Q('.569')<Q('.407')
    assert Q('.001')-(1+1+Q('.025')+Q('.05')/2)*e>Q('.000997')
    assert (Q('.569')-Q('.407'))+max(Q('.569')**2/2,Q('.569')*Q('.407'))<Q('.394')<Q('.000997')*Q('.0004')/e
    print("PASS H56 charges, exterior and concentrated-tail implications")


if __name__=="__main__":
    cells, maximum = potential()
    assert maximum <= 685000
    second_reader(cells)
    check()
