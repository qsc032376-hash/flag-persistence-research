"""Independent exact recomputation of the old annuli and the new rank debit."""
from fractions import Fraction as F
from math import isqrt

L, U = F('.432584'), F('.432585')
ONE = F(1)
MU = F(8, 3)
HALF = F(1, 2)
R = F('.23489')
J = F('4.165')
COST = F('.15843')


def g(t):
    return t*(1-t)


def upper_root(n):
    assert n >= 0
    b = 10**9
    z = F(isqrt((n*b*b)//1)+1, b)
    assert z*z >= n
    return z


def constants():
    assert R-F('.345')*(HALF-U) < F('.21166')
    assert 4*(F(1,12)-F('.04372729')) < COST
    assert min(12*j*j-10*j+1 for j in (0, 1)) == 1
    # M integral from 1/4 to 3/4 is 3 log(3) / 16.
    # log(3) >= 2(x+x^3/3) at x=1/2.
    m = F(5,8)
    integral = F(1,32)+m*(F(11,96)-F(1,32))+F(3,16)*F(13,12)+F(7,32)
    assert integral > HALF
    assert 2*m*F(3,4) <= 1
    assert MU-F(7,6) == F(3,2)
    assert MU-F(13,6) == HALF
    assert (1-F(3,8))/F(3,4) <= MU*(1-F(4,5)**2)
    assert 2/F(4,5) <= MU*(1+F(4,5))
    assert MU*m == F(5,3)
    assert J/2-F(1,4)-MU/4-F('1.27')**2/(2*J+1) > HALF
    x = F('.48')
    for y,lo,hi in [(F('.519'),F(5,44),F(4,29)), (F('.5188'),F(4,29),F(2,13))]:
        h = x*y
        sigma = h*(1-x-y)
        s1, s2 = [h+g(a)-2*a*y for a in (U,L)]
        assert 0 < s1 < s2 and U < x <= y and y > HALF
        assert h > F('.1945') and h-4*h*h-sigma > F('4e-11') and sigma < F('.040900')
        assert lo*s2*s2 < sigma < hi*s1*s1
        print(f'Witness y={y} ratio strictly in ({lo},{hi})')
    print('Scalar checks PASS')


def grid(n, target, legacy=None, dense=False):
    # n is the coefficient denominator in sigma <= s^2/n.
    step = F(1, 200)
    enhanced = legacy is None
    bound = None
    omitted = active = 0
    for i in range(50):
        l, u = i*step, (i+1)*step
        d = u*u/n
        if dense:
            t = upper_root(F('.25')-F('.1945')+3*d)-(HALF-U)
            assert HALF-L <= t <= HALF
            if g(t)+3*d < l:
                omitted += 100
                continue
        K = max(F('.85')*u, F('.14')+u/20 if enhanced else F('.09')+u/5)
        assert 0 < K < HALF
        Z = 3*d
        for _ in range(5):
            A = 1-K-2*Z/K
            assert HALF < A < 1
            Z = d/A
        c = 1-Z/K
        assert c > 0
        for j in range(100):
            x, y = j*step, (j+1)*step
            low, top = max(0, L-y, x-U), max(U-x, y-L)
            assert 0 <= low < top <= HALF
            P = 1-x
            if enhanced and y <= L and low >= P*Z/K:
                P = y+(1-2*x)*top
            if l > g(top)+max(1,P/K)*Z:
                omitted += 1
                continue
            active += 1
            chord = F('.23367') if y <= L else R-F('.345')*top
            discount = F(0)
            if enhanced:
                if y <= L:
                    chord += (R-F('.23367'))*x/U+x*low/3
                else:
                    chord += low*(HALF-y)/3
                mu = MU if K < F(2,5)*c*x else F(13,6)
                radius = min(ONE,upper_root(8*Z/(c*c*g(x)))) if x else ONE
                v = min(radius,1/(F(10,3)-mu))
                discount = mu-2*v+(F(10,3)-mu)*v*v
                assert 0 < discount <= MU
            r = max(R,chord/(1-low)**2)
            f = max(J-(2*J+1)*g(p)-F('1.27')*(1-2*p)-discount*p*p
                    for p in (x,y))
            assert f >= HALF
            # Minimize with either budget endpoint, no joint double charge.
            c0 = (r*n*A-f-Z-2*u*r)/(n*A)
            c1 = (r*n*A*K-COST-(2*P+4*u)*u*r)/(n*A*K)
            candidate = (min(c0,c1),i,j)
            if bound is None or candidate < bound:
                bound = candidate
    assert omitted+active == 5000
    value,i,j = bound
    floor = (value*10**9)//1
    margin = floor-int(target*10**9)
    assert target*10**9 == int(target*10**9) and margin > 0
    assert F(floor,10**9) <= value < F(floor+1,10**9)
    if legacy:
        assert legacy == (floor,i,j,active)
    label = 'old' if legacy else 'new'
    domain = 'h>=.1945' if dense else 'all h'
    print(f'{label} {domain} N={n} active={active} skipped={omitted} cell=({i},{j})')
    print(f'  floor={floor}/10^9 target={target} margin>={margin}/10^9')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("enable assertions")
    constants()
    grid(15, F('.101'), (101246901,12,99,3025))
    grid(9, F('.006'), (6144840,13,99,3137))
    grid(11, F('.106'))
    grid(8, F('.052'))
    grid(F(29,4), F('.007'))
    grid(F(13,2), F('.007'), dense=True)
