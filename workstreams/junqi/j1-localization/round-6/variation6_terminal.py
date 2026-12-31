"""Exact continuous enclosures for joint terminal-edge stationarity."""
from fractions import Fraction as Q
from math import isqrt
from itertools import combinations, permutations


if not __debug__:
    raise RuntimeError("assertions required")


BM = Q(".04372729422144104836")
Q4 = 4*BM
N = 10**15
# Smaller relative degree in thousandths, uncovered and live mass in millionths.
TABLE = (
    (437,250,90),(440,2000,190),(450,9000,150),(460,15000,400),
    (470,20000,900),(480,28000,500),(490,35000,300),
    (495,38000,300),(500,40000,500),
    (450,0,3000),(460,0,5000),(470,10000,3800),
    (480,20000,2700),(490,30000,1600),(500,0,10000)
)


STRONG = (
    (437,500,20),(440,3000,40),(450,11000,150),(460,19500,120),
    (470,28000,80),(480,36000,80),(490,43000,180),(495,47000,120),
    (500,50000,150),
)


def frontier(x):
    assert x >= 0
    x = min(Q(1), x)
    return min(Q(isqrt(x.numerator*N*N//x.denominator),N),x*(2-x))


def certify(i,j,k,charge=Q(0)):
    # r = a / (a+b), e=1-a-b, reduced clock notation from ZERO_DEFECT.
    queue = [(Q(i,1000),Q(1,2),Q(0),Q(j,10**6),0)]
    L = Q(k,10**6)
    n = depth = 0
    margin = Q(1)
    while queue:
        l,r,s,t,d = queue.pop()
        a,A = l*(1-t),r*(1-s)
        b,B = (1-r)*(1-t),(1-l)*(1-s)
        assert min(a,b) > 0 and max(A,B) <= Q(".563")
        if charge:
            assert e_feasible(a,b,t,L)
        # M_a=a(1-b^2)/2-a^3/3 increases in a, decreases in b.
        assert Q(1,2)-Q(".563")**2*Q(3,2)>0
        M = A*(1-b*b)/2-A**3/3
        J = B*(1-a*a)/2-B**3/3
        ok = True
        gap = Q(1)
        for w in (0,1):
            # p = w*e, p'=(1-w)*e
            X = 2*(Q4-M-w*t*(Q(".25")-charge*a*a)-L*(1-a-w*s))/(A*B*B)
            Y = 2*(Q4-J-(1-w)*t*(Q(".25")-charge*b*b)-L*(1-b-(1-w)*s))/(B*A*A)
            if min(X,Y) < 0:
                ok = False
                break
            gap = min(gap,Y+frontier(X)-1)
        if ok and gap>0:
            margin = min(margin,gap)
            n += 1
            depth = max(depth,d)
            continue
        assert d<34, (i,j,k,l,r,s,t)
        if r-l>t-s:
            m = (l+r)/2
            queue.extend([(l,m,s,t,d+1),(m,r,s,t,d+1)])
        else:
            m = (s+t)/2
            queue.extend([(l,r,s,m,d+1),(l,r,m,t,d+1)])
    assert margin*N >= 1
    print(i,j,k,n,depth,int(margin*N))


def e_feasible(a,b,t,L):
    return (min(a,b)>=Q(".40") and t <= Q(".05")
            and Q(".25")-Q(".15")*Q(".563")**2 > L)


def check_price():
    # Weighted square and tangent bounds for v >= .4, v between .2 and .4,
    # and v below .2. Coefficient .269 = .538/2.
    c = Q(".269")
    k = Q(".5")*c/(Q(".5")+c)
    cut = Q(".4")
    goal = Q(".15")
    assert c < 4*BM/(1-8*BM)
    assert k*Q("1.6")/(k+Q("1.6")) > goal
    m = Q(".5")*Q(".8")/(Q(".5")+Q(".8"))
    assert m/(m+c)>cut
    assert m*(1-cut)**2+c*cut**2>goal
    assert Q(4,9)*Q(".8")-Q(4,9)**2/2-Q(8,81)>goal
    assert 4*Q(".8")**3/3 > goal
    print("residual contact debit at least 3/20 times squared endpoint degree")


def check_paths():
    cnt = 0
    for n,m in [(1,1),(2,5),(4,3),(6,6)]:
        for wrd in combinations(range(n+m),n):
            x=y=0
            r=s=Q(0)
            for k in range(n+m):
                if k in wrd:
                    x += 1
                    r += Q(y*y,n*m*m)
                else:
                    y += 1
                    s += Q(x*x,m*n*n)
            assert (1-s)**2 >= r or s <= (1-r)**2
            cnt+=1
    print("staircase controls",cnt)


def check_tie():
    # Split a tied contact group, with a_B/y = 1/3 and c_B/z = 3/4.
    # Compare all cross-copy pairs for every service order on four copies.
    n = 4
    for perm in permutations(range(n)):
        for split in (False,True):
            schedule = []
            for g in ([0,1] if split else [None]):
                for i in perm:
                    for j in ([g] if split else [0,1]):
                        schedule.append((i,j))
            total=0
            live=[3]*n
            for i,j in schedule:
                total += (3 if j==0 else 1)*sum(v for k,v in enumerate(live) if k!=i)
                live[i] -= 1 if j==0 else 2
            if split:
                assert Q(total,n*(n-1)) == Q(3*4+3*3-1*4,2)
            else:
                # On an entire block the cross-copy events count the untouched
                # copies only. The ordering inside a copy is irrelevant.
                assert Q(total,n*(n-1)) == 6
    print("24 copy orders, normalized split gain",Q(3*3-1*4,2))


if __name__=="__main__":
    check_tie()
    check_paths()
    print("r_permille e_ppm L_ppm leaves depth margin_floor_e15")
    for row in TABLE:
        certify(*row)
    check_price()
    for row in STRONG:
        certify(*row,Q(".15"))
