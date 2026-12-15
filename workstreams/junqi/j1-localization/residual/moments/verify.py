"""H1/L2 and the independent-neighborhood pivot strip. Exact fractions only."""
from fractions import Fraction as F
from math import comb
from itertools import product

if not __debug__:
    raise SystemExit("Enable assertions.")

# vanishing on an integer grid of size degree + 1 gives polynomial identity
def identities():
    for C, T, U, B, W in product(range(5), repeat=5):
        C = F(C+1)
        r = W-T
        # X=i-Ei, z=Z-EZ, Y=D-ED=X-z, B=Cov(X,z)
        R3 = T + U - 2*B
        cov = T - B

        def R(v):
            return R3 - 2*v*cov + v*v*T
        P = C*r/2 + 2*C*R(F(1, 2)) + R3/2
        assert P == C*W/2 + T/2 + (2*C+F(1, 2))*U - (2*C+1)*B
        a = 2*C+F(1, 2)
        b = C/(8*C+2)
        assert P == b*W + (C/2-b)*r + a*R(C/a)
        l = (2*C+1)/(4*C)
        A = F(1, 2) + 2*C*l*l
        assert A*r + 2*C*R(l) == A*W-3*F(T)/2 + 2*C*U - (2*C-1)*B
    # Pointwise substitution and demotion identities
    for h, D, i, C in product(map(F, range(1, 6)), repeat=4):
        k = h+D-i
        assert (1-2*k)*D == (1-2*h)*D+i*i/2-2*(D-i/2)**2
        l = (2*C+1)/(4*C)
        P = C*(1-2*k)*D + (F(1, 2)-h)*i + i*i/2 - D*D/2 - D*(k-3*D/2)
        assert P == ((C*(1-2*h)-h)*D + (F(1, 2)-h)*i
                     + (F(1, 2)+2*C*l*l)*i*i - 2*C*(D-l*i)**2)
    print("PASS pointwise and centered identities")


def regression(X, Y):
    weights = (X, Y, 1-X-Y)
    assert min(weights) >= 0
    f = [Y, X, F(0)]
    h = X*Y
    def mean(seq):
        return sum(a*b for a,b in zip(weights, seq))
    def var(seq):
        m = mean(seq)
        return mean([(x-m)**2 for x in seq])
    def cov(u, v):
        return mean([x*y for x,y in zip(u, v)])-mean(u)*mean(v)
    Q = mean([p*p for p in f])
    i = (F(0),F(0),h)
    D = (Y*weights[2],X*weights[2],F(0))
    Z = [(p-F(1, 2))**2 for p in f]
    sigma = h-Q
    V = var(f)
    W = sigma*(h-sigma)
    assert sigma == h*weights[2] == mean(i) == mean(D)/2
    assert mean(f) == 2*h and sigma+V == h-4*h*h
    assert mean(Z) == F(1, 4)-h-sigma
    assert all(z == F(1, 4)-h+a-b for z,a,b in zip(Z,i,D))
    T = var(i)
    U = var(Z)
    R1 = mean([v*(h-v) for v in i])
    R2 = var([x-y/2 for x,y in zip(D,i)])
    R3 = var(D)
    assert T+R1 == W and min(V,T,U,R1,R2,R3) >= 0
    assert U <= min(V,mean(Z)*(F(1,4)-mean(Z)))
    assert cov(i,Z)**2 <= T*U
    assert mean([x*y for x,y in zip(i,D)])**2 <= h*R1
    # Exact PR18 penalty as affine function of C.
    slope = R1/2+2*R2
    const = R3/2
    assert slope == W/2+2*U-2*cov(i,Z)
    assert const == T/2+U/2-cov(i,Z)
    # uniform for C>=6, C/(8C+2) < 1/8
    assert 6*slope + const >= W/8
    # Junqi variant at upper coefficient 4.165
    C = F('4.165')
    l = (2*C+1)/(4*C)
    A = F(1,2)+2*C*l*l
    PJ = A*R1+2*C*var([x-l*y for x,y in zip(D,i)])
    assert PJ == A*W - 3*T/2 + 2*C*U - (2*C-1)*cov(i,Z)
    # Test (11) using a smaller denominator on these three examples only.
    assert PJ*((h+l*l*W)/A + W/(2*C)) >= (l*W+2*sigma*sigma)**2
    print(f"classes={weights[0]},{weights[1]},{weights[2]} h={h} sigma={sigma} V={V}")
    print(f"  W={W} T={T} U={U} R1={R1} R2={R2} R3={R3}")
    print(f"  PR18 P={slope} C + {const}, W/8={W/8}, Junqi P={PJ}")


def bernstein(values):
    """Values at 0,1/d,...,1 to degree-d Bernstein coefficients."""
    d = len(values)-1
    # Newton forward interpolation: basis polynomials binom(d*t,j)
    power = [F(0)]*(d+1)
    basis = [F(1)]
    for j in range(d+1):
        for k,b in enumerate(basis):
            power[k] += values[0]*b
        values = [b-a for a,b in zip(values,values[1:])]
        basis = [(d*a-j*b)/(j+1) for a,b in zip([F(0)]+basis,basis+[F(0)])]
    return [sum(power[k]*F(comb(i,k), comb(d,k)) for k in range(i+1))
            for i in range(d+1)]


def nodes(left, right, degree):
    return [left+(right-left)*j/degree for j in range(degree+1)]


H = F('.1945')
E = F('.2245')
pmin = F('.17')
pmax = F('.36')
def rate(h):
    return F('.00344') - F('.079')*(h-H)
def mass(h):
    return F('.704') - F('1.8')*(h-H)
def g(p):
    return p*(1-p)
u = F('.066')
gap = F('.000020')


def margin(h,p):
    z = g(p)-h
    D = rate(h)+u*z
    i = rate(h)-(1-u)*z
    J = F('4.165')*(1-2*g(p))-F('1.27')*(1-2*p)-g(p)
    upper = p/6-p**3/2+p**4/3
    return ((1-p)*(F('.04372729')-gap-upper-J*D-D**2-(F(1,2)-h)*i-i*i/2)
            - F('.016')*p**5)


def prove_strip():
    assert 0 < rate(E) < rate(H) and 0 < mass(E) < mass(H)
    assert rate(H)*mass(H) < F('.00243') < F('.0051')/2-4*F('.0051')**2
    assert 2/(1-8*F('.0051')) < F('2.09')
    assert H > F('.0051') and E/mass(E) < F(1,2)
    assert g(pmin) < H-rate(H)/u and E+rate(H)/(1-u) < g(pmax)
    # F majorant via the closed integral representation
    assert F('.87')**2 < 1-F(3,4)*(pmax/(1-pmax))**2
    integral = F(9,32)+F(2,3)*(1-F(1,8))-F(2,5)*(1-F(1,32))
    assert integral == F(229,480) and integral < 16*F('.016')*F('1.87')
    # lower bound on maximum degree
    def degree(h):
        l = mass(h)
        return h*(l-h)-l*l*(h+F('2.09')*rate(h)*l)
    floor = min(bernstein([degree(h) for h in nodes(H,E,4)]))
    print('  degree margin min Bernstein coefficient',floor)
    assert floor > 0
    # tensor-product certificate, exact coefficients
    n, m = 4, 12
    hs, ps = nodes(H,E,n), nodes(pmin,pmax,m)
    lo = None
    for l,r in zip(hs,hs[1:]):
        for a,b in zip(ps,ps[1:]):
            rows = [bernstein([margin(h,p) for p in nodes(a,b,5)]) for h in nodes(l,r,2)]
            value = min(min(bernstein(col)) for col in zip(*rows))
            if lo is None or value < lo:
                lo = value
    print(f"  score margin {n*m} rectangles min Bernstein coefficient",lo)
    assert lo > 0
    print("PASS independent neighborhood strip gap",gap)


def strict_witness():
    a_lo, a_hi = F('.432584'), F('.432585')
    x, y = F('.271'), F('.718')
    h = x*y
    sigma = h*(1-x-y)
    assert H < h < E and 0 < sigma < rate(h)*mass(h)
    assert h-4*h*h-sigma > F('4e-11') and sigma < F('.040900')
    assert x < a_lo < a_hi and y > 1-a_lo
    # take b mass inside y. This gives an upper bound on actual edit.
    s_upper = h + g(a_hi) - 2*(1-a_hi)*x
    assert 0 < g(a_lo)-h and s_upper**2/9 < sigma
    print(f"PASS residual witness h={h} sigma={sigma} upper s={s_upper}")


if __name__ == '__main__':
    identities()
    for x,y in [('.48','.50'),('.50','.50'),('.271','.718')]:
        regression(F(x),F(y))
    prove_strip()
    strict_witness()
