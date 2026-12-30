"""Exact quarter-defect criterion. Standalone, with clocks adapted from residual/heavy."""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("assertions required")

R = 10**8
P = 200
K = F('.105')
AL, AU = F('.432584'), F('.432585')
H = F('.1997')
GAP = F('.003')
BANDS = [(0, 40, F('.107'), F('.002'), 220),
         (40, 73, F('.112'), F('.007'), 250)]
MISMATCH = (21,22,23,24,26,28,30,34,38,42,46,50,55,60,65,70,75,80,85,90,95,100)


def down(x):
    return x.numerator // x.denominator


def up(x):
    return -down(-x)


def lower_root(x):
    return F(isqrt(down(x*R*R)), R)


def upper_root(x):
    return lower_root(x) + F(1,R)


def g(x):
    return x*(1-x)


def slab(i):
    sl, su = F(i,500), F(i+1,500)
    d = su**2/4
    if i >= 101:
        E = 3*d
        p = F(1,2)-upper_root(F(1,4)-H+E)
    else:
        E = (1-lower_root(1-64*d))/16
        p = F(1,2)-upper_root(F(1,4)-H+E)
        for _ in range(8):
            assert 0 < p < F(1,2)
            p = F(1,2)-upper_root(F(1,4)-H+max(0,(E-d)/(2*p)-E))
    if i >= 73:
        assert 0 < p < F(1,2) and g(max(F(1,2)-AL, AU-p))+E < sl
        return
    assert p > F('.2757')
    A = 1-K-2*E/K
    assert A > F(1,2)
    for _ in range(6):
        A = 1-K-2*d/(A*K)
        assert A > F(1,2)
    Z = d/A
    e = d/(K*(1-K-Z/K))
    assert 0 < e <= Z/K and e < F(".062") and p-e > 2*K and (p-e)/(1-e) > F('.21')
    return sl, su, A, e, Z


def trim(z, r):
    if z*z <= 2*r-r*r:
        return max(F(1), 1+upper_root(1-z*z)-z)
    return 2*z*(1-z)/(z-r+lower_root(z*z-2*r+r*r))


def table(r, N):
    vals, bound = [], []
    assert 0 < r < 1
    for i in range(N):
        z, w = F(i,N), F(i+1,N)
        v = F(up(R*trim(z,r)), R)
        vals.append(v)
        # Same opposite-clock enclosures as in residual/heavy/verify.py.
        classic = up(R*v*(F(8,3)-16*z/9 if 4*z <= 3 else 1/z))
        rate = up(R*v/z) if i else 0
        slack = down(R*max(0,1-4*w/3)**2)
        bound.append((classic, rate, slack))
    return vals, bound


def opposite(al, au, bl, bu, cap, kc, N):
    total = 0
    gl, gu = F(3,16)*bl*bl, F(3,16)*bu*bu
    for j in range(N):
        z, t = F(j,N), F(j+1,N)
        pl = al*al*g(max(t,F(3,4)))
        gb = min(gu,max(gl,pl))
        diff, base = down(R*max(0,pl-gb)), down(R*gb)
        den = R*up(R*au*t*min(kc,au*(1-z)))
        assert den > 0
        worst = 0 if diff*R+base*cap[0][2] >= den else cap[0][0]
        for classic, rate, slack in cap[1:]:
            if classic <= worst:
                continue
            numer = den-diff*R-base*slack
            if numer > 0:
                worst = max(worst,min(classic,(rate*numer+den-1)//den))
        total += (2*j+1)*worst
    return au*au*total/(2*N*N*R)


def clock(l, u, k, M, N):
    assert 0 < k <= F(1,8) and F('.21') <= l < u <= F(1,2)
    ra, rb = k/l, k/(1-u)
    va, ca = table(ra,N)
    vb, cb = table(rb,N)
    t = max(0,1-2*ra)
    assert t <= F(3,5) and t*t < min(2*ra-ra*ra,2*rb-rb*rb)
    saving = l*l*(2*t-t*t-F(5,27)*t**3)
    own, agg = (1-2*g(l))*t*t/2, 0
    for i, (x,y) in enumerate(zip(va,vb)):
        z = F(i,N)
        agg += max(l*l*x+(1-l)**2*y,u*u*x+(1-u)**2*y)/N
        debit = max(0,g(l)*z-M*(1+max(x,y)/z)) if i else 0
        own = max(own,agg-debit-saving)
    price = own+opposite(l,u,1-u,1-l,cb,k,N)+opposite(1-u,1-l,l,u,ca,k,N)
    return F(up(price*R),R)


def grade(l, u, e, Z, m, beta):
    # The one-root extremum of residual/heavy §4.
    c = 1-e
    D = Z/(c*c)
    d = 1-2*l
    t = upper_root(d/2)
    allowance = d*t/3
    if beta:
        v = max(0,1-u-m/c)
        if v >= t:
            allowance = d*v/2-v**3/3
    else:
        w = max(0,l-m/c)
        if w > 0:
            allowance = min(allowance,d*D/(2*w))
        allowance -= (1-2*u)*w/2+w**3/3
    root = g(u)+allowance+D
    assert root <= F(1,3)
    return F('.15843')-c**3*(F(1,3)-root)


def check(indices, k, M, N, slabs):
    prices = {}
    cells = []
    for i in indices:
        sl, su, A, e, Z = slabs[i]
        assert K/(1-e) < k and Z < M and 2*Z < K
        for j in range(42,100):
            l, u = F(j,P), F(j+1,P)
            t, T = max(0,AL-u,l-AU), max(AU-l,u-AL)
            if sl > g(T)+(1-l)*Z/K or su+(1-l)*Z/K < g(t):
                continue
            if j not in prices:
                prices[j] = clock(l,u,k,M,N)
            slope = F('.23367') if u <= AL else F('.23489')-F('.345')*T
            r = max(F('.23489'),slope/(1-t)**2)
            top = ((prices[j]+2*su*r)/A, 'core')
            for w, x in zip(MISMATCH,MISMATCH[1:]):
                m, n = F(w,200), F(x,200)
                charge = min(m*(1-m-e),n*(1-n-e))
                assert charge > 0
                for beta in (0,1):
                    if t < e:
                        L = 1-l
                    elif u <= AL:
                        L = n+((1-2*t)*u if not beta else -(1-2*T)*(1-u))
                    else:
                        assert l >= AU
                        L = n+((1-2*t)*(1-l) if beta else -(1-2*T)*l)
                    fee = grade(l,u,e,Z,n,beta)+2*r*max(su*L,sl*(1-e)**4*L)+4*su**2*r
                    top = max(top,(fee/charge,f'root:{beta}:{w}'))
            delta = max(0,sl-g(T),g(t)-su)
            v = r*(1+(1-e)**4*(delta/su)**2)-top[0]/4
            cells.append((v,i,j,top[1]))
    v, i, j, tag = min(cells)
    print('edit indices',indices.start,indices.stop-1,'split columns',len(prices),
          'cells',len(cells),'lower floor /1e8',down(v*R),'at',i,j,tag)
    print('clock ceilings /1e8 by split',*(f'{w}:{int(p*R)}' for w,p in sorted(prices.items())))
    assert v > GAP


def run():
    assert F(3,64) < F(1,16)
    assert F('.043725083654649687')+F('.000035')/16 < F('.04372729422144104836')
    assert 4*(F(1,12)-F('.04372729')) < F('.15843')
    assert F('.23489')-F('.345')*(F('.5')-AU) <= F('.21166')
    assert MISMATCH[0] == 200*K and MISMATCH[-1] == 100
    assert all(x < y for x, y in zip(MISMATCH,MISMATCH[1:]))
    slabs = [slab(i) for i in range(125)]
    assert [i for i, b in enumerate(slabs) if b] == list(range(73))
    assert [i for s,t,*_ in BANDS for i in range(s,t)] == list(range(73))
    for s,t,k,M,N in BANDS:
        check(range(s,t), k, M, N, slabs)
    x, e = F('.39'), F('.0015')
    y = 1-x-e
    h = x*y+e**2/5
    sigma = x*y*e+e**2/5-4*e**3/25
    low = x*y+g(AL)-2*x*(1-AL)-e**2/5
    high = x*y+g(AU)-2*x*(1-AU)+e**2/5
    assert h > H and x+e < AL and 0 < low < high
    assert F('.22')*high**2 < sigma < low**2/4
    print('pentagon example h sigma edit lower upper', h, sigma, low, high)
    print('PASS sigma <= s^2/4')


if __name__ == '__main__':
    run()
