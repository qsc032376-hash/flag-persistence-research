"""Exact J1 closed-cell audit. No network, imports from the repo, or file writes."""
from fractions import Fraction as Q
import argparse
import json


def certificate(denominator, scale):
    a_lo, a_hi = Q('0.432584'), Q('0.432585')
    g = lambda t: t * (1 - t)
    price = lambda p: Q('4.165') * (1 - 2*g(p)) - g(p) - Q('1.27')*(1 - 2*p)
    least = None
    retained = skipped = 0
    min_initial = Q(1)
    min_core = Q(1)
    assert scale % 4 == 0
    for si in range(scale // 4):
        lo, hi = Q(si, scale), Q(si+1, scale)
        d = hi**2 / denominator
        K = max(Q('0.09') + hi/5, Q('0.85')*hi)
        A = 1-K-6*d/K
        assert A > Q(1, 2)
        min_initial = min(min_initial, A)
        for _ in range(4):
            next_A = 1-K-2*d/(K*A)
            assert next_A >= A > 0
            A = next_A
        Z = d/A
        assert 0 <= Z/K < 1
        min_core = min(min_core, 1-Z/K)
        for pi in range(scale // 2):
            x, y = Q(pi, scale), Q(pi+1, scale)
            near = max(Q(0), a_lo-y, x-a_hi)
            far = max(a_hi-x, y-a_lo)
            assert 0 <= near <= far <= Q(1, 2)
            # Strict skip preserves every feasible equality face.
            if lo > g(far) + max(Q(1), (1-x)/K)*Z:
                skipped += 1
                continue
            retained += 1
            curvature = Q('0.23367') if y <= a_lo else Q('0.23489')-Q('0.345')*far
            r = max(Q('0.23489'), curvature/(1-near)**2)
            core_price = max(price(x), price(y)) + Z + 2*hi*r
            deleted_price = (Q('0.15843')+2*hi*r*(1-x)+4*hi**2*r)/K
            bound = r-max(core_price, deleted_price)/(denominator*A)
            if least is None or bound < least[0]:
                least = bound, si, pi
    value, si, pi = least
    return dict(N=str(denominator), scale=scale, cells=scale**2//8,
                retained=retained, skipped=skipped, weakest_indices=[si, pi],
                coefficient_exact=str(value), coefficient_floor_1e9=value*10**9//1,
                initial_A_lower=str(min_initial), core_mass_lower=str(min_core))


def boundary_checks():
    assert Q('0.23489')-Q('0.345')*(Q(1,2)-Q('0.432585')) <= Q('0.21166')
    assert 4*(Q(1,12)-Q('0.04372729')) < Q('0.15843')
    high = Q(14823532430723144051,339000000000000000000)
    gap = Q('0.0437272942214410') - high
    assert gap > Q(59,10**9)
    assert Q('0.0437272942214410')-Q('0.043723') > Q(4,10**6)
    return dict(high_tail_gap=str(gap), high_tail_gap_floor_1e15=gap*10**15//1)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    parser = argparse.ArgumentParser()
    parser.add_argument('--N', default='44/5')
    parser.add_argument('--scale', type=int, default=200)
    parser.add_argument('--target', default='0')
    args = parser.parse_args()
    print(json.dumps(boundary_checks(), sort_keys=True))
    result = certificate(Q(args.N), args.scale)
    print(json.dumps(result, sort_keys=True))
    assert Q(result['coefficient_exact']) > Q(args.target)
    print('PASS: all retained closed cells exceed target '+args.target)
