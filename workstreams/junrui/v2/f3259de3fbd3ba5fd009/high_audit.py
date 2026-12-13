"""Independent exact partial audit of the pinned PR18 high-tail arithmetic.

No upstream code is executed. This does not replay the density/time rejection
loop or certify its published uniform loss.
"""
from fractions import Fraction as Q
from math import isqrt
import json

S = 10**9
STEP = 10**5


def ceilroot(n):
    r = isqrt(n)
    return r + (r*r < n)


def lower_price(w, c, x, z, price):
    B = w*c*c + 100*(x-z+price)*S
    cap = S-x
    if w*cap*cap <= B:
        return (B+w*cap*cap-2*w*c*cap)//(100*cap)
    return max(0, (2*(ceilroot(B*w)-1)-2*w*c)//100)


def quadratic_check(w, c, x, z, price, y):
    # q(d)=w*d^2-b*d+C >= 0 for every real 0<=d<=S-x.
    b = 2*w*c+100*y
    C = w*c*c+100*(x-z+price)*S
    cap = S-x
    assert y >= 0 and C >= 0 and b >= 0
    if b >= 2*w*cap:
        assert w*cap*cap-b*cap+C >= 0
    else:
        assert 4*w*C-b*b >= 0


def prices():
    params = [(w,c*10**6,0) for w in (180,270,400,550,750,1000)
              for c in (350,365,375)]
    params += [(w,360*10**6,p*10**6) for w in (350,550,800,1100)
               for p in (80,160,250)]
    count = 0
    for w,c,p in params:
        for j in range(3000,5000):
            z = j*STEP
            # Both boundary intervals and a middle interval; NOT a full table.
            for x in sorted({z, 4999*STEP, ((j+4999)//2)*STEP}):
                for b in (0,p):
                    for xx,bb in ((x,b),(S-x-STEP,p-b)):
                        y = lower_price(w,c,xx,z,bb)
                        quadratic_check(w,c,xx,z,bb,y)
                        count += 1
    return count


def time_and_static():
    def point(u):
        return ((u**4-u*u+2*u)/(2*(1+u*u)**2),u/(1+u*u)**2)
    previous_T,previous_E = point(Q(1))
    for i in range(1,7001):
        u = 7000+i
        v = 7000
        den = (u*u+v*v)**2
        numer = den-(u**4-u*u*v*v+2*u*v**3)
        mu_upper = (numer*S+den-1)//den
        T,E = point(Q(u,v))
        old_u = u-1
        old_den = (old_u*old_u+v*v)**2
        old_num = old_den-(old_u**4-old_u*old_u*v*v+2*old_u*v**3)
        width = (old_num*S//old_den-mu_upper)//2
        edge_floor = u*v**3*S//den
        assert previous_T < T and previous_E > E
        assert 0 <= Q(width,S) <= T-previous_T
        assert Q(edge_floor,S) <= E < Q(edge_floor+1,S)
        assert Q(mu_upper-1,S) < 1-2*T <= Q(mu_upper,S)
        previous_T,previous_E = T,E
    h = Q('0.1945')
    small = (Q(1,4)-h)**2/2
    last = Q(1,4)
    for i in range(1,501):
        T,E = point(1+Q(i,500))
        small += (T-last)*max(0,E-h)
        last = T
    assert small > Q('0.0016541')
    def atan(x,n):
        return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
    # Odd count is an upper bound; even count a lower bound.
    pi_upper = 16*atan(Q(1,5),7)-4*atan(Q(1,239),4)
    assert pi_upper < Q(355,113)
    small_gap = Q('0.0437272942214410')-(Q(1,48)+Q(355,113*128)-small)
    assert small_gap > Q(4,10**6)
    return dict(time_cells=7000, small_density_cells=500,
                small_density_loss_floor_1e12=int(small*10**12),
                small_density_gap_floor_1e12=int(small_gap*10**12))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    result = time_and_static()
    result['sampled_endpoint_quadratics'] = prices()
    result['full_paired_table_replayed'] = False
    result['full_density_time_rejection_replayed'] = False
    print(json.dumps(result,sort_keys=True))
    print('PASS: exact partial high-tail audit; no uniform high-tail loss certification')
