"""Rational enclosures for the exceptional profile formula. Uses only the standard library."""
from fractions import Fraction as Q
from math import comb

A = Q(3, 4)
N = 90
C = Q(47, 100)
K = Q(49, 100)
ONE = Q(1)


def decimal(x, places, up):
    unit = 10**places
    scaled = x*unit
    integer = -((-scaled.numerator)//scaled.denominator) if up else scaled.numerator//scaled.denominator
    sign = '-' if integer < 0 else ''
    whole, frac = divmod(abs(integer), unit)
    return f'{sign}{whole}.{frac:0{places}d}'


def display(l, u, places=12):
    return f'[{decimal(l, places, False)}, {decimal(u, places, True)}]'


def coefficients():
    """Direct polynomial integration after s = sqrt(1-z), independent of the moment recursion."""
    for k in range(1, N+1):
        root_moment = 2*sum((-1)**j * comb(k, j) * (1-Q(1, 2)**(2*j+3))/(2*j+3)
                            for j in range(k+1))
        binomial = Q(comb(2*k,k), (2*k-1)*4**k)
        yield binomial * (A**(k+1)/(k+1) + root_moment) / 16


def jet(r, coeffs):
    """Lower and upper values of H,H',H'' from the nonnegative series at r."""
    assert 0 < r < Q(4, 5)
    H = r/6+r*r/2
    Hp = Q(1, 6)+r
    Hpp = ONE
    power = r**3
    for k, ck in enumerate(coeffs, 1):
        assert 0 < ck <= A**(k+1)/(8*(k+1))
        j = 2*k+3
        H += ck * power*r*r
        Hp += j*ck * power*r
        Hpp += (j-1)*j*ck * power
        power *= r*r
    # Each omitted derivative of order 0..2 is at most the order-two bound
    # 25 (k+1) (A r^2)^k: use ck<=A^{k+1}/(8(k+1)),
    # (2k+3)^2 <= 25(k+1)^2, and r^{2k+1} <= r^{2k}.
    # Since A r^2 < 1/2, sum_{k>N} (k+1)/2^k=(N+3)/2^N.
    tail = Q(25*(N+3),2**N)
    return ((H,H+tail),(Hp,Hp+tail),(Hpp,Hpp+tail))


def D(r, coeffs):
    h,hp,_ = jet(r,coeffs)
    return (1+r)*hp[0]-4*h[1],(1+r)*hp[1]-4*h[0]


def certify_split(coeffs):
    lo = Q('0.4325840424700965')
    hi = Q('0.4325840424700966')
    rlo, rhi = lo/(1-lo), hi/(1-hi)
    # The uniqueness theorem is supplied by the convexity of D(r)/r^2,
    # positive near 0 and negative at 1 (BIPARTITE_OPTIMUM, Theorem 3).
    dl, du = D(rlo,coeffs),D(rhi,coeffs)
    assert dl[0] > 0 > du[1], (display(*dl, 20),display(*du, 20))
    print('D(left)',display(*dl, 20),'D(right)',display(*du, 20))
    print('alpha*',display(lo,hi,16))

    # F'' in side-mass, over the whole box, since H and its first two
    # derivatives are increasing. This uses F''=H''-6H'/(1+r)+12H/(1+r)^2.
    for left,right,precision in [(lo,hi,12),(Q('.432'),Q('.433'),4)]:
        l,u = left/(1-left),right/(1-right)
        j,k = jet(l,coeffs),jet(u,coeffs)
        lower = j[2][0]-6*k[1][1]/(1+l)+12*j[0][0]/(1+u)**2
        upper = k[2][1]-6*j[1][0]/(1+u)+12*k[0][1]/(1+l)**2
        assert -Q(1,2) < lower and upper < -Q(2,5)
        if (left,right) == (lo,hi):
            tight_curvature = lower,upper
        print(f"F'' on {display(left,right,16)}",display(lower,upper,precision))
    # Taylor from the stationary point, using |F''| <= 1/2 throughout.
    h = jet(rlo,coeffs)[0]
    bounds = h[0]/(1+rlo)**4,h[1]/(1+rlo)**4+(hi-lo)**2/4
    assert Q('0.0437272942214410') < bounds[0] <= bounds[1] < Q('0.0437272942214411')
    print('F(alpha*)',display(*bounds,16))
    # Negative curvature reverses which split endpoint lowers its product.
    correction = (6*bounds[0]+hi**2*tight_curvature[0]/2-hi/2,
                  6*bounds[1]+lo**2*tight_curvature[1]/2-lo/2)
    assert correction[0] > Q(1,500)
    print("6B*+a^2 F''(a)/2-a/2",display(*correction,15),"> 1/500")
    return lo,hi


def positive(label, lower):
    assert lower > 0,label
    print(f'{label} > 0; certified lower >= {decimal(lower,12,False)}')


def diff(a,b,d):
    """6[g(d) - (b-d)^3/6] with a+b=1."""
    return -3*d*d+(6*a*a+3*b*b)*d-b**3


def axis_checks(tight_a):
    # Prove every comparison throughout a coarse neighborhood of the optimizer.
    l,u = Q('.432'),Q('.433')
    assert l < tight_a[0] < tight_a[1] < u
    p,q = 1-u,1-l  # b in [p,q]
    assert 0 < l <= u < C < K < p < q and K>q/2
    # On the decreasing side of y(b-y), K below the large root iff
    # K(b-K)>3a^2/16. Also K>3b/4 in this entire interval.
    assert K > 3*q/4
    positive('k(b-k)-3a^2/16', K*(p-K)-3*u*u/16)
    positive('3a^2/16-(b-1/2)/2', 3*l*l/16-(q-Q(1,2))/2)
    # Factor out b-c>0 before bounding the bracket on the shared interval.
    positive('(b-c)[a(c-a)-(1/4-c^2)/2]', (p-C)*(l*(C-u)-(Q(1,4)-C*C)/2))
    positive('a(b-c)-(b-k)(a+b-k)', l*(p-C)-(q-K)*(1-K))
    positive('a(b-k)(c-a)-k(k-c)^2/2',l*(p-K)*(C-u)-K*(K-C)**2/2)
    positive('kc^2/2-c^3/3-a^2(b-k)', K*C*C/2-C**3/3-u*u*(q-K))
    g_c_lower = l*l*C-u*C*C/2-C**3/6
    positive('g(c)-k^3/6', g_c_lower-K**3/6)
    positive('g(c)-a^2(b-k)', g_c_lower-u*u*(q-K))
    # Concavity of diff in d bounds it on [c,b] by its endpoints.
    positive('6g(c)-(b-c)^3', 6*g_c_lower-(q-C)**3)
    g_b_lower = l*l*p-u*q*q/2-q**3/6
    positive('6g(b)', 6*g_b_lower)
    # For m>k we have d<b-k; g(d)<=a^2 d<a^2(b-k)<k^3/6.
    positive('k^3/6-a^2(b-k)', K**3/6-u*u*(q-K))

    # Coefficients are enclosed with no assumption of independent a,b.
    # Interval bounds keep the minus b^3 term at the opposite endpoint.
    l,u = tight_a
    p,q = 1-u,1-l
    left,right = Q(0),C
    for _ in range(44):
        mid = (left+right)/2
        lower = diff(l,p,mid) - q**3+p**3
        upper = diff(u,q,mid) - p**3+q**3
        if upper < 0:
            left = mid
        elif lower > 0:
            right = mid
        else:
            raise ArithmeticError('increase split enclosure precision')
    # diff(0)=-b^3<0<diff(b); the downward quadratic has one root in [0,b].
    print('unique crossover',display(left,right,12))
    assert Q('.09') < left < right < C


if __name__ == '__main__':
    axis_checks(certify_split(list(coefficients())))
