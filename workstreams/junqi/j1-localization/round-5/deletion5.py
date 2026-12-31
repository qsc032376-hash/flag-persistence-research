"""Round V. Exact scalar certificates for the optimized deletion theorem."""
from fractions import Fraction as Q
from pathlib import Path
import json
import runpy

assert __debug__, "Run with assertions enabled"
UP = Path(__file__).resolve().parents[2] / "effective-local-radius"
jets = runpy.run_path(str(UP / "verify_curvature.py"))["split_jets"]
curv = json.loads((UP / "curvature_certificate.json").read_text())
Bm, Bp = map(Q, (".04372729422144104836", ".04372729422144104837"))
am, ap = map(Q, (".43258404247009", ".43258404247010"))
assert Bm < Q(curv["B_star"][0]) < Q(curv["B_star"][1]) < Bp
assert am < Q(curv["alpha_star"][0]) < Q(curv["alpha_star"][1]) < ap


def fl(v, p=15):
    return Q(int(v * 10**p // 1), 10**p)


def fmt(v, p=15, upper=False):
    k = -int(-v * 10**p // 1) if upper else int(v * 10**p // 1)
    a, b = divmod(abs(k), 10**p)
    return ("-" if k < 0 else "") + f"{a}.{b:0{p}d}"


def bracket(f, l, r, bits=80):
    assert f(l) > 0 > f(r)
    for _ in range(bits):
        m = (l + r) / 2
        if f(m) > 0:
            l = m
        else:
            r = m
    assert f(l) > 0 >= f(r)
    return l, r


def loss(x):
    assert ap < x <= Q(1, 2)
    return fl(Bm - jets(x)[0].hi)


def gap(e, L, u, M=Q(0), I=Q(0), H=Q(0)):
    c = 1 - e
    A = u - (c + u*e)**4
    assert A >= 0 and u > 1 and L >= 0
    lam = M*M/2 + H*I + (u+1)*M*I + (u*u+u+1)*I*I/2
    g = (A*Bp - (u-1)*c**4*(Bp-L))/u + (u-1)*lam
    r = 6*Bp*c*c*e*e - M*M/2 - H*I
    s = 4*Bp*c*e**3 - M*I
    t = Bp*e**4 - I*I/2
    assert s > 0 and t > 0
    assert g == c**4*L*(1-1/u) - r*(u-1) - s*(u*u-1) - t*(u**3-1)
    return g


def slope(e, L, u, M=Q(0), I=Q(0), H=Q(0)):
    c = 1 - e
    r = 6*Bp*c*c*e*e - M*M/2 - H*I
    s = 4*Bp*c*e**3 - M*I
    t = Bp*e**4 - I*I/2
    return c**4*L/u**2 - r - 2*s*u - 3*t*u**2


assert Q(4, 27) < 4*Bp and Q(1, 32) < Bp
print("M21 central parameters")
a, b, e, h, d, R = map(Q, (".47", ".53", ".0127", ".2401", ".225", ".01"))
c = 1-e
M = e*d
H = h-M
D0 = (a-e)*b-H
D = D0/c**2
x = (a-e)/c
row, col = D0/((a-e-R)*b), D0/((a-e)*b)
assert x == Q(4573,9873) and D == Q(512650,97476129)
assert M == Q(1143,400000) and D0 == Q(".0051265")
assert (row, col) == (Q(10253,474138), Q(10253,484738))
assert max(row,col) < Q(".022")
assert x - am < Q(1,32)
u = Q(9,4)
hole = D**2/2 + D**3/(6*x*x)
print("M", M, "H", H, "D_core", D, "a_core", x)
print("relative row and column omissions", row, col)
print("coefficient A", fmt(u - (c+e*u)**4, 20))
for K, lb in [(".2116",".00006403"), (".225913194784",".00007110")]:
    L = Q(K)*(x-ap)**2 + hole
    bound = gap(e,L,u,M)
    assert bound > Q(lb)
    print("curvature", K, "loss >=", fmt(L,18), "gap >=", fmt(bound,18))
L = loss(x) + hole
l, r = bracket(lambda v: slope(e,L,v,M), Q(1), Q(4))
bound = gap(e,L,l,M)
top = bound + slope(e,L,l,M)*(r-l)
assert r < 4 and 4-(c+4*e)**4 > 0
print("direct split lower loss",fmt(L,18))
print("u optimizer bracket",fmt(l,17),fmt(r,17,True))
print("optimum certificate bracket",fmt(bound,18),fmt(top,18,True))
print("rational u=2.4 gap",fmt(gap(e,L,Q("2.4"),M),18))
# An exact mixed-edge algebra check, including nonzero I.
I = e**2/5
gap(e,L,u,M,I,H)
assert slope(e,L,Q(1),M,I,H) == c**4*L - (6*e**2-4*e**3+e**4)*Bp + (M+I)**2/2 + (H+M+I)*I

print("H25 table. e A L u gap_lower cutoff_lower cutoff_upper")
for E, X, U, minimum in [
    (5,440,1384,970891), (10,445,1146,560680),
    (14,450,1137,962905), (15,450,1060,211435),
    (20,456,1055,322160), (30,468,1037,325659),
    (47,490,1022,288788), (55,500,1001,1439),
]:
    E, X, U = (Q(z,1000) for z in (E,X,U))
    L = loss(X)
    bound = gap(E,L,U)
    assert bound > Q(minimum,10**12)
    left, right = bracket(lambda z: slope(z,L,Q(1)), E, Q(1,4))
    print(fmt(E,3),fmt(X,3),fmt(L),fmt(U,3),fmt(bound),
          fmt(left,12),fmt(right,12,True))

print("H24 family and cut ball")
Dmin = a*b - Q(".24013") - Q(".015")*(b-Q(".20"))
Dmax = a*b - Q(".24007") - Q(".011")*(b-Q(".25"))
assert 0 < Dmin <= Dmax
w = Q(".0000101") / Q(".02")
p, q = a - Q(".015") - w, b - w
rmax = Dmax / (a - Q(".015") - Q(".025"))
lmax = (a*b-Q(".24007")) / b
assert (rmax+Q(".02"))/q < Q(".10") and (lmax+Q(".02"))/p < Q(".10")
assert 1-p-q < Q(".017") and p/(p+b) > Q(".461") and a < q
for E, U in [(".015","1.65"),(".017","1.5")]:
    bound = gap(Q(E), loss(Q(".461")), Q(U))
    print("e_max", E, "u", U, "gap lower", fmt(bound))
    assert bound > Q(".000015")

# H28. Scalar checks, independent of any discretization of a history.
print("H28 residual and window constants")
gamma = 8*Bm/(1-8*Bm)
assert gamma > Q(".538")
assert 1-8*Q(3,32) > 0
kappa = (Q(1051,24576)-Q(1,32))*16
assert kappa == Q(283,1536)
assert Q(2,2)-Q(4,3)+Q(2,4) == Q(1,6)
assert Q(32,16)-1 == 1
assert (Q(32,16)-Q(3,4))/(Q(3,4)*(1+Q(3,4)*32)) == Q(1,15)
print("gamma >=", fmt(gamma), "kappa", kappa, "untouched fraction", Q(1,6))
# Exact polynomial identities. Each variable has degree at most two.
for z0 in range(3):
    for d0 in range(3):
        for u0 in range(3):
            z, d, u = map(Q,(z0,d0,u0))
            assert (d*d/2 + d*z - (d+u)**2/2 - kappa*(d+u)*(z-u)
                    == (1-kappa)*d*(z-u) - kappa*u*(z-u) - u*u/2)
            live = u
            assert ((live+d)**2/2 + (live+d)*z
                    == live**2/2 + live*(d+z) + d*d/2 + d*z)
print("residual identities verified by rational interpolation")


def root_envelope():
    """All closed (t,p) rectangles. Trial switch points give upper bounds
    without any accuracy requirement on their rational location."""
    from math import isqrt
    f = Q(".365")
    assert Q(4,11) < f < Q(1,2)
    N = 10**6

    def cap(s, l, r):
        p = max(l, min(r, s/2))
        return p*(s-p)

    def trial_sqrt(w):
        return Q(isqrt(max(0, int(w*N*N))), N)

    todo = [(Q(0),Q(1),Q(0),Q(1),0)]
    peak = Q(0)
    done = empty = depth = 0
    while todo:
        tl,tr,pl,pr,k = todo.pop()
        if pl > 1-tl or 2*pr < 1-tr:
            empty += 1
            continue
        m = min(Q(1,2), tr**2/2 + cap(Q(1),pl,pr))
        L = cap(1-tl,pl,pr)
        x = min(f,trial_sqrt(1-2*m))
        y = min(Q(1),max(f,trial_sqrt(4*L)))
        U = m*x + (f-x)/2 - (f**3-x**3)/6
        U += (y**3-f**3)/12 + L*(1-y)
        if U <= Q(".1748"):
            done += 1
            depth = max(depth,k)
            peak = max(peak,U)
        else:
            assert k < 16, (tl,tr,pl,pr,U)
            for a,b in ((tl,(tl+tr)/2),((tl+tr)/2,tr)):
                for c,d in ((pl,(pl+pr)/2),((pl+pr)/2,pr)):
                    todo.append((a,b,c,d,k+1))
    assert (done+empty)%3 == 1
    assert peak <= Q(".1748") < 4*Bm
    print("H28 clean envelope. f =",f,"closed leaves",done,
          "outside",empty,"depth",depth,"ceiling",fmt(peak,15,True))


root_envelope()

# Uniform stability for the entire ranked class.
cutoff = Bm - Q(".000002")
assert cutoff > Q(".043725083654649687")
assert (4-6*Q(".000001"))*cutoff-Q(".1748") > Q(".0001")
theta, gamma = Q(".000025"), Q(".148")
assert 4*theta == Q(".0001")
assert 1/Q(".2116")+2 < 1/gamma
assert theta/gamma < Q(".5")
assert min(theta-theta**2/gamma, Q(".000002")) == Q(".000008")/4
print("ranked stability. slope", 4*theta, "quadratic",gamma,
      "uniform quadratic", Q(".000008"))
