"""E6 simultaneous outer cover and scalar comparisons. Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path
import gzip
import json
import sys

assert __debug__
ROOT = Path(__file__).resolve().parent
S = 10**10


def q(x):
    n = F(str(x))*S
    assert n.denominator == 1
    return n.numerator


def up(n, den=S):
    assert den > 0
    return -(-n//den)


def sqrt_up(n):
    return isqrt(n-1)+1 if n else 0


K, BENCH = q('.16'), q('.0437272942')


def scalars():
    c = F(79, 6)
    assert F(32, 3)+2+F(1, 2) == c
    assert 2*c+F(1, 2) == F(161, 6)
    assert (1-F(3, 2000))**2/5-c*F(3, 1000) > F(1, 10)
    s = F('.0000473004')
    assert F('.19707')-4*F('.19707')**2-F('.04167636') == s
    assert F('.25')-F('.19713')-s > F('.229')**2
    assert F('.161')**2/5-F(161, 6)*s > F('.0038')
    assert F('.27046')*(1-F('.27046')) < F('.198')
    assert 1-2*F('.26993')*(1-F('.26993')) < F('.61')
    assert (F('.198')*F('1.198')/6+c*F('.61')*F('.000178')
            +F('.00000069')/2 < F('.0411'))
    delta, t = F('.000065'), F('13.68')
    assert (1+4*delta)*c+F(1, 2) < t
    assert t*delta < t*F('.06741')**2/(1+5*t)
    zlo = F('.24007')-F('.000967824')-F(21, 4)*F('.010897824')
    assert zlo > F('.42')**2
    assert F('.16')+1-2*F('.4541') < F('.26')
    assert F('.010897824') < F('.065')*zlo
    print('linear comparison, high-density cutoff, variance and grid endpoints passed')


def dp_rows(path, wa, wb):
    lines = path.read_text().splitlines()
    table = []
    for i, line in enumerate(lines):
        if not line.startswith("joint "):
            continue
        start = 5000*len(table)
        assert f'k=160000, D={start}, M={start+5000}, weights {wa} {wb}, blocks 1600 1600 100' in line
        assert lines[i+1].startswith("weighted upper ")
        v = F(lines[i+1].split()[-1])*S
        table.append(up(v.numerator, v.denominator))
    assert len(table) == 13
    return table


UNIT = dp_rows(ROOT.parent/'e5-cap/replay.log', 1000000, 1000000)
TILT = dp_rows(ROOT/'tilt.log', 800000, 1250000)
assert all(a <= b for a, b in zip(UNIT, TILT))


def path_bound(xl, yu, dl, du, zl, zu):
    """Ceiling on the normalized suffix expression for any admissible path."""
    if not xl or not zl:
        return None
    # The true d is also <= .16. The table covers through .065.
    i = dl*200//zu
    j = up(du*200, zl)-1
    if j > 12 or i > 13:
        return None
    i = min(i, 12)
    j = max(i, j)
    diff = yu-xl
    # For R>1.25 extrapolate only the positive term, integral <= 1/2.
    k = max(0, 4*yu-5*xl)
    return max(u+up((v-u)*min(4*diff, xl), xl)+up(k*S, 8*xl)
               for u, v in zip(UNIT[i:j+1], TILT[i:j+1]))


def score(el, eu, xl, yu, dl, du, zl, zu, cl, cu, pu, hu, sl, su):
    u = path_bound(xl, yu, dl, du, zl, zu)
    if u is None:
        return None
    # Monotone upper on P/2+c(e-e²/2-P), using c=h-P.
    # c and P can also be increased independently when P<=e-e²/2.
    budget = 2*S*eu-eu*eu
    cost = S*S*pu+cu*max(0, budget-2*S*pu)
    core = S*(zu*zu-dl*dl)+2*zu*zu*u
    paid = el*cl*cl*S//yu
    result = up(core+cost-paid, 2*S*S)
    # Tighten after substituting c=xy-D, P=h-c. Keep y at its upper
    # endpoint and bound the remaining quadratic at both s² endpoints.
    if u <= S//2 and eu <= yu and zl >= du:
        end = []
        for s in (sl, su):
            z = ((S-eu)**2-s*s)//(4*S)
            c = z-du
            assert c >= 0
            w = (hu*(S-2*c)*S+(2*u-S)*z*z+S*du*du-s*s*c
                 -eu*c*c*S//yu)
            end.append(up(w, 2*S*S))
        result = min(result, max(end))
    return result


def witness():
    # Entire parameter neighborhood, including the max-cut C5 example.
    e, g, t = map(F, ('.013421174', '.0721116577', '.0001'))
    x = (1-e)/2
    assert F('.0134') < e < F('.01345')
    assert g/x < F('.16')
    assert F('.00519') < g*g < F('.00521')
    assert F('.00193') < 2*e*g < F('.00194')
    # Bounds for every split of the retained part with y-x<=.0001.
    el, eu, dl, du = map(q, ('.0134', '.01345', '.00519', '.00521'))
    xl, yu = (S-eu-q(t))//2, (S-el+q(t))//2
    zl, zu = ((S-eu)**2-q(t)**2)//(4*S), up((S-el)**2, 4*S)
    assert score(el, eu, xl, yu, dl, du, zl, zu, zl-du, zu-dl,
                 q('.00194'), q('.24013'), 0, q(t)) < q('.04355')
    val = score(el, eu, xl, yu, dl, du, zl, zu, zl-du, zu-dl,
                q('.00194'), q('.24013'), 0, q(t))
    print('C5 attachment neighborhood upper', val, '/', S)


def axes(focus):
    def cells(end, step):
        assert end % step == 0
        return list(range(0, end+1, step))

    if focus:
        return dict(h=[q('.24007'), q('.24013')],
                    sigma=[q('.007576368'), q('.007636368')],
                    e=cells(q('.16'), q('.00125')),
                    s=cells(q('.26'), q('.0025')),
                    D=cells(q('.011'), q('.00025')),
                    kappa=cells(S, S//8))
    return dict(h=[q('.1945')]+[i*S//200 for i in range(39, 50)]+[q('.249935')],
                sigma=list(map(q, ('0', '.00001', '.00005', '.0002', '.001',
                                   '.0025', '.005', '.0075', '.01', '.015',
                                   '.02', '.025', '.03', '.035', '.04', '.045'))),
                e=[0, q('.001'), q('.005')]+cells(S, S//20)[1:],
                s=[0, q('.01'), q('.02')]+cells(S, S//20)[1:],
                D=cells(q('.04'), q('.0025')), kappa=cells(S, S//8))


CODES = dict(V='variance', L='linear lifetime band', G='retained geometry',
             P='peeling and cross capacity', E='exceptional edges or degrees',
             T='one-edge triples', W='overlap and shared holes',
             J='mixed witnesses and variance', C='chronological upper',
             S='excludes global attainment by exceptional reweighting only')
CODES['?'] = 'unresolved'


def base(hl, hu, sl, su, focus):
    v = hl*(S-4*hl)-sl*S
    if v < 0:
        return 'V'
    rlo = isqrt(max(0, S//4-hu-su)*S)
    rhi = sqrt_up(max(0, S//4-hl-sl)*S)
    gap = max(0, rlo-q('.06742'), q('.06741')-rhi)
    if 6*gap*gap > 805*S*su-60*su*su:
        return 'L'
    i = min(su, S//4-hl)
    if focus:
        i = min(i, q('.000967824'))
    a = (S-sqrt_up(S*(S-4*(hl-i))))//2
    if focus:
        a = max(a, q('.4541'))
    return v, i, S-a


def geometry(hl, hu, v, i, b, el, eu, l, r):
    if el+l > S:
        return 'G'
    # m=x+y, s=y-x.  Whole-scale outward rounding.
    ml, mu = S-eu, S-el
    xl, xu = max(0, (ml-r)//2), (mu-l)//2
    yl, yu = (ml+l)//2, min(b, up(mu+r, 2))
    zl, zu = max(0, (ml*ml-r*r)//(4*S)), up(mu*mu-l*l, 4*S)
    if yl > yu or zl > zu or l > 2*b-S+eu:
        return 'G'
    if K*zu < (hl-i)*S-(S-K)*(S//4):
        return 'P'
    return ml, mu, xl, xu, yl, yu, zl, zu


def budget(h, sigma, e, s, d, par, geo):
    hl, hu = h
    sl, su = sigma
    el, eu = e
    l, r = s
    dl, du = d
    v, i, b = par
    ml, mu, xl, xu, yl, yu, zl, zu = geo
    # Use ab <= 1/4 after charging the discarded area.
    du = min(du, up(K*zu), (S-K)//4-hl+i+up(K*zu))
    cl, cu = max(0, zl-du), min(hu, zu-dl)
    if dl > du or cl > cu:
        return 'P'
    pl = max(0, hl-cu)
    pu = min(hu-cl, up(2*S*eu-eu*eu, 2*S))
    if pl > pu:
        return 'E'
    # M is an upper bound on the larger degree into the two core parts.
    m = up((S-K)*b)
    rl = max(0, pl-up(m*eu))
    ru = min(pu, up(eu*eu, 4*S))
    ul, uu = max(0, pl-ru), pu-rl
    gap = max(0, (pl+rl)*S-2*hu*eu, 2*hl*el-(pu+ru)*S)
    if rl > ru or ul*S > m*eu or gap*gap > eu*mu*v:
        return 'E'
    # sigma_C lower and upper in units S^3. K_v lower improves with w.
    low_core = (S-K)*ml*dl
    hi_core = min(S*mu*du, up(cu*mu*du*S, zl) if zl else S**3)
    low_total = low_core+S*max(0, el*cl-(m+r)*uu)
    hi_total = (hi_core+S*(eu*cu+r*uu+2*eu*du)
                +up(3*eu*eu*mu+eu**3, 6))
    if low_total > su*S*S or hi_total < sl*S*S:
        return 'T'
    # Bounds for 2w in units S^3. Maxima/minima refer to one variable.
    low = max(0, 2*S*(xl*ul-eu*zu), S*(xl*ul-eu*cu)-su*S*S,
              2*m*(S*ul-eu*m))
    high = min(2*S*eu*du, 2*up(eu*zu*K*K, S),
               S*(yu*uu-el*cl)+su*S*S,
               su*S*S-low_core-S*(el*cl-(m+r)*uu))
    if eu:
        high = min(high, 2*S*eu*du-(2*S*S*rl*du)//eu)
    if low > high:
        return 'W'
    bound = score(el, eu, xl, yu, dl, du, zl, zu, cl, cu, pu, hu, l, r)
    code = 'C' if bound is not None and bound < BENCH else '?'
    if code == '?' and bound is not None and 4*eu < S:
        u = path_bound(xl, yu, dl, du, zl, zu)
        # Core-only credit minus (1-4e)*BENCH is convex in e for s=l.
        for endpoint in (el, eu):
            z = up((S-endpoint)**2-l*l, 4*S)
            if (S+2*u)*z*z >= S*(2*(S-4*endpoint)*BENCH+dl*dl+pl*pl+2*cl*rl):
                break
        else:
            code = 'S'
    return low, high, rl, ul, uu, m, v, el, eu, ml, mu, dl, du, hl, code


def overlap(data, k):
    low, high, rl, ul, uu, m, v, el, eu, ml, mu, dl, du, hl, code = data
    kl, ku, root = k
    low = max(low, 2*kl*el*dl)
    if (low > high or low*low > 4*S*ku*(eu*du)**2
            or 4*kl*el*el*dl > (uu*S)**2):
        return 'W'
    # At least sqrt(kappa)*e mixed roots. A common witness set is independent.
    mixed = root*el//S
    if root*2 >= S and rl*S**3 > eu*eu*root*(S-root):
        return 'W'
    if (ul*S > eu*m-mixed*max(0, m-up(K*mu))
            or mixed*max(0, 2*hl-eu-up(K*mu))**2 > v*(S-mixed)):
        return 'J'
    return code


def cover(focus):
    grid = axes(focus)
    H, A, E, R, D, KAP = [list(zip(row, row[1:])) for row in grid.values()]
    bins = [(lo, hi, isqrt(lo*S)) for lo, hi in KAP]
    tape = bytearray()
    hist = []
    for h, s in product(H, A):
        begin = len(tape)
        par = base(*h, *s, focus)
        if isinstance(par, str):
            tape.extend(par.encode()*(len(E)*len(R)*len(D)*len(KAP)))
        else:
            for e, r in product(E, R):
                geo = geometry(*h, *par, *e, *r)
                if isinstance(geo, str):
                    tape.extend(geo.encode()*(len(D)*len(KAP)))
                    continue
                for d in D:
                    data = budget(h, s, e, r, d, par, geo)
                    if isinstance(data, str):
                        tape.extend(data.encode()*len(KAP))
                    else:
                        tape.extend(ord(overlap(data, k)) for k in bins)
        hist.append(dict(h=h, sigma=s, counts=Counter(tape[begin:].decode())))
    assert len(tape) == len(H)*len(A)*len(E)*len(R)*len(D)*len(KAP)
    counts = Counter(tape.decode())
    print('focus' if focus else 'global', len(tape), dict(sorted(counts.items())))
    assert set(counts) <= set(CODES) and counts['?'] and (not focus or counts['C'])
    name = 'focus' if focus else 'global'
    archive = ROOT/(name+'.codes.gz')
    if '--write' in sys.argv:
        archive.write_bytes(gzip.compress(bytes(tape), mtime=0))
    assert gzip.decompress(archive.read_bytes()) == tape
    return dict(axes=grid, order=list(grid), counts=counts, subcounts=hist,
                length=len(tape), sha256=sha256(tape).hexdigest())


if __name__ == '__main__':
    scalars()
    witness()
    result = dict(scale=S, codes=CODES, unit=UNIT, tilted=TILT,
                  global_cover=cover(False), focus_cover=cover(True))
    path = ROOT/'cover.json'
    content = json.dumps(result, indent=2, sort_keys=True)+'\n'
    if '--write' in sys.argv:
        path.write_text(content)
    assert path.read_text() == content
