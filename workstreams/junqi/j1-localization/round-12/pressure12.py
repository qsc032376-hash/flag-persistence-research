"""Exact H61 checks for the two upper bands and the rank incidence laws."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("assertions required")


def two_components():
    # Computations over Q[s]/(s^2-2). Each pair represents x+y*s.
    def add(*values):
        return tuple(sum(z) for z in zip(*values))

    def mul(*values):
        x, y = Q(1), Q(0)
        for a, b in values:
            x, y = a*x+2*b*y, a*y+b*x
        return x, y

    def scale(t, value):
        return mul((t,0), value)

    def bound(value):
        x, y = value
        lo, hi = Q("1.4142135623730950"), Q("1.4142135623730951")
        assert lo*lo < 2 < hi*hi
        return tuple(sorted((x+y*lo, x+y*hi)))

    a, b = (Q(1,2), -Q(1,4)), (0, Q(1,4))
    c, q = Q(1,2), Q(1,64)
    h = add(mul(a,a), mul(b,b))
    old = add(scale(c,mul(h,h)), mul(a,a,b,b), scale(2,mul(a,a,a,b)))
    assert old == (q,0)
    assert add(mul(a,h),mul(a,b,b),scale(3,mul(a,a,b))) == (4*q,0)
    assert add(mul(b,h),mul(a,a,add(a,b))) == (4*q,0)
    x = mul(a,a,a,b)
    lo, hi = bound(x)
    eps, lam = Q(".007"), Q(1,50)
    assert x == (-Q(7,64), Q(5,64))
    assert 0 < lo < hi and 16*hi < 3*eps
    t = lam/(1-2*lam)
    assert t == Q(1,48)
    penalty = (1-2*lam)*(6*(t*c)**2 + 4*(t*c)**3 + (t*c)**4)
    assert 1+penalty == (1-2*lam)*(1+t*c)**4
    assert (lam*(1-eps)-eps)*lo > q*penalty
    z = 1+t
    norm = (1+c*t)**4
    old_tilted = add(scale(z*z*c,mul(h,h)), scale(z*(z*z+1)*c,mul(a,a,b,b)),
                     scale(2*z*z,x))
    delta = scale(z*z*(z*(1-eps)-1),x)
    assert bound(old_tilted)[1] < norm*q
    gain_low, gain_high = bound(scale(1/norm, add(old_tilted,delta,(-norm*q,0))))
    assert 0 < gain_low < gain_high
    print("two-component trial q", q, "all roots", 4*q)
    print("H54 coarse test slack at least", 3*eps-16*hi, "per y")
    print("H61 tilted excess lower", (lam*(1-eps)-eps)*lo-q*penalty)
    print("normalized gain", gain_low, gain_high)


def regression():
    # Integer cells (k-1,k). Two source and two request events. Each conflict
    # uses the largest permissible common deadline for the pair of intervals.
    w = 3
    intervals = [set()]+[set(range(i+1,j+1)) for i in range(w) for j in range(i+1,w+1)]

    def neighbors(src,dst):
        return {(i,s): [(j,t) for j,J in enumerate(dst) for t in J
                        if max(s,t) <= min(max(I),max(J))]
                for i,I in enumerate(src) for s in I}

    def match(graph, cap):
        claimed = {}

        def aug(x,seen):
            for y in graph[x]:
                for j in range(cap(1,y)):
                    slot = (y,j)
                    if slot in seen:
                        continue
                    seen.add(slot)
                    if slot not in claimed or aug(claimed[slot],seen):
                        claimed[slot] = x
                        return True
            return False

        return sum(aug(i,set()) for i in graph for j in range(cap(0,i)))

    def profile(events):
        return tuple(sum(k in I for I in events) for k in range(1,w+1))

    counter = eligible = tested = weighted = 0
    for pair in product(intervals,repeat=4):
        src,dst = pair[:2],pair[2:]
        X,Y = profile(src),profile(dst)
        m,y = sum(X),sum(Y)
        if not m:
            continue
        support = sum(bool(I) for I in pair)
        omega = sum(map(min,X,Y))
        graph = neighbors(src,dst)
        if match(graph,lambda *_: 1)<m:
            if not omega and y>=m:
                counter+=1
            continue
        assert 2*w*support*omega>=m*m and y>=m
        eligible+=1
        # The conditional law takes endpoint values 0, 1/2, 1.
        for v in product(range(3),repeat=w):
            leakage2 = sum(x*n+b*(2-n) for x,b,n in zip(X,Y,v))
            twice_root = sum(x*(4+n)-b*(2+n) for x,b,n in zip(X,Y,v))
            assert leakage2>=2*omega and twice_root == leakage2-4*(y-m)
            tested+=1
        # Weighted unit clones and exhaustive Hall sets on selected cases.
        if eligible%13==1:
            def cap(side,slot):
                return (6 if side==0 else 4) + (slot[1]-1)
            supply = sum(cap(0,i) for i in graph)
            saving = 0
            for mask in product((0,1),repeat=m):
                X0 = [i for i,take in zip(graph,mask) if take]
                Y0 = {j for i in X0 for j in graph[i]}
                saving = max(saving,sum(cap(0,i) for i in X0)-sum(cap(1,j) for j in Y0))
            assert supply - match(graph,cap) == saving
            weighted+=1
    assert min(counter,eligible,weighted)>0
    print("saturated incidence models",eligible,"conditional laws",tested,
          "weighted clone checks",weighted)
    print("unsaturated with disjoint times and y>=m",counter)


def joint():
    lam = Q(1,2500)
    t = lam/(1-2*lam)
    fee = (1-2*lam)*(6*t**2+4*t**3+t**4)
    alpha, A = Q(1,40000), 1+3*lam
    margin = Q(".12")*lam-Q(3,32)*fee/Q(".004")
    assert margin > alpha
    for wD,S in ((Q(1,128),Q(1,2)),(Q(1,64),Q(15,32))):
        assert 4*((alpha/64)**2+32*wD*S*A**2)<1
    print("H59 joint margin lower",margin,"linear rate",alpha/4)
    assert alpha**2+A**2/2<1
    assert alpha/250 == Q("1e-7")
    assert alpha**3/(4*250**2)==Q(1,16*10**18)
    print("fixed gap times N",alpha/250,"packing fraction times N^2",alpha**3/(4*250**2))
    assert max(2*A*alpha**2,alpha**2+A**2*(1+A),A*(1+A)*(2+alpha/2))<5
    gap = alpha/(250*(1+A))
    fraction = alpha**3/(120*250**2)
    assert gap == Q(1,20012000)
    assert fraction == Q(1,480*10**18)
    print("six-resource gap times N",gap,"packing fraction times N^2",fraction)


if __name__=="__main__":
    assert 2*Q(".04372729")>Q(2,64)
    assert 1/(2*Q(3,32))==16*Q(1,3)
    assert 3+2+Q(4,9)+Q(1,27)<Q(11,2)
    theta, w, alpha, gamma = Q(".004"), Q(".0328"), Q(".12"), Q(1,50000)
    assert theta/w>alpha>2*gamma
    assert (alpha-2*gamma)**2>Q(11,2)**2*Q(3,32)*gamma/theta
    joint()
    two_components()
    regression()
    print("PASS H61 comparison and rank occupancy regressions")
