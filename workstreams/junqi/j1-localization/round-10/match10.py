"""H51. Rational matching and full-history residual price checks."""
from fractions import Fraction as Q
from pathlib import Path
from math import ceil
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
PREV = Path(__file__).resolve().parent.parent/"round-9"
sys.path.insert(0, str(PREV))
from tail9 import checker_source, change, grid, profile, BLO, up


def integral(offset, slope, first, length):
    # Integral of (offset+slope*t)*(first+t) on [0,length].
    return (offset*first*length + (offset+slope*first)*length**2/2
            + slope*length**3/3)


def product_matching():
    a, b, x, y, z, g = map(Q, (".50", ".50", ".0225", ".005", ".125", ".0009375"))
    q, t = map(Q, (".39", ".41"))
    u, v = a-x-y, b-z
    assert 0 < g < u*z and 0 < t < u and z < q < b
    H, I = u*b+x*z+y*v-g, x*y
    S = Q(".5")-H-I
    assert H == Q(".24")
    assert (a*b-H)/(a*b) == Q(".04")
    assert max(v/b, z/b, g/(u*b)) == Q(".75")
    assert max(x/a,(y+g/z)/a) == Q(".045")
    assert max(x,y)/b < Q(".05")
    r = y*v
    c = r+(u+x-g/z)*z
    f = c+u*(q-z)
    m = f+(b-q)*t
    assert m+(b-q)*(u-t) == H
    rows = (integral(f,b-q,y,t) + integral(H,0,y+t,u-t) +
            (u*x+x*x/2)*c + v*y**3/3)
    cols = (integral(r,u+x-g/z,0,z) + integral(c,u,z,q-z)
            + integral(m,u-t,q,b-q))
    holes = x*v*r+y*z*(r+c)/2
    # Forced hole floors from both orientations of the internal X-Y.
    K0 = 2*max(x,y)
    lower = x*y*(z*(c+r)+v*r)/(2*K0)
    assert holes >= lower >= (2*I*min(z,v)/K0)**2/2
    floor = rows+cols+Q(".95")*holes
    top = H*(1-H)/2 + I*(S-H) + I*I/2 - floor
    assert top == Q(".04381857265625") > Q(".04372729422144104837")
    low, high, start, stop = map(Q, (".115", ".210", ".21", ".46"))
    terminal = H-Q(".0328")
    assert r < c < low < terminal < high < f+(b-q)*start
    assert 0 < start < t < stop < u
    assert low > Q(".538")*(S-Q(".04754"))
    reserve = Q(".95")
    # Density in di dj dk du dv. One orientation only.
    density = reserve/((stop-start)*(high-low))
    assert density*(stop-start)*(high-low) == reserve
    assert density*(b-q)*(high-low) < 1
    mass = density*(stop-start)*(b-q)*x*(high-low)**2
    assert mass == Q(".00022336875")
    assert top-mass == Q(".04359520390625") < BLO
    print("product floor",floor,"before",top,"matched",mass,"after",top-mass)
    print("slot range",low,high,"terminal starts",terminal,
          "minimum deadline",f+(b-q)*start)


def signatures():
    x, y, z, h, full = map(Q, (".015", ".02345", ".139", ".2401", ".01"))
    for p in map(Q, (".4999", ".5001")):
        b, a = p, 1-p
        v, u = b-z, a-x-y
        H = h-x*y
        D = a*b-H
        g = a*b-x*v-y*z-H
        kappa = D/(a*b)
        assert 0 < g < (u-full)*v
        rows = [(x,z+y),(y,v+x),(full,b),(u-full,b-g/(u-full)),
                (z,a-y),(v,a-x-g/v)]
        assert sum(m for m,d in rows) == 1
        assert sum(m*d for m,d in rows) == 2*h
        sigma = h-sum(m*d*d for m,d in rows)
        assert Q(".007576368") < sigma < Q(".007636368")
        assert max(d for m,d in rows) == p
        assert Q(".4996") < a < Q(".5004")
        assert Q(".0394") < kappa < Q(".0415")
        assert max(v/b,z/b,g/((u-full)*b)) < Q(".725")
        assert max(y/a,(x+g/v)/a) < Q(".047")
        assert 0 < D < Q(1,64)
        assert Q(15,32) <= min(a,b) <= max(a,b) <= Q(17,32)
        assert Q(".24007") < h < Q(".24013")
        assert y <= Q(".0235") and (y-Q(".0004")) > Q(".045")*Q(".5004")
        assert 0 < x*y < min(D/2,a*D,a*a/4)
        assert 2*h < p and h-sigma < 2*p*h
        for threshold in map(Q, (".416", ".430", ".440")):
            assert sum(m for m,d in rows if d<threshold) == x+y > Q(".035")
        # Contradictions for alternative R9 cuts, including fractional deletions.
        for c0, ratio, e in [(Q(".497"),Q(".050"),Q(0)),
                              (Q(".4996"),Q(".045"),Q(".0004"))]:
            minimum = c0*(1-e)
            assert max(z+y,v+x) < (1-ratio)*minimum
            assert u+g/(u-full) < minimum
            assert z > b-minimum
            if e:
                assert y-e > ratio*(1-c0)
            else:
                assert z < Q(".30")*minimum
        print("Focus", "L1L" if p<Q(".5") else "H1L", "p",p,"I",x*y,
              "kappa",kappa,"sigma",sigma,"low tail",x+y)


def source():
    return change(checker_source(), "n*a*B*D;", "n*a*B*(19*D/20);")


def boxes(sp):
    n, F = 488, 122
    a, d, D = map(Q, (".4996", ".0394", ".0415"))
    z = a*(1-a)
    for tag, high, low, limit in [
            ("J", ".750", ".045", ".043714"),
            ("K", ".725", ".047", ".043721")]:
        k, l = Q(high), Q(low)
        assert l*(1-a)/a < Q(".05")
        assert Q(".5") < k <= Q(".75") and D < l
        H0, I0 = z*(1-D), ((1-a)*D)**2/(4*k*(1-k))
        assert I0 < Q(".5")-2*H0
        fee = I0*(Q(".5")-2*H0-I0/2)
        K,L = ceil(k*n),ceil(l*n)
        for i,j in ((K,L),(L,K)):
            args = n,F,i,j,4996,5000,394,415
            psi = grid(sp,args)
            U = Q(up(profile(4996)-(z*d)**2/2+max(psi*z,psi/4)))
            top = Q(up(U+fee))
            assert top < Q(limit) < BLO
            print("cell", *args, "psi", psi, "U", up(U), "case",tag,
                  "fee",fee,"top",up(top),"margin >",BLO-top,flush=True)
    assert 19*415//20 == 394
    assert n*10**7*415*n**2*F**2 < 10**23


if __name__ == "__main__":
    product_matching()
    signatures()
    with TemporaryDirectory() as folder:
        cpp = Path(folder)/"reserve.cpp"
        cpp.write_text(source())
        exe = cpp.with_suffix("")
        subprocess.run(["g++","-O3","-std=c++17",str(cpp),"-o",str(exe)],check=True)
        with subprocess.Popen([str(exe)],stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE,text=True) as sp:
            try:
                boxes(sp)
            finally:
                sp.stdin.close()
            assert sp.wait() == 0
    print("PASS H51 product matching, two signatures and four orientations.")
