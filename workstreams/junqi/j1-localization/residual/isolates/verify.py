"""Exact dyadic cover of all bicliques with isolated vertices."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise SystemExit("run with assertions enabled")

A = F(".43258404247009")
B = F(".43258404247010")
PEAK = F(".04372729422144")
K = F(".2116")
PRICE = F(1, 50)
ONE = F(1)
ZERO = F(0)
counts = Counter()
calls = Counter()


def sqrt_floor(t):
    return F(isqrt((10**24*t)//1), 10**12)


def cubic(a, b, y, r):
    # a+b*w-y*w^2/2+w^3/3 on 0<=w<=r.
    if a < 0:
        return False
    if b >= 3*y*y/16:
        return True
    end = a+r*(b-r*(y/2-r/3))
    if end < 0:
        return False
    if 4*r <= 3*y or r*(y-r) >= b:
        return True
    # Direct Bernstein coefficients, using f and f' at both ends.
    step = r/8
    right = ZERO
    for _ in range(8):
        left, right = right, right+step
        for t, sign in [(left, 1), (right, -1)]:
            v = a+t*(b-t*(y/2-t/3))
            if v < 0 or 3*v+sign*step*(b-t*(y-t)) < 0:
                return False
    return True


def simple(x, X, e, E, y, Y):
    # Absolute target edit <= |x-alpha| + e*x, and always <=1/4.
    s = min(F(1,4), max(B-x, X-A)+E*X)
    c = 1-E
    coeff = PEAK*(1+c+c*c+c**3)-X*Y*(1+Y)/2
    d = max(ZERO, x-B*(1-e), A*c-X)
    return min(e*coeff, E*coeff) + K*c*c*d*d >= PRICE*s*s


def joint(x, X, e, E, y, Y):
    if x < F(1,3) or y <= 0 or E >= (1-X)/2 or E <= 0:
        return False
    # r solves x*r >= Y^2/2 + (Y-r)^2, on the smaller-root branch.
    rad = x*x+4*x*Y-2*Y*Y
    r = Y-(sqrt_floor(rad)-x)/2
    V = Y-r
    b = 1-X
    G, g = 3*X*X/16, 3*x*x/16
    z = (b+sqrt_floor(b*b-4*G))/2
    if not (0 < r < y and r+E <= z <= b and x*r >= Y*Y/2+V*V):
        return False
    if r*(y-r) < E*X or r*r*(y/2-r/3) < E*Y*Y/2:
        return False
    if 8*E*V > 3*x*x:
        return False
    def initial(w):
        return b*(z*z-w*w)/2-(z**3-w**3)/3-G*(z-w)
    L = min(initial(e), initial(E))
    if L < 0:
        return False
    I = max(ZERO, Y-L/(E*Y))
    if I > x:
        return False
    if not cubic(L-E*Y*Y/2, g, Y, r):
        return False
    if not cubic(max(ZERO, L-E*Y*Y), g+e*(x-I), Y, r):
        return False
    # (d+xe)^2 <= 6d^2+6(xe)^2/5.
    coeff = (F(1,2)-6*PRICE/5)*x*x+x*e/6-E*E/4-2*V**3/(3*x)
    diff = max(ZERO, x-B, A-X)
    return (coeff > 0 and coeff*e*e+(K-6*PRICE)*diff*diff >= E*Y*I*I/2)


def check(x, X, e, E, depth):
    if 2*x+e > 1:
        counts['outside'] += 1
        return
    X, E = min(X,(1-e)/2), min(E,1-2*x)
    Y, y = 1-x-e, max(x,1-X-E)
    if simple(x, X, e, E, y, Y):
        counts['contact'] += 1
    elif joint(x, X, e, E, y, Y):
        counts['joint'] += 1
    else:
        assert depth < 40, (x, X, e, E)
        if X-x >= E-e:
            mid = (x+X)/2
            check(x, mid, e, E, depth+1)
            check(mid, X, e, E, depth+1)
        else:
            mid = (e+E)/2
            check(x, X, e, mid, depth+1)
            check(x, X, mid, E, depth+1)
        return
    calls[depth] += 1


if __name__ == '__main__':
    check(ZERO, F(1,2), ZERO, ONE, 0)
    print('closed cells', dict(sorted(counts.items())), 'maximum depth', max(calls))
    print('global prescribed edit coefficient', PRICE)
