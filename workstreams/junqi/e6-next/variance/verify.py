"""Fixed integer certificate for the side-variance bound. No graph search."""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("enable assertions")

S = 10**6
A = 625000
B = S-A
Z = A*B//S
SIGMA = 31250
PI = F("3.141592653589794")
H0, H1, I1 = 192000, 197500, 10000
DH, DI, DM, NV = 500, 250, 500, 4
TARGET = F(".04372729422144104836")


def ceildiv(x, y):
    return -(-x//y)


def ceilroot(x):
    assert x >= 0
    return isqrt(x)+1


def atan(x, n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))


def static(u):
    return u/(1+u*u)**2, (u**4-u*u+2*u)/(2*(1+u*u)**2)


def strips(h, H):
    points = [static(1+F(j, 500)) for j in range(301)]
    outside = 0
    rows = []
    for (hi, time), (lo, _) in zip(points, points[1:]):
        if lo*S >= H:
            outside += (time-F(1, 4))*(hi-lo)
        elif hi*S <= h and lo >= F(14, 100):
            rows.append((int(S*lo), time, hi-lo))
    return outside, rows


def variance(h, i):
    # Upper in units S^-2. Valid at the lower corner by monotonicity.
    return (h-SIGMA)*S - ((h-i)**2*S//A) - ((h+i)**2*S//B)


def side(m, C, D, V, M, N, extra):
    # Inputs m,C,D,M,N in S^-1, V and extra in S^-2.
    # C is the lower endpoint of integrated degree on this side.
    c = C*S//m
    assert c > 0
    r = ceilroot(ceildiv(m*V, 4*S))
    q = r+ceilroot(r*r+N*max(Z-C-M, 0)+extra)
    return D+N+r, 2*q*q, 2*c*c


def boxes(h, H):
    # Output all valid upper tests. Clipped boxes are supersets of feasible tuples.
    for i in range(0, I1, DI):
        I = i+DI
        v = variance(h, i)
        if v < 0:
            continue
        for j in range(NV):
            va, vb = ceildiv(v*(j+1), NV), ceildiv(v*(NV-j), NV)
            for M in range(0, Z-h+I+1, DM):
                N = min(Z-h+I, M+DM)
                a = side(A, h-I, H, va, M, N, 0)
                b = side(B, h+i, H+2*I, vb, M, N, 2*Z*I)
                yield Z-M, *a, *b


def check(h):
    H = h+DH
    outside, rows = strips(h, H)
    tests = list(boxes(h, H))
    inside = 0
    for level, time, width in rows:
        upper = max(z + ceildiv(S*((a-level)**2+v), c)
                      + ceildiv(S*((b-level)**2+w), d)
                    for z, a, v, c, b, w, d in tests)
        inside += width*max(0, time-F(upper, S))
    # Debit rounded down; score rounded up.
    debits = [int(x*10**18) for x in (inside, outside)]
    score = F(1, 48)+PI/128-(F(1, 4)-F(H, S))**2/2
    upper = -(-score*10**18//1)-sum(debits)
    print(h, H, len(tests), *debits, upper)
    return upper


def main():
    assert A > B > 0 and A*B == Z*S
    assert 2*H0 > Z and variance(H1, 0) < 0 and variance(H0, I1) < 0
    assert 16*atan(F(1, 5), 21)-4*atan(F(1, 239), 8) < PI
    assert (H1-H0) % DH == I1 % DI == 0
    print("h_lo h_hi boxes inside/1e-18 outside/1e-18 upper/1e-18")
    best = max(check(h) for h in range(H0, H1, DH))
    low = F(1, 48)+PI/128-(F(1, 4)-F(H0, S))**2/2
    upper = max(best, -(-low*10**18//1))
    print("low-density upper/1e-18", -(-low*10**18//1))
    print("final upper/1e-18", upper)
    assert F(upper, 10**18) < TARGET


if __name__ == "__main__":
    main()
