"""Independent small-domain exhaustive checks for PRICE_ROUNDING.md.

No upstream executable is loaded. Python integers and Fraction only.
"""
from fractions import Fraction as Q
from math import isqrt
import json


def price(S, w, c, x, z, p):
    B = w*c*c + 100*(x-z+p)*S
    cap = S-x
    if w*cap*cap <= B:
        return (B+w*cap*cap-2*w*c*cap)//(100*cap), 'cap'
    root = isqrt(B*w)
    root += root*root < B*w
    return max(0, (2*(root-1)-2*w*c)//100), 'interior'


def check(S, w, c, x, z, p, y):
    # Exact minimum of the CLEARED polynomial on a real interval.
    B = w*c*c + 100*(x-z+p)*S
    b = 2*w*c+100*y
    cap = S-x
    d = min(Q(cap), Q(b, 2*w))
    assert d >= 0 and y >= 0
    assert w*d*d-b*d+B >= 0


def run():
    counts = {'cap': 0, 'interior': 0}
    zero = 0
    for S in (2, 5, 10, 17):
        for w in (1, 99, 100, 101, 1100):
            for c in range(S+1):
                for z in range(S):
                    for x in range(z, S):
                        for p in (0, 1, S):
                            y, branch = price(S,w,c,x,z,p)
                            check(S,w,c,x,z,p,y)
                            counts[branch] += 1
                            zero += y == 0
    # Whole paired tables on smaller scales, including z=0 and the
    # half endpoint. Check residual price after paying the first endpoint.
    oriented = 0
    for S in (10, 20, 40):
        for w,c,p in ((180,S//3,0),(350,S//2,S//4),(1100,0,S)):
            for z in range(S//2):
                intervals = []
                for x in range(z,S//2):
                    for b in (0,p):
                        y,_ = price(S,w,c,x,z,b)
                        yy,_ = price(S,w,c,S-x-1,z,p-b)
                        intervals.append((x,b,y,yy))
                K = min(10*S, min(y+yy for x,b,y,yy in intervals))
                for x,b,y,yy in intervals:
                    check(S,w,c,x,z,b,y)
                    residual = max(0,K-y)
                    assert residual <= yy
                    check(S,w,c,S-x-1,z,p-b,residual)
                    oriented += 1
    print(json.dumps({'endpoint_cases':sum(counts.values()),
                      'branches':counts, 'zero_prices':zero,
                      'paired_oriented_intervals':oriented,
                      'production_high_tail_replayed':False},sort_keys=True))
    print('PASS: exact quadratic minima and residual paired charges')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    run()
