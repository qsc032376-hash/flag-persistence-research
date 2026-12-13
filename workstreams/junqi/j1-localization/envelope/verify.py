"""Rational verification of the two sharp edit branches. No numerical search."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

if not __debug__:
    raise RuntimeError("enable assertions")


a0, a1 = Q(".43258"), Q(".43259")
b0, b1 = 1-a1, 1-a0
s = Q(".00215")
floor = Q(".1945")
h0_min, h0_max = a0*b1, a1*b0


def up(x):
    return Q(isqrt((x*10**16)//1)+1, 10**8)


def square(x):
    return x*(1-x)


def interpolation_grid(*degrees):
    # Distinct integer points suffice after clearing the denominators.
    return product(*(range(d+1) for d in degrees))


def identities():
    # §2: (3) with m = pr - h + i, clearing r.
    for p,h,i in interpolation_grid(4,2,2):
        r = 1-p
        m = p*r-h+i
        assert (p*r-m)*m == h*(p*r-h)+(h-m)*i

    # §2: row recombination after clearing T.
    for a,T,L in interpolation_grid(2,3,2):
        u = a*T
        H = u+L
        assert T*u*(a+T)+L*(T*T+L)+2*a*T*L == H*(T*T+H)

    # §2: contradiction for the alternative row bound, after removing t
    # and clearing S. Use m/(ab) = 1-t, sigma/h = 1-S.
    for a,t,S in interpolation_grid(2,1,2):
        b = 1-a
        assert (a*(S-a*t)-b*S*(S-b*t)
                == (b*S-a*a)*(1-S)-(b*b*S-a*a)*(1-t))

    # §3: v = d(G-h), Psi(G) - h²/(pr). Multiply by prdv/h.
    for p,h,ia,ib,theta in interpolation_grid(4,2,2,2,2):
        r = 1-p
        d = r-2*theta*ib
        num = h-ia-ib-theta*p*ib
        v = h*p-ia-(1+theta*(p-2*h))*ib
        lam = theta*(2*h-p*r)-r
        assert v == num-h*d
        assert r*num-h*d == -r*ia+lam*ib
        assert p*r*num*num-h*d*v == (h*r*d-p*v)*(r*ia-lam*ib)

    # §5: truncated larger side, clearing 8.
    for a,h,t in interpolation_grid(1,1,2):
        p,r = 1-2*t, 1+2*t  # twice the two side masses
        assert (8*h-p)*(r-2*a)-16*h*t == (8*h-1)*(1-2*a)-4*a*t+4*t*t
    print("Cleared polynomial identities passed on exact interpolation grids.")


def global_tests():
    assert square(Q('.264')) < floor
    for lo, top, delta in [(floor, Q('.24'), False),
                           (Q('.24'), Q('.245'), False),
                           (Q('.245'), h0_max, True)]:
        # In the last piece, h <= top + s - sigma.
        assert (not delta or 4 < 2/lo)
        disc = 1-4*top-2*s/lo
        assert 1-s/lo > Q(".98")
        assert disc > (2*Q(".506")-(1-s/lo))**2
    assert s/floor < Q(".012")
    assert h0_min/(h0_min+s)*(b0-a1*a1)/(b1*b1-a0*a0) > Q("2.72")
    Smin = 1-s/floor
    assert b0*b0 > a1*a1/Smin
    assert a1 < Smin/2
    assert b0*(1-Q(".0082")/h0_min) > Q(1, 2)
    print("Moment and split ranges passed.")


def large_side():
    M0 = Q(".010")
    M = Q(".0082")
    assert b1*(1+b1)*s/(floor-s) < M0
    assert b1*(1+b1)*s/(h0_min-M0) < M
    assert 2*b1+up(2*M) < 2*Q(".68")
    assert Q(".68")**2 < 2*(h0_min-M)
    assert Q(".135") >= max(1-2*a0, up(2*M))
    assert (h0_min-2*M)/b1 > Q(".135")+up(2*M)
    for m, price, target in [(M,Q(".091"), Q(".0061")),
                             (Q(".0061"),Q(".079"),Q("2.72")*s)]:
        assert price*price > m
        coeff = a0-2*m-2*Q(".135")*price/a0
        assert coeff*target > s
    print("Large p branch passed.")


def varpen(w,z,m,t):
    # lower bound min ((w−m/z−2√m)₊²/√m, (w/2−m/z−2m/w)₊²/(2m/w))
    return min(max(0,w-m/z-2*t)**2/t,
               max(0,w/2-m/z-2*m/w)**2/(2*m/w))


def small_side(L,U):
    r,R = 1-U, 1-L
    z,Z = square(L), square(U)
    theta = 8 if U <= Q(".398") else 4 if U <= Q(".415") else 0
    m = R*(1+R)*s/(floor-s)
    for _ in range(6):
        price = up(m)
        v = up(2*m)
        coeff = L-m/r-price*((1-2*L+v)/r + max(0,v-(1-2*U))/L)
        if coeff > 0:
            m = min(m, s/coeff)
    price = up(m)
    H = max(floor,z-m)
    # H <= h <= Z
    assert (theta==0 or r-2*theta*s >= b1) and theta*price < 1
    assert H>0
    if Z < H:
        return Q(1)
    A = varpen(r,L,m,price)+2*H*(1-2*U)/Z
    B = varpen(L,r,m,price)-2*(1-2*L)
    low_v = H*L-s*max(1,1+theta*(U-2*H))
    high_v = Z*U+s*max(0,theta*(2*Z-L)-1)
    assert low_v > 0
    upper_k = Z**2/(L*low_v)-H/(R*R)
    lower_k = H**2/(U*high_v)-Z/(r*(r-2*theta*s))
    lam = theta*(2*H-Z)-R
    assert lower_k > 0
    assert A > upper_k, (L, A-upper_k)
    assert B+lam*(lower_k if lam>0 else upper_k) > 0, (L, B+lam*lower_k)
    return min(A-upper_k, B+lam*(lower_k if lam>0 else upper_k))


def density_only():
    hmin = Q(".24")
    I = Q(".25")-hmin
    T = I/(2*hmin)
    assert square(Q(".4")) == hmin
    assert b0*(1-I/hmin) > 2*a1*Q(".6")
    assert 25*2*I < 1
    assert 5*(4*hmin-Q(".5")-T) > 2
    assert (4*hmin-Q(".5")-T)*(Q(".5")-T-a1)/2 > I
    assert ((4*hmin-Q(".5"))*(Q(".5")-a1)-a1*T)/2 > I
    print("Density-only extension passed.")


def grid():
    D = 10000
    gaps = [small_side(Q(i,D),Q(i+1,D)) for i in range(2640,4326)]
    print("Small p branch passed,",len(gaps),"closed cells.")
    print("Minimum floor in 10^-6 coefficient units:",min(gaps)*10**6//1)


if __name__ == "__main__":
    identities()
    global_tests()
    large_side()
    grid()
    density_only()
