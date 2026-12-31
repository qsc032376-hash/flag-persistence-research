"""Round-IV exact M16–20 replay. Optional --write regenerates the ledger."""
import csv
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import io
import sys

import degree_history
import contact_strips

ROOT = Path(__file__).resolve().parent
PREV = ROOT.parent/'round-3'
SOURCE = PREV/'remaining_boxes_v2.csv'
AM, AP = Q('.43258404247009'), Q('.43258404247010')
ZM, ZP = AM*(1-AM), AP*(1-AP)
HALF, M = Q(1, 2), Q(10, 29)
H0, T = Q('.2257124098789'), Q('.0002')
BH = Q('.04372729422144104837')


def sup_sqrt(v, scale=10**12):
    assert v >= 0
    return Q(1+isqrt(int(v*scale**2)), scale)


def inf_sqrt(v):
    return sup_sqrt(v)-Q(1, 10**12)


def strict():
    m, L = M, H0
    r, R = (1-AP)/(2*AP), (1-AM)/(2*AM)
    assert L < R*(1-R) < r*(1-r) < Q('.225712409879')
    assert L/Q('.39') > 1-AM and 2*L > R**2
    assert 2*AM*(1-R)/(2*R-1) > Q('.94')
    assert Q('.94')*(Q('.226')-Q('.225712409879')) > T
    assert 1-4*m+5*m*m < L and 2*AP*(1-m) < 1-AP
    c, C = 1-2*AP, 1-2*AM
    top = -1
    for i in range(2000):
        l, u = Q(i, 10000), Q(i+1, 10000)
        excess = (1-l)**2-4*(L-m*l*(1-l/2))
        if excess < 0:
            break
        delta = sup_sqrt(excess)
        p, q = (1-u-delta)/2, min((1-l+delta)/2, (1-m)*(1-l))
        B = m*u*(1-u/2)
        assert u < 2*c and L > B
        over = 2*AP*L-(1-AP)*(L-B)/min(q, Q('.61'))
        small = B/2+u*u/8-c*max(0,l-C)/4-c*L
        minor = min(B, m*(1-l/2)*max(0, AP-p))-c*L
        top = max(top, over, small, minor)
        y0 = max(HALF, (1-AP-q)/u)
        if y0 <= 1:
            K = 2*l*L-l*l/4
            coef = B+K+2*L*C
            y = max(y0, min(1, coef/(4*K))) if K else 1
            major = min(B, coef*y-2*K*y*y-L*C)-L*c
            top = max(top, major)
    assert i == 1712 and top < -Q('.00064')
    assert T*(1+Q('.61')/AM) < Q('.00064')
    beta = Q(1, 4)-m/2
    assert T/(AM*(2*L-m-beta*Q('.1712'))) < Q('.0051')
    E = Q('.0051')
    assert m+(1-m)*E < 2*L
    assert (L-m*E)/(2*L+T/AM) > Q('.494')
    assert AP*Q('.506') < L-m*E
    print('M19 strict closed slabs', i, 'shortfall upper', top)


def s0low(h):
    return h*(1-4*AP)+ZM


def s0high(h):
    return h*(1-4*AM)+ZP


def gram(h, u):
    return h-4*h*h-max(0, s0low(h)-u)**2/(4*ZP)


def thresholds(L, U, d, D):
    # Pointwise caps for every h on this closed slab.
    caps = [('PIVOT', Q('.147588')-Q('1.6')*(L-Q('.1997'))),
            ('STRATA', 2*sup_sqrt(D))]
    if L >= Q('.226'):
        v = max(0, U-4*U*U-D)
        caps.append(('STABILITY', s0high(L)-min(2*T, AM*v/U)))
    if L >= Q('.24'):
        S = 1-D/L
        # Common cap across both moment regimes.
        delta = inf_sqrt(max(0, S*S-4*U))
        y = HALF - sup_sqrt(Q('.25')-L)
        caps.append(('MOMENT', U+ZP-min(AM*(S+delta), 2*(1-AP)*y)))
    return min(caps, key=lambda x:x[1])


def row(k, raw):
    fields = [raw[name] for name in
              ('s_lo','new_s_hi','h_lo','h_hi','sigma_strict_lo','new_sigma_weak_hi')]
    l, u, L, U, d, D = map(Q,fields)
    assert Q('1e-3704') < Q('1e-3412') <= d < D
    head = [k, *fields]
    if U <= degree_history.HI:
        return head+['EXCLUDED','HISTORY',degree_history.CAP]+['']*6
    reasons = []
    if L < degree_history.HI:
        reasons.append('HISTORY')
        L = degree_history.HI
    # One strict sigma lower bound d. Never convert d to a mesh floor.
    if d >= gram(L, u):
        return head+['INFEASIBLE','GRAM','']+['']*6
    if d >= gram(U, u):
        lo, hi = L, U
        for _ in range(22):
            t = (lo+hi)/2
            if d >= gram(t, u):
                hi = t
            else:
                lo = t
        if hi < U:
            reasons.append('DENSITY')
            U = hi
    for lower,upper,threshold in contact_strips.STRIPS:
        if lower <= L and U <= upper and L-4*L*L-d <= threshold:
            return head+['EXCLUDED','PEEL',contact_strips.GOAL]+['']*6
    DD = min(D, gram(L,u))
    if DD < D:
        reasons.append('GRAM')
    low = max(l, s0low(L)-2*sup_sqrt(ZP*(L-4*L*L-d)), ZM-U, L-ZP, d)
    if low > l:
        reasons.append('LOW')
    # 32 closed density cells. A cap valid on every cell implies its maximum.
    tests = [thresholds(L+(U-L)*i/32,L+(U-L)*(i+1)/32,d,DD) for i in range(32)]
    up = min(u, max(val for _,val in tests))
    if L >= Q('.24') and low <= up:
        # TILT keeps V above 3.25e-6. The maximum of the minimum of a
        # rising and a falling cap occurs at their meeting, clipped to [L,U].
        v = Q('.00000325')
        assert AM*DD < L*L and AM*v < L*L*(4*AM-1)
        x = min(U, max(L, (HALF+sup_sqrt(Q('.25')-4*(DD+v)))/4))
        if x+ZP-AM*(1-DD/x) < low:
            return head+['EXCLUDED','TILT',Q('.043675')]+['']*6
    if up < u:
        reasons.extend(sorted({reason for reason,_ in tests}))
    if low > up:
        assert 'HISTORY' not in reasons and 'STRATA' not in reasons
        return head+['INFEASIBLE',
                     '+'.join(reasons),'']+['']*6
    code = 'SPLIT' if reasons else 'OPEN'
    return head+[code,'+'.join(reasons) or 'PASS','',low,up,L,U,fields[4],DD]


def ledger():
    assert sha256(SOURCE.read_bytes()).hexdigest() == (
        'a7ec46148e0240b17a14aa1bb948d89a286448f179fe65e165703a3f6f56262d')
    assert 1-8*Q('.1997')+(4*AP-1)/2 < 0
    assert ZP*(8*Q('.1997')-1)**2 > (4*AP-1)**2*Q('.0625')
    table = [['id','s_lo','s_hi','h_lo','h_hi','sigma_strict_lo','sigma_weak_hi',
              'status','rules','uniform_q_ub','s_lo_v3','s_hi_v3','h_lo_v3','h_hi_v3',
              'sigma_strict_lo_v3','sigma_weak_hi_v3']]
    old = list(csv.DictReader(SOURCE.read_text().splitlines()))
    assert len(old)==710
    for k, raw in enumerate(old,1):
        assert int(raw['id'])==k
        if raw['status'] != 'INFEASIBLE':
            table.append(row(k, raw))
    assert len(table)==500 and all(len(r)==16 for r in table)
    stream = io.StringIO()
    csv.writer(stream,lineterminator='\n').writerows(table)
    path = ROOT/'remaining_boxes_v3.csv'
    if '--write' in sys.argv:
        path.write_bytes(stream.getvalue().encode())
    assert path.read_bytes()==stream.getvalue().encode()
    print('M20 499 inputs', sorted(Counter(r[7] for r in table[1:]).items()))
    print('eliminated IDs', [r[0] for r in table[1:] if r[7] in ('EXCLUDED','INFEASIBLE')])


if __name__ == '__main__':
    assert __debug__ and sys.argv[1:] in ([],['--write'])
    strict()
    degree_history.verify()
    contact_strips.verify()
    ledger()
