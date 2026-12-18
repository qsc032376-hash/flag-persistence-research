"""Exact interval checks for h >= .24, S >= 2 sqrt(h)."""
from verify import Q, a0, a1, b0, b1, h0_min, up, varpen, square

if not __debug__:
    raise RuntimeError("enable assertions")

floor = Q(".24")
s = Q(".00485")
m0 = Q(".015")


def bounds():
    # sigma <= h(1-2 sqrt(h)), decreasing here.
    assert 9*floor > 1 and (1-s/floor)**2 < 4*floor
    assert Q(".25")-floor+s < m0
    assert square(Q(".42")) < Q(".244") and Q(".488")**2 < floor
    assert b0*Q(".42") > a1/2
    assert (floor-s)/b1 > b1-a0
    assert a1 < (1-s/floor)/2
    assert b0*b0 > a1*a1/(1-s/floor)
    assert b0*(1-m0/h0_min) > Q(".5")
    # If H/p <= sqrt(h), then p >= .479.
    H = floor-s
    assert H*H > Q(".479")**2*floor
    assert H > a1*Q(".521")
    assert up(2*m0) < Q(".174")
    assert 2*Q(".521")+Q(".174") < Q("1.22")
    assert 2*(floor+H) > 0 and 4*(floor+H) > Q("1.37")**2
    assert 2*b1+Q(".174") < Q("1.37")
    assert (Q("1.22")-(1-s/floor))/(2*H) < Q(".6")
    assert 2*H / Q(".25") > 1 and Q(".6")**2*s < Q(".15")


def cell(L,U):
    r,R = 1-U, 1-L
    Z = square(U)
    M = Z-floor+s
    for _ in range(10):
        t = up(M)
        assert t < r
        M = min(M, Z-floor + M*t/(L*(1-t/r)))
    t = up(M)
    if U > a0:
        eta = L-M/r-(1-2*L+up(2*M))*t/(L*(1-t/r))
        ratio = h0_min/Z*(b0-a1*a1)/(b1*b1-a0*a0)
        assert eta*ratio > 1, (L,float(eta*ratio))
    if L <= a1:
        A = varpen(r,L,M,t)+2*floor*(1-2*U)/Z
        B = varpen(L,r,M,t)-2*(1-2*L)
        v = floor*L-s
        assert v > 0
        K = Z**2/(L*v)-floor/R**2
        assert floor/U**2-Z/r**2 > 0
        assert min(A,B) > R*K, (L,float(min(A,B)-R*K))


if __name__ == "__main__":
    bounds()
    for i in range(4000,5000):
        cell(Q(i,10000),Q(i+1,10000))
    print("Dense upper branch passed on 1000 closed p intervals.")
