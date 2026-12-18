"""Outward rational lower sums for the nonbipartite core."""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise SystemExit("assertions required")


def bound():
    # Core mean degree d in [.389,.404], m=d-.004.
    R, step, dx = 100000, 2, 10
    best = F(0)
    for l in range(38900, 40400, step):
        u = l+step
        m = l-400
        # (4m - 8m^2)/d decreases with m and with d here.
        c = (4*m*R-8*m*m+l-1)//l
        assert R//2 < c <= R
        total = 0
        for x in range(0, R, dx):
            t = 2*m-x-dx
            support = R if t < 0 else min(R, max(
                isqrt(2*l*x), isqrt(4*l*x*x//(2*c-R+x))))
            total += max(0, R*(2*x-c), 2*(R-m-step)*x+R*max(x-c,0)+t*support)
        high = F(u,4*R)-F(u*u,8*R**2)-F(l*total*dx,8*R**4)
        if best < high:
            best = high
            worst = l
    print("pentagon upper", best, "weakest mean cell", worst, worst+step, "/", R)
    return best


if __name__ == "__main__":
    print(bound())
