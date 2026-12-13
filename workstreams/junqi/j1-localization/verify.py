"""Independent continuous interval certificate for the two annuli. Stdlib only."""
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("run without -O")

LO, HI = F('.432584'), F('.432585')
HALF = F(1, 2)
LAMBDA = F('.15843')


def g(x):
    return x * (1-x)


def price(p):
    return F('4.165')*(1-2*g(p)) - g(p) - F('1.27')*(1-2*p)


def core_limit(s, n):
    """s is the right endpoint. Choose K before seeing the residual split."""
    d = s*s/n
    k = max(F('.09')+s/5, F('.85')*s)
    a = 1-k-6*d/k
    assert k > 0 and a > HALF
    for _ in range(4):
        assert a > 0
        a = 1-k-2*d/(k*a)
    assert 1 > a > 0 and k < 1
    return k, a, d/a


def slab(x, y, s, k, a, z, n):
    # p in [x,y]. z >= D+K e, with whole-space masses.
    t0 = max(F(0), LO-y, x-HI)
    t1 = max(HI-x, y-LO)
    assert 0 <= t0 < t1 <= HALF
    m = max(F(1), (1-x)/k)
    if s[0] > g(t1)+m*z:
        return None
    # Lower bound on (B_*-F(p)) / g(|p-alpha_*|)^2.
    slope = F('.23367') if y <= LO else F('.23489')-F('.345')*t1
    r = max(F('.23489'), slope/(1-t0)**2)
    c = max(price(x), price(y))+z
    assert c > HALF
    u = s[1]
    loss = max(c+2*u*r, (LAMBDA+2*u*r*(1-x)+4*u*u*r)/k)
    return r-loss/(a*n)


def certify(n, target, scale=200):
    least = None
    active = 0
    assert scale % 4 == 0
    for i in range(scale//4):
        s = F(i, scale), F(i+1, scale)
        k, a, z = core_limit(s[1], n)
        for j in range(scale//2):
            low = slab(F(j, scale), F(j+1, scale), s, k, a, z, n)
            if low is None:
                continue
            active += 1
            if least is None or low < least[0]:
                least = low, i, j
    value, i, j = least
    print(f'N={n} scale={scale} closed boxes={scale*scale//8} tested={active}')
    print(f'  weakest box indices s,p={i},{j}  lower coefficient (floor / 10^9)={value*10**9//1}')
    assert value > target


if __name__ == '__main__':
    assert F('.23489')-F('.345')*(HALF-HI) <= F('.21166')
    assert 4*(F(1, 12)-F('.04372729')) < LAMBDA
    certify(15, F('.101'))
    certify(9, F('.006'))
