"""Fixed closed rectangular cover. No feasible-order or parameter search."""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("enable assertions")

S = 10**10
A = 10**18
BASE = F('.04372729422144104836')
PI = F('3.141592653589794')


def atan(x, n):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))


def down(value):
    return int(value*S//1)


def up(value):
    return -down(-value)


def static(u):
    return u/(1+u*u)**2, (u**4-u*u+2*u)/(2*(1+u*u)**2)


def bounds(a, j, count):
    b = 1-a
    x, X = a*j/count, a*(j+1)/count
    t = a-x
    v = a*a-x*x
    r = isqrt(int(v*S*S//1))
    lo, hi = F(r, S), min(a, F(r+1, S))
    assert lo**2 <= v <= hi**2
    if j == 0:
        c = 1/a
    else:
        assert lo > t
        c = max(1/a, 2*t/(lo-t))
    C = max(1/a, 2*hi/(b+2*(a-hi)))
    w = max(t, hi-C*(a-hi))
    lines = []
    for base, slope, k in ((t, c, 1/c), (t, c, min(a, b/(2*t))),
                           (t, c, a), (w, C, min(1/C, b/(2*w)))):
        assert 0 <= k <= a and slope >= 1/a
        intercept = a*b + X*X/2 + k*b*base + max(0, 1-2*base*k/b)*b*b/2
        lines.append((intercept, max(0, k*slope-1), down(k)))
    return b*t, max(c, (1-2*t)/(a-b)), lines


def certificate(a, nx, nv, step):
    z = a*(1-a)
    points = [static(1+F(j, nv)) for j in range(nv+1)]
    strips = [(down(lo), down(hi-lo), down(T), hi, lo)
              for (hi, T), (lo, _) in zip(points, points[1:])]
    rows = [bounds(a, j, nx) for j in range(nx)]
    h = F(3, 16)
    print("a", a, "radius cells", nx, "level strips", nv)
    print("h_lower h_upper inside_debit/1e-30 outside_debit/1e-30 upper/1e-18")
    while h < z:
        H = min(z, h+F(step, 10000))
        d = z-h
        table = [(up(u+v*d), *(S*up(p+s*d) for p,s,k in lines),
                  *(k for p,s,k in lines)) for u,v,lines in rows]
        inside = outside = 0
        for L, width, old, hi, lo in strips:
            if lo >= H:
                outside += (old-S//4)*S*width
            elif hi <= h:
                largest = -1
                for lim, p, q, r, s, j, k, f, g in table:
                    if L <= lim:
                        largest = max(largest, min(p-j*L, q-k*L, r-f*L, s-g*L))
                assert largest >= 0
                inside += max(0, old*S-largest)*width
        assert inside >= 0 and outside >= 0
        score = F(1,48)+PI/128-(F(1,4)-H)**2/2-F(inside+outside, S**3)
        ceiling = int(-(-A*score//1))
        print(h, H, inside, outside, ceiling)
        yield h, H, F(ceiling, A)
        h = H
    assert h == z


def main():
    assert 16*atan(F(1,5),21)-4*atan(F(1,239),8) < PI
    for a, nx, nv, step, target in ((F(11,16), 400, 500, 10, F('.043034')),
                                    (F(2,3), 800, 1000, 5, F('.04371')),
                                    (F(5,8), 400, 500, 10, F('.045'))):
        data = list(certificate(a, nx, nv, step))
        upper, left = max((y, h) for h, H, y in data)
        assert upper < target
        if a >= F(2,3):
            assert target < BASE
        print("verified", a, len(data), "worst left", left, "upper", upper)


if __name__ == '__main__':
    main()
