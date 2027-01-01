"""H67: two-sided retained-clock certificates, exact arithmetic and examples."""
from contextlib import ExitStack
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "round-10"))
from focus10 import forward_source, reverse_source, grid, oracle, profile, up, BLO

F = Q
lo, hi = F('.014'), F('.021')
fill, high, cap = F('.027'), F('.485'), F('.501')
PROFILES = (
    ('A', F('.288'), F('.013'), 4930, 5000, F('.0435175')),
    ('B', F('.4'), F('.050'), 4780, 4860, F('.043435')),
    ('B', F('.4'), F('.050'), 4860, 4930, F('.043435')),
    ('B', F('.4'), F('.050'), 4930, 5000, F('.043435')),
)
TERMINALS = (
    F('4413718307359056779809/1920800000000000000000000'),
    F('1248284427068057329701/1920800000000000000000000'),
    F('5690578516545028388343/7683200000000000000000000'),
    F('9251845377072117349417/11524800000000000000000000'),
)
CEILINGS = tuple(map(F, ('.043517464664864', '.043434033458650',
                        '.043290939982648', '.043143695391925')))


def arithmetic():
    s = F('.080')
    assert (high - s) / (1 - s) > F('.4')
    assert F('.288') - s > 1 - 2 * high + s
    assert hi + F('.013')*(1-hi) == F('.033727')
    assert 2*(F('.288') - F('.033727')) == F('.508546')
    assert (1-lo)*F('.507') == F('.499902') < F('.508546')
    assert 2*(F('.4') - s) == F('.640') > 1-high
    h0, eta = F('.24007'), F('.002')
    for d in (lo, lo + eta, hi):
        H = h0 - F('.24')*d - (high-F('.24'))*min(d-lo, eta)
        c = 1-d
        assert H > max(cap*c*F('.478'), (1-fill)*c*c/4)
    v = F('1.30')
    assert v > (1+(v-1)*hi)**4
    for label, U, threshold in [('A', F('.0435175'), F('1.01e-5')),
                               ('B', F('.043435'), F('2.75e-5'))]:
        gap = ((v-(1+(v-1)*hi)**4)*BLO-(v-1)*(1-hi)**4*U)/v
        assert U < BLO and gap > threshold
        print('H67', label, 'gap', gap)


def examples():
    for label, K, M, L, km, kdf, mdf, ldf, kappa in (
        ('A', F('.487'), F('.005'), F('.008'), F('.75'),
         F('4734057/9740000'), F('1471/4000'), F('487/2500'),
         F('2117/100860')),
        ('B', F('.472'), F('.020'), F('.008'), F('.89'),
         F('57497/118000'), F('1344/3125'), F('118/625'),
         F('2077/100860')),
    ):
        assert K+M+L == F('.5')
        kl, mm = F('.4'), F('.5')
        h = F('.2401')
        kk = (h-2*K*M*km-2*K*L*kl-M*M*mm)/(K*K)
        assert 0 < kk < 1
        assert kk == (F('1166591/1185845') if label == 'A' else F('55019/55696'))
        fk, fm, fl = K*kk+M*km+L*kl, K*km+M*mm, K*kl
        assert (fk,fm,fl) == (kdf,mdf,ldf)
        assert high <= fk < cap and F('.288') <= fm < high and fl < F('.24')
        assert M > F('.002') and lo <= 2*L <= hi and 2*(L+M) <= F('.080')
        assert 2*K*kk > K  # common-neighbor uniqueness of the K split
        assert K*fk+M*fm+L*fl == h
        H = h-2*L*fl
        a = K+M
        Okk, Okm, Omm = K*K*(1-kk), K*M*(1-km), M*M*(1-mm)
        assert Omm > 0
        deficit = M*(a-fm)  # M has no incidence to the deleted L
        assert deficit == Okm + Omm
        assert a*a-H == Okk+2*deficit-Omm
        assert a*a-H == Okk+2*Okm+Omm
        assert 1-H/(a*a) == kappa <= fill
        assert M/a < (F('.013') if label == 'A' else F('.05'))
        if label == 'B':
            assert fm > F('.4')
        # Both medium assignments have zero common K-neighbor mass across them.
        # Since both masses exceed .002, deleting <= .002 cannot leave only one.
        print('H67 center', label, 'K-K', kk, 'degree', fk, fm, fl,
              'H', H, 'kappa', kappa, 'medium cross holes', Omm)


def ceilings():
    with TemporaryDirectory() as tmp, ExitStack() as stack:
        def build(name, source):
            cpp = Path(tmp)/(name+'.cpp')
            cpp.write_text(source)
            exe = cpp.with_suffix('')
            subprocess.run(['g++', '-std=c++17', '-O3', '-fsanitize=signed-integer-overflow',
                            '-fno-sanitize-recover=all', str(cpp), '-o', str(exe)], check=True)
            return stack.enter_context(subprocess.Popen([str(exe)], stdin=subprocess.PIPE,
                                                        stdout=subprocess.PIPE, text=True))
        f, r = build('forward', forward_source()), build('backward', reverse_source())
        slow = oracle()
        for row,(lab, theta, ef, a, A, U) in enumerate(PROFILES):
            for n in (48,80,280):
                def side(t,w):
                    return ceil(n*max(fill, 1-(t-hi)/((1-hi)*w)))
                p1, p2 = 1-F(a,10000), F(A,10000)
                K, L = side(theta,p1), side(theta,p2)
                K0, L0 = side(high,p1), side(high,p2)
                EE = ceil(n*ef)
                assert 0<K0<=K<n/2 and 0<L0<=L<n/2
                assert F(270,10000)*n <= min(K,L,K0,L0)
                args = (n,n//4,K,L,a,A,0,270,K0,L0,EE,EE,270)
                psi = grid(f,args)
                print(*args,file=r.stdin,flush=True)
                assert psi == F(int(r.stdout.readline()),48*n**4*10**19*(n//4)**2)
                if n < 280:
                    assert psi == slow(args)
                z = F(a,10000)*(1-F(a,10000))
                top = F(up(profile(a)+max(z*psi,psi/4)))
                if n == 280:
                    assert psi == TERMINALS[row] and top == CEILINGS[row] and top < U < BLO
                print('H67 cell',lab,*args,'psi',psi,'upper',up(top),flush=True)
        for proc in (f,r):
            proc.stdin.close()
            assert proc.wait() == 0
        print('PASS H67 4 full ceilings, both directions, 8 small Python checks')

if __name__ == '__main__':
    arithmetic()
    examples()
    ceilings()
