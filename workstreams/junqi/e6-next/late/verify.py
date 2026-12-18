"""Continuous late-time inequalities. No optimization tools or search."""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("enable assertions")

A = 10**18
S, N = 10**10, 100000
assert S % N == S % 10**6 == 0
# Each density anchor is a fixed rational, with denominator 10^13.
ANCHORS = {
    0: 10000000000000, 7500: 10300260727268, 9000: 10360447658781,
    9870: 10395388292472, 9930: 10397798937826, 10500: 10420706453627,
    11000: 10440810606038, 11500: 10460924378527, 12000: 10481048173269,
    12250: 10491113954032, 12500: 10501182390133, 12750: 10511253531209,
    13000: 10521327426761, 13250: 10531404126160, 13500: 10541483678648,
    13750: 10551566133337, 14000: 10561651539218, 15000: 10602023650216,
    16000: 10642446868600,
}
# Additional endpoints use the same valid rule u = 1+4 delta.
for d in range(9500, 15000, 100):
    ANCHORS.setdefault(d, 10**13 + d*4*10**7)
BINS = sorted(set(ANCHORS)-{0})

def atan(x, n):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))


def T(u):
    return (u**4-u*u+2*u)/(2*(1+u*u)**2)


def E(u):
    return u/(1+u*u)**2


def early(delta):
    cap = F(1,4)-F(delta,10**6)
    u = F(ANCHORS[delta], 10**13)
    assert 1 <= u < 2
    pi = 16*atan(F(1,5),21)-4*atan(F(1,239),8)
    integral = (3*u**7+11*u**5-43*u**3+48*u*u-3*u)/(96*(1+u*u)**4)
    v = cap*T(u)-cap*cap/2-integral+(pi/4-atan((u-1)/(u+1),20))/32
    return int(-(-A*v//1))


def lines(delta, focus):
    # A line yields (slope numerator, intercept numerator) in S^-1, S^-2.
    d = delta*(S//10**6)
    if focus:
        assert delta == 9930
        h = 24007*(S//100000)
        variance = h*S-4*h*h-7576368*(S*S//10**9)
        assert variance > 0
    step = S//N
    for Z in range(step, 36*S//100+1, step):
        z = Z-step
        # K = 2 sqrt((1-Z)/Z) - 2 (downward).
        k = 2*isqrt((S-Z)*S*S//Z)-2*S
        if z:
            t = min(S//2-Z//4-((d*S+z-1)//z),
                    4*z*z*(S-Z)//(d*S+4*z*z))
            if focus:
                # Variance in S^-2, cost in S^-1. Both square roots rounded up.
                cost = (isqrt(variance*Z//(S-Z))+2)//2
                tv = min(2*h-isqrt(variance*(S-z)//z)-1,
                         4*z*z*(S-Z)//(cost*S+4*z*z))
                t = max(t,tv)
            if t*t >= Z*(S-Z) and t>0:
                k = max(k, (S-Z)*S//t+t*S//Z-2*S)
        assert k>0
        slope = (S*S+k-1)//k
        yield slope, -slope*z


def upper_nodes(delta, focus, mus):
    # Queries in increasing order. A line left behind by a larger slope
    # can never overtake it at a later query. No real-valued intersections.
    data = sorted(lines(delta, focus))
    assert len(data)==36*N//100
    stack = []
    for a, b in data:
        if stack and a == stack[-1][0]:
            assert b >= stack[-1][1]
            stack.pop()
        while len(stack)>=2:
            e,f = stack[-2]
            c,d = stack[-1]
            if (f-d)*(a-c) < (d-b)*(c-e):
                break
            stack.pop()
        stack.append((a,b))
    pos = 0
    result = []
    for m in reversed(mus):
        w = int(-(-S*m//1))
        while pos+1<len(stack):
            a,b = stack[pos]
            c,d = stack[pos+1]
            if a*w+b > c*w+d:
                break
            pos += 1
        a,b = stack[pos]
        result.append(F(a*w+b, S*S))
    return result[::-1]


def discount(delta, focus=False):
    nodes = [2+F(j,40) for j in range(241)]
    mus = [1-2*T(u) for u in nodes]
    assert mus[0] == F('.36') and mus[-1] > 0
    data = upper_nodes(delta, focus, mus)
    gaps = []
    for i in range(len(nodes)-1):
        u = (nodes[i]+nodes[i+1])/2
        # Tangent in mu, use the smaller of the two endpoint gaps.
        gap = min(E(u)+(mus[k]-(1-2*T(u)))/(2*(u-1))-data[k]
                  for k in (i,i+1))
        gaps.append(int(max(0, gap)*(mus[i]-mus[i+1])*A/2))
    print('focus' if focus else 'global', delta, 'gaps/1e-18', *gaps)
    return sum(gaps)


def replay():
    focus = early(9870)-discount(9930, True)
    lower = 0
    result = []
    for d in BINS:
        debit = discount(d)
        result.append((lower, d, debit, early(lower)-debit))
        lower = d
    result.append((lower,250000,0,early(lower)))
    print('delta boundaries /1e-6, early upper, late debit, combined upper /1e-18')
    for l,r,debit,upper in result:
        print(l,r,upper+debit,debit,upper)
    whole = max(x[-1] for x in result)
    print("global upper /1e-18",whole)
    print("focused upper /1e-18",focus)
    assert F(whole,A) < F('.045274153081277290')
    assert F(focus,A) < F('.045249207802770194')


if __name__ == '__main__':
    replay()
