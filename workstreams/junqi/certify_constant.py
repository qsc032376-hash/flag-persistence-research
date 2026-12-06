"""Rational certificate for the unique restricted optimum; standard library only."""

from fractions import Fraction as Q

A = Q(3, 4)
TERMS = 200
SCALE = 10**40


def coefficients(count):
    """Moments of z^k and z^k sqrt(1-z), times the binomial coefficient."""
    root_moment = Q(7, 12)
    power = Q(1)
    binomial = Q(1, 2)
    result = []
    for k in range(1, count + 1):
        power *= A
        root_moment = (k * root_moment - power / 8) / (k + Q(3, 2))
        moment = power * A / (k + 1) + root_moment
        result.append(binomial * moment / 16)
        binomial *= Q(2 * k - 1, 2 * k + 2)
    assert all(c > 0 for c in result)
    return result


def floor(q):
    return q.numerator // q.denominator


def ceil(q):
    return -floor(-q)


def horner_bounds(coeffs, argument):
    """Enclose a positive-coefficient polynomial using outward-rounded integers."""
    lo = hi = 0
    for lower, upper in reversed(coeffs):
        lo = lower + lo * argument.numerator // argument.denominator
        hi = upper - (-hi * argument.numerator // argument.denominator)
    return Q(lo, SCALE), Q(hi, SCALE)


def coefficient_bounds(coeffs):
    return [(floor(SCALE * c), ceil(SCALE * c)) for c in coeffs]


def decimal_bound(q, places, up=False):
    unit = 10**places
    value = (ceil if up else floor)(unit * q)
    return f'{value // unit}.{value % unit:0{places}d}'


def certify():
    cs = coefficients(TERMS)
    values = coefficient_bounds(cs)
    first = coefficient_bounds([(2*k + 3)*c for k, c in enumerate(cs, 1)])
    second = coefficient_bounds([(2*k - 1)*c for k, c in enumerate(cs, 1)])
    # The coefficient lists above start at k=1. Horner starts at power zero.
    def derivative(r):
        x = r*r
        a_lo, a_hi = horner_bounds(first, x)
        b_lo, b_hi = horner_bounds(second, x)
        base = Q(1, 6) + r/2 - x
        return (base + x*x*(a_lo + r*b_lo),
                base + x*x*(a_hi + r*b_hi) + 2*A**(TERMS+2))

    def numerator(r):
        lower, upper = horner_bounds(values, r*r)
        base = r*r/2 + r/6
        return (base + r**5 * lower,
                base + r**5 * upper + A**(TERMS+2)/2)

    left, right = Q(0), Q(1)
    endpoint_d = derivative(right)
    endpoint_h = numerator(right)
    assert endpoint_d[0] <= -Q(27, 128) <= endpoint_d[1]
    assert endpoint_h[0]/16 <= Q(1051, 24576) <= endpoint_h[1]/16
    assert derivative(left)[0] > 0 and endpoint_d[1] < 0
    for _ in range(60):
        mid = (left + right)/2
        low, high = derivative(mid)
        if low > 0:
            left = mid
        elif high < 0:
            right = mid
        else:
            raise ArithmeticError('Increase the truncation order or rounding scale')
    assert derivative(left)[0] > 0 and derivative(right)[1] < 0
    alpha = left/(1+left), right/(1+right)
    optimum = numerator(left)[0]/(1+right)**4, numerator(right)[1]/(1+left)**4
    print(f'terms={TERMS} scale=10^40 bisections=60')
    print(f'r in [{left}, {right}]')
    for label, endpoint in [('l', left), ('u', right)]:
        dlo, dhi = derivative(endpoint)
        print(f'10^21 D({label}) in [{floor(10**21*dlo)}, {ceil(10**21*dhi)}]')
    for label, (lo, hi) in [('alpha', alpha), ('B', optimum)]:
        print(f'{label} in [{decimal_bound(lo, 16)}, {decimal_bound(hi, 16, up=True)}]')
        assert hi - lo < Q(1, 10**17)
    return alpha, optimum


if __name__ == '__main__':
    certify()
