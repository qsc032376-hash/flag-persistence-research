"""Exact rational margins for (T), and finite independent checks of its live-degree lemma."""
from fractions import Fraction as Q
from itertools import combinations


def certify_constants():
    a, A, b, B = map(Q, ('.432', '.433', '.567', '.568'))
    s, e = Q(1, 8), Q(1, 10**22)
    h, k, r = map(Q, ('.005', '.49', '.52'))
    lo, mid, hi = map(Q, ('.373', '.17', '1.44'))
    assert Q('.491') * (b - Q('.491')) - 3 * A**2 / 16 > Q('.002')
    assert 3 * a**2 / 16 - Q('.512') * (B - Q('.512')) > Q('.005')
    assert 2 * B * e < Q('0.00000000002')**2
    assert (A*A+B*B)/2 < Q('.256')
    assert A * Q('.256') * (Q('0.00000000002')+e) < Q('1e-11')
    den_a = Q('.02') * (b-k) - 2*e
    den_b = Q('.98') * (a-h) - 2*s
    assert min(den_a, den_b) > 0
    assert e/(2*den_a) + s/(2*den_b) < lo
    for y, q, cap in [(k, Q('.4899'), Q('.161')), (r, Q('.5199'), Q('.094'))]:
        assert y*y-2*B*e > q*q and 2*(B-q)/(y+q) < cap
    assert Q('.161') + e/(2*(b-r-2*e)) < mid
    assert Q('.31')**2 > A*Q('.136') + s*(A-Q('.136'))
    assert 2*(A-Q('.136'))/(Q('.31')+Q('.136')) < Q('1.34')
    assert Q('1.34')+Q('.094') < hi
    bill1 = lo*(h*h+k*k)/2
    bill2 = mid*(A*A+r*r-k*k)/2
    bill3 = hi*(A*A+B*B-Q('.31')**2-r*r)/2
    assert lo*(h+k)/2 < min(a-s,b-e)
    assert (a-s)*k > bill1+bill2
    assert a*a*(r*r-2*B*e) > Q('.22')**2 and Q('.22') > bill1+bill2+bill3
    assert (3*b/4-e)*3*(b*b-A*A)/16 > e**3/6
    print(f'early, middle, late maximum bills {bill1}, {bill2}, {bill3}')
    print(f'late bill sum {bill1+bill2+bill3} < 11/50')


def certify_maximum_degree():
    epsilon = Q(1, 10**52)
    a, A, b, B = map(Q, ('.432', '.433', '.567', '.568'))
    s, k, r, h = map(Q, ('.125', '.49', '.52', '.005'))
    z_upper = Q(1, 10**26)
    root_upper = Q(2, 10**13)
    assert A*epsilon <= z_upper**2 and 2*B*z_upper < root_upper**2
    assert A*(z_upper+root_upper+epsilon)+B*z_upper < Q('1e-12')
    assert Q('.98')*(a-h) > Q('1.5')*s and Q('.02')*(b-k) > epsilon
    assert 1+s/(Q('.98')*(a-h)-s) < Q('1.43')
    assert epsilon/(b-r-epsilon) < Q('.001')
    assert 2*Q('.501')/Q('1.5') < Q('.67') and Q('1.001')/Q('.999') < Q('1.01')
    assert (a-2*z_upper)**2*(k*k-2*B*z_upper) > Q('.20')**2
    first = Q('1.5')*(h*h+(6*epsilon)**2)
    middle = first+Q('1.18')*(A*A+r*r-k*k)/2
    late = first+(Q('1.18')*(Q('.31')**2+r*r-k*k)
                  +Q('1.44')*(A*A-Q('.31')**2+B*B-r*r))/2
    assert Q('1.5')*(h+6*epsilon) < min(a-2*s,b-2*epsilon)
    assert middle < Q('.14') and late < Q('.19')
    print('maximum-degree theorem: middle bill < 7/50, late bill < 19/100, paid > 1/5')


def radical_nonpositive(base, multiplier, square):
    """Test base + multiplier*sqrt(square) <= 0 using integer comparisons."""
    if multiplier == 0 or square == 0:
        return base <= 0
    if multiplier > 0:
        return base <= 0 and multiplier**2*square <= base**2
    return base <= 0 or base**2 <= multiplier**2*square


def check_graphs():
    cases = 0
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for graph in range(1 << len(edges)):
            neighbors = [0]*n
            for i,(u,v) in enumerate(edges):
                if graph >> i & 1:
                    neighbors[u] |= 1 << v
                    neighbors[v] |= 1 << u
            square = 2*graph.bit_count()
            active = sum(links != 0 for links in neighbors)
            for missing in range(1 << n):
                mass = missing.bit_count()
                live = sum(links != 0 and not (missing >> i & 1) and not (links & ~missing)
                           for i,links in enumerate(neighbors))
                q = active-live
                assert square <= q*q+2*live*min(q,mass)
                if square > q*q:
                    assert radical_nonpositive(q*q+square-2*mass*active, 2*(mass-q), square)
                low = sum(0 < links.bit_count() <= mass for links in neighbors)
                high = active-low
                assert square <= high*high+2*mass*low
                assert square <= n*high+mass*(n-high)
                cases += 1
    print(f'{cases} internal-graph and missing-neighborhood pairs, all exact')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions for certificate replay.')
    certify_constants()
    certify_maximum_degree()
    check_graphs()
