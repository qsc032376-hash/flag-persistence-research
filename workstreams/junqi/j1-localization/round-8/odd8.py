"""H41. Rational inequalities and small tests of joint witness accounting."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import isqrt, ceil

if not __debug__:
    raise RuntimeError("enable assertions")

half, quarter = Q(1, 2), Q(1, 4)
B0, B1 = Q(".04372729422144104836"), Q(".04372729422144104837")
d0, d1 = Q(".22"), Q(".269")


def up(x, n=15):
    return str(ceil(x * 10**n)).zfill(n)


def witness():
    m, l = Q(".305576747"), Q(".0328")
    assert l+(half-l)*m-Q(".023")*m**3 < 4*B0
    assert half-l-3*Q(".023")*Q(".4")**2 > 0
    assert Q(".04754") < quarter and (quarter-Q(".04754"))**2 > 4*(quarter-l)**3
    assert 8*B0/(1-8*B0) > Q(".538")
    eps = Q("1e-8")
    assert 2*Q(".24007")-eps > Q(".48")
    for h, B, w in [(".24007", ".6", ".000029"), (".24007", ".52", ".0012"),
                    (".245", ".6", ".015")]:
        h, B, w = map(Q, (h, B, w))
        p = min(B, 1-3*m/2)
        assert half >= 3*m/2 and 5*half/2 > 3*m
        slack = 2*h-2*p*(1-p)+(p-m)*(2*m-p)-eps-w*(5*B/2-3*m+3*w/2)
        assert slack > 0
        print("terminal", h, "pivot side <=", B, "witness", w, "slack", slack)


def bounds(a, k, e, paid=True):
    """Return exact ceilings and the uncoupled control at the same endpoint."""
    b = 1-a
    assert Q(".49") <= a <= half and 0 <= k <= Q(".04")
    rad = Q(isqrt((2*k*10**24).__floor__())+1, 10**12) if k else Q()
    assert rad**2 >= 2*k
    t = k*(1+2*rad)
    c = 1-e
    S = quarter+(half-a)**2
    assert quarter-d1**2 > 0 and d1*b < a*a and d1 > k
    assert S*d1-a*a*b/2-d1**3/3 < 0
    assert a*b*(1-t) >= d1**2
    assert 0 <= t < 1 and 0 < e < 1 and k/4 < d0**2
    premium = 2*c/e*d0*(d0-k/(4*d0))**2
    assert premium > S
    U = B1-Q(".2116")*(a-Q(".43258404247010"))**2
    W = quarter*(1-a/2)+d1*k/4+t/8
    A = half+a*(1-k)/b
    assert 2*A*d1 < 1
    L = k/4+S*(t*t if paid else 1)
    P, R = Q(1, 8)+L/4+d1-A*d1**2, quarter+d1/2
    # Derivative in the Bernstein basis c^3, e*c^2, e^2*c, e^3.
    assert min(W-4*U, 3*R-2*P) > 0
    assert (W-4*U)*c**3+min(0, 2*P-3*W)*e+min(0, Q(1, 3)-R)*e**3 > 0
    return U*c**4+W*e*c**3+P*e**2*c**2+R*e**3*c+e**4/12


def attachment():
    for a, k, e in [(".49", ".025", ".030"), (".495", ".010", ".044"),
                    (".498", ".005", ".052"), (".50", "0", ".060")]:
        A = list(map(Q, (a, k, e)))
        score, control = bounds(*A), bounds(*A, paid=False)
        print("attachment", a, k, e, "upper 0."+up(score), "uncoupled 0."+up(control),
              "slack x1e15", (10**15*(B0-score)).__floor__())
        assert Q("0."+up(score)) < B0
    e = Q(".04")
    c = 1-e
    # Complete pentagon with masses c/2, c/4, e/2, e/2, c/4.
    w = [c/2, c/4, e/2, e/2, c/4]
    assert sum(w)==1
    h = sum(x*w[i-1] for i, x in enumerate(w))
    assert h == Q(".2404") and d0 < quarter < d1
    print("pentagon h", h, "odd edge mass", e*e/4, "witness mass in each row", c/4)


def focus(c, u, left):
    h, d = Q(".2401"), Q(".255")
    for tag, x in (("L1L", left), ("H1L", Q(".021"))):
        y = 1-c-x
        k = 1-(h-c*(d*x+u*y)-x*y)/(c*c/4)
        g = (1-k)*c/2
        assert d0 < u < d < d1 and u+d < half and 0 < k < Q(".01")
        mass_deg = [(c/2, g), (c*d, g+x), (c*u, g+y), (c*(half-u-d), g),
                    (x, c*d+y), (y, c*u+x)]
        assert sum(m for m, f in mass_deg)==1
        assert sum(m*f for m, f in mass_deg)==2*h
        s = h-sum(m*f**2 for m, f in mass_deg)
        p = max(f for m, f in mass_deg)
        assert Q(".007576368") < s < Q(".007636368")
        assert p == g+x and Q(".49") < p < Q(".501") and (p < half)==(tag=="L1L")
        I = (c/2-g)*g + c*u*y
        D = I-h+p*(1-p)
        assert 0 < D < Q(1, 64) and 0 < I < min(D/2, (1-p)*D, (1-p)**2/4)
        assert min(f for m,f in mass_deg) > Q(".1") and g>Q(".441")
        assert max(c*d+y,c*u+x) < Q(".27") < Q(".60")*Q(".488")*Q(".973")
        assert Q(".27") < Q(".88")*Q(".488")*Q(".953")
        assert c*u-(Q(".047")-1+c) > Q(".208")
        assert x+y == 1-c > (Q(".035") if c < Q(".965") else Q(".030")) and y > Q(".012") and c*(half-k) > Q(".47")
        assert 1-(c*d+y)/(1-p) > Q(".36")
        assert 2*p*h-h+s > Q(".000048")
        af = sum(m*f*abs(f-(h-s)/(2*h))/2 for m,f in mass_deg)
        assert af > Q(".000112")
        assert h-4*h*h-s-(Q(".432585")*(p-2*h))**2/(Q(".432584")*Q(".567416")) > Q(".001")
        print("Focus", tag, "e", 1-c, "h", h, "sigma", s, "pivot", p, "I", I, "D", D, "k", k)


def masks():
    """Discrete contact/death and free-slot checks, not the global hypothesis."""
    # Two overlapping pentagons sharing edges 01,02,24, A={0}, B={1,2}, E={3,4,5}.
    # 3,5 have neighbor 1 and attach to 4. Vertex 4 has neighbor 2.
    W = {(0,1),(0,2),(1,3),(1,5),(2,4),(3,4),(4,5)}
    M = {(3,4),(4,5)}
    E = sorted(set(combinations(range(6),2))-W)
    label = lambda a,b: (min(a,b), max(a,b))
    count = split = repeated = early = 0
    for order in permutations(E):
        b = {e: i+1 for i,e in enumerate(order)}
        b.update({g:0 for g in W})
        legs = {g: [(label(g[0],z),label(g[1],z)) for z in range(6) if z not in g] for g in W}
        D = {g: min(max(b[e],b[f]) for e,f in legs[g]) for g in W}
        T = max(D[g] for g in M)
        load = {}
        for g in M:
            wit = [max((e,f), key=b.get) for e,f in legs[g] if max(b[e],b[f]) <= T]
            assert wit
            for e in wit:
                assert D[g] <= b[e] <= T
                load[e] = load.get(e,0)+Q(1,len(wit))
        repeated += len(load)==1
        for e, k in load.items():
            assert k <= sum(len(set(e)&set(g)) for g in M)
        assert sum(load.values())==len(M)
        assert sum((T-b[e])*k for e,k in load.items()) <= sum(T-D[g] for g in M)
        # Cross deadline prices may use ties. Prefix promotion pays HI once.
        G = W-M
        p = {e:sum(D[g] <= b[e] for g in G) for e in b}
        assert sum(D[g]-1 for g in G) == len(E)*len(G)-sum(p.values())
        for g in G:
            rank = sum(D[h] <= D[g] for h in G)
            assert all(max(p[e],p[f]) >= rank for e,f in legs[g])
        # At each exterior-original deadline the other spoke must still be blocked.
        assert D[(3,4)]<=min(b[(1,4)],b[(2,3)])
        assert D[(4,5)]<=min(b[(1,4)],b[(2,5)])
        split += T < max(D.values())
        early += max(D[g] for g in M)<b[(1,2)]
        count += 1
    assert 0 < split < count and repeated and early
    print("nested finite histories", count, "shared event", repeated, "proper tail", split,
          "both before core event", early)


if __name__ == "__main__":
    witness()
    attachment()
    focus(Q(".966"), Q(".230"), Q(".019"))
    focus(Q(".964"), Q(".244"), Q(".020"))
    masks()
