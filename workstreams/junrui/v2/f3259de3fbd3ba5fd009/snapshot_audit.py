"""Exact arithmetic audit of HIGH snapshot rounding and machine bounds.

Independent implementation; no upstream program execution or uniform-loss claim.
"""
from fractions import Fraction as Q
from math import isqrt
import json


def root_up(n):
    r = isqrt(n)
    return r + (r*r < n)


def lower_root(S, h, v, l):
    rad = v*v*S*S + 4*v*l*(2*h-l)*S
    num = (4*h*l+v*S-root_up(rad))*S
    # max(0, trunc(num/den)) equals max(0, floor(num/den)).
    return max(0, num//(8*h*h+2*v*S))


def run():
    cases = zero_variance = 0
    for S in (16, 31, 64, 100):
        for h in range(1, S//4+2):
            for v in sorted({0, 1, S//32, S//16+1}):
                for l in range(h+1):
                    z = lower_root(S,h,v,l)
                    H,V,L,Z = (Q(x,S) for x in (h,v,l,z))
                    # Squared cover equation. Nonnegative to the left of
                    # its smaller root; vertex check rules out the right side.
                    poly = (4*H*H+V)*Z*Z-(4*H*L+V)*Z+L*L
                    vertex = (4*H*L+V)/(2*(4*H*H+V))
                    assert poly >= 0 and 0 <= Z <= vertex and Z <= Q(1,2)
                    cases += 1
                    zero_variance += v == 0

    S = 10**9
    H = S//4+50000
    V = S//16+1
    C = 375000000
    W = 1100
    P = S//4
    # Bounds apply to all accepted CLI arguments, not only production.
    # Every expression is deliberately an upper bound in integer units.
    B = W*C*C+100*S*S
    rad = V*V*S*S+8*V*H*H*S
    root = root_up(rad)
    fee = (W*(V*S+C*C)+100*S-1)//(100*S)
    assert fee < 3*S
    bounds64 = {
        'root_result_plus_one': root+1,
        'price_root_result_plus_one': root_up(W*B)+1,
        'interior_price_numerator_abs': 2*root_up(W*B)+2*W*C+2,
        'cap_price_quotient': (B+W*S*S)//(100*300000000),
        'paired_price_sum': 2*((B+W*S*S)//(100*300000000)),
        'twice_z_times_density': S*H,
        'z_times_inserted_degree': S*S//2,
        'diff_squared': H*H,
        'variance_times_bracket_abs': V*(S+H),
        'dual_lhs': H*10*S,
        'dual_rhs': (S//2+fee)*S+P*(S//2),
        'loss_accumulator': S*S//32+(S//2+2*20000)*H,
    }
    bounds128 = {
        'snapshot_radicand': rad,
        'snapshot_numerator_abs': (4*H*H+V*S+root)*S,
        'snapshot_denominator': 8*H*H+2*V*S,
        'price_radicand': W*B,
        'cap_price_numerator_abs': B+W*S*S+2*W*C*S,
        'fee_numerator_with_ceiling': W*(V*S+C*C)+100*S,
        'time_point_scaled_numerator': 25*20000**4*S+25*20000**4,
    }
    assert all(0 <= x < 2**63 for x in bounds64.values())
    assert all(0 <= x < 2**127 for x in bounds128.values())
    print(json.dumps({'root_cases':cases,'zero_variance_cases':zero_variance,
                      'bounds_int64':bounds64,'bounds_int128':bounds128,
                      'production_uniform_loss_replayed':False},sort_keys=True))
    print('PASS: exact lower-root tests and conservative integer range bounds')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    run()
