"""Rational verification of the heavy-threshold comparison. No search inputs."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise SystemExit("run with assertions")

R = 10**8
N = 200           # internal radii per orientation
P = 200           # normalized split
V = 500           # edit
KO = Q(1, 10)     # threshold in full units
KC = Q('.107')    # threshold in core units
DM = Q('.007')    # omissions in core units
LO, HI = Q('.432584'), Q('.432585')
HALF = Q(1, 2)

def floor(x):
    return x.numerator // x.denominator

def up(x):
    return -floor(-x)

def sqrt_down(x):
    return Q(isqrt(floor(x*R*R)), R)

def sqrt_up(x):
    return sqrt_down(x) + Q(1, R)

def g(t):
    return t*(1-t)

def trim(z, r):
    # decreasing upper on z times the trim coefficient
    if z*z <= 2*r-r*r:
        return max(Q(1), 1+sqrt_up(1-z*z)-z)
    return 2*z*(1-z)/(z-r+sqrt_down(z*z-2*r+r*r))

def table(l, u):
    # Uniform relative cap r on either side and common trim envelope.
    r = KC/l
    assert 0 < r < 1
    cap = []
    own = Q(0)
    agg = Q(0)
    for i in range(N):
        z = Q(i, N)
        t = z+Q(1, N)
        v = Q(up(trim(z, r)*R), R)
        agg += v/N
        debit = max(0, g(l)*z-DM*(1+v/z)) if i else Q(0)
        own = max(own, (1-2*g(l))*agg-debit)
        # The cap from E <= max(P_a, G_b) y and the two pooling losses.
        classic = up(R*v*(Q(8, 3)-16*z/9 if 4*z <= 3 else 1/z))
        rate = up(R*v/z) if i else 0
        slack = floor(R*max(0, 1-4*t/3)**2)
        cap.append((classic, rate, slack))
    return own, cap

def opposite(al, au, bl, bu, cap):
    # For either orientation, t = x/a, v = y/b.
    total = 0
    gl = Q(3, 16)*bl*bl
    gu = Q(3, 16)*bu*bu
    for j in range(N):
        z = Q(j, N)
        t = Q(j+1, N)
        pl = al*al*g(max(t, Q(3, 4)))
        gb = min(gu, max(gl, pl))
        # Floor every debit, ceil the allowance.
        diff = floor(R*max(0, pl-gb))
        base = floor(R*gb)
        allowance = up(R*au*t*min(KC, au*(1-z)))
        assert allowance > 0
        den = R*allowance
        worst = cap[0][0]
        # On v in [0,1/N], the universal cap R*16/3 need not be
        # active if the bracket is everywhere negative.
        if diff*R+base*cap[0][2] >= den:
            worst = 0
        for classic, rate, slack in cap[1:]:
            if classic <= worst:
                continue
            numer = den - diff*R - base*slack
            if numer > 0:
                cost = min(classic, (rate*numer+den-1)//den)
                worst = max(worst, cost)
        total += (2*j+1)*worst
    return au*au*total/(2*N*N*R)

def chronological_prices():
    values = {}
    for j in range(42, P//2):
        l = Q(j,P)
        u = Q(j+1,P)
        own, cap = table(l, u)
        cost = own + opposite(l, u, 1-u, 1-l, cap) + opposite(1-u, 1-l, l, u, cap)
        values[j] = Q(up(cost*R), R)
    print("Chronology, upper prices (ceilings, units 10^-8)")
    for j in range(42, P//2, 10):
        print("  i =", j, *(int(values[k]*R) for k in range(j, min(j+10, P//2))))
    return values

def ranges():
    assert 4*(Q(1,12)-Q('.04372729')) < Q('.15843')
    assert Q('.23489')-Q('.345')*(HALF-HI) <= Q('.21166')
    assert KO/Q('.94') < KC and KC < Q(1, 8)
    assert Q('.262')-Q('.06') > 2*KO
    assert (Q('.262')-Q('.06'))/Q('.94') > Q('.21')
    # All s>=.152 impossible. Iterate the joint moment inequality.
    for i in range(V//4):
        lo = Q(i, V)
        hi = Q(i+1, V)
        d = hi*hi/5
        E = (1-sqrt_down(1-64*d))/16
        assert E < Q('.05')
        l = HALF-sqrt_up(Q('.25')-Q('.1945')+E)
        assert 0 < l < HALF
        for _ in range(8):
            assert l > 0
            l = HALF-sqrt_up(Q('.25')-Q('.1945')+max(0,(E-d)/(2*l)-E))
        if lo >= Q('.152'):
            assert g(max(HALF-LO, HI-l))+E < lo
            continue
        assert l > Q('.262')
        A = 1-KO-2*E/KO
        assert A > HALF
        for _ in range(6):
            A = 1-KO-2*d/(A*KO)
            assert A > 0
        Z = d/A
        e = Z/KO
        assert e < Q('.06')
        assert Z/(1-e)**2 < DM
        yield lo, hi, A, e, Z

def grade(l, u, e, Z, m, beta):
    c = 1-e
    D = Z/(c*c)
    d = 1-2*l
    t = sqrt_up(d/2)
    allowance = d*t/3
    if beta:
        # Root in A. Its degree to B is at least v.
        v = max(0, 1-u-m/c)
        if v >= t:
            allowance = d*v/2-v**3/3
    else:
        # Root in B. Its degree to A is at least w.
        w = max(0, l-m/c)
        if w > 0:
            allowance = min(allowance, d*D/(2*w))
        allowance -= (1-2*u)*w/2+w**3/3
    root = g(u)+allowance+D
    assert root <= Q(1, 3)
    return Q('.15843')-c**3*(Q(1, 3)-root)

def cell(j, price, lo, hi, A, e, Z):
    l = Q(j, P)
    u = Q(j+1, P)
    t0 = max(0, LO-u, l-HI)
    t1 = max(HI-l, u-LO)
    if lo > g(t1)+(1-l)*e or hi+(1-l)*e < g(t0):
        return None
    slope = Q('.23367') if u<=LO else Q('.23489')-Q('.345')*t1
    r = max(Q('.23489'), slope/(1-t0)**2)
    worst = (price+2*hi*r)/A
    info = ('ordinary',)
    for w in range(4,20):
        m0,m1 = Q(w,40),Q(w+1,40)
        assert m0>=KO
        charge = min(m0*(1-m0-2*e),m1*(1-m1-2*e))
        assert charge > 0
        for beta in [0,1]:
            if t0 < e:
                edit = 1-l
            elif u<=LO:
                edit = m1 + ((1-2*t0)*u if beta==0 else -(1-2*t1)*(1-u))
            elif l>=HI:
                edit = m1 + ((1-2*t0)*(1-l) if beta==1 else -(1-2*t1)*l)
            else:
                raise AssertionError
            L = grade(l,u,e,Z,m1,beta)
            claim = (L+2*r*max(hi*edit,lo*(1-e)**4*edit)+4*hi**2*r)/charge
            if claim > worst:
                worst = claim
                info = ('heavy', beta, w)
    return r-worst/5, info

def certify(prices):
    least = None
    active = 0
    for i,interval in enumerate(ranges()):
        for j,v in prices.items():
            outcome = cell(j, v, *interval)
            if outcome is not None:
                active += 1
                score, info = outcome
                if least is None or score < least[0]:
                    least = (score, i, j, info)
    val,i,j,info = least
    print("Closed edit × split cells tested:",active)
    print("Minimum lower coefficient (floor, unit 10^-8):",floor(val*R))
    print("Weakest cell (s,p) indices:",i,j,"active term",info)
    assert val > Q(".005") and active == 707 and floor(val*R)==567604

if __name__ == '__main__':
    certify(chronological_prices())
