"""H49. Exact retained bounds and monotone deletion fees. No search."""
from fractions import Fraction as Q
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("assertions required")
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "round-9"))
from tail9 import checker_source, grid, profile, G, BLO, up

# Ten-thousandths. Upper masses include both sides in the original normalization.
ASPECT = (4750, 4780, 4800, 4825, 4850, 4900, 4950, 5000)
LIMIT = (310, 350, 375, 404, 425, 475, 500)
L, p, v = map(Q, (".24007", ".532", "1.001"))


def margin(U, e):
    c = 1-e
    P = max(Q(0), L-c*c/4)
    coeff = v-(1+(v-1)*e)**4
    assert coeff > 0 and U < BLO
    return (coeff*BLO-(v-1)*c**4*U)/v+(v-1)*P*P/2


def arithmetic():
    E = Q(".05")
    assert 2*L < p
    assert 1-4*(L-p*E)/(1-E)**2 < Q(".055")
    assert 4*BLO*(3-3*E)/v > Q(1,4)
    a, t, m = Q(".4995"), Q(".0375"), Q(".184")
    assert (a-t)/(1-t) == Q(".48")
    assert m*a/(a-t) < Q(".20")
    # Worst conditional tail needs every intersection counted just once.
    assert Q(".20")*(1-t/a) > m
    print("density, fee derivative and adaptive caps checked")
    print("post-deletion cap bound", m*a/(a-t), "strict trigger", (1-t/a)/5)


def run(sp):
    gaps = []
    assert len(ASPECT) == len(LIMIT)+1
    for i, j, m in zip(ASPECT, ASPECT[1:], LIMIT):
        assert i < j and 0 < m <= 500
        a, A, e = (Q(t, G) for t in (i, j, m))
        args = 480, 120, 96, 96, i, j, 0, 550
        psi = grid(sp, args)
        U = Q(up(profile(i)+max(a*(1-a)*psi, A*(1-A)*psi)))
        gap = margin(U, e)
        print("grid", *args, "psi", psi, "U", up(U), "e", e, "gap", gap, flush=True)
        assert gap > Q("5e-9")
        gaps.append(gap)
    assert min(LIMIT[2:]) == 375
    print("minimum gap", min(gaps))


if __name__ == "__main__":
    arithmetic()
    with TemporaryDirectory() as folder:
        source = Path(folder)/"bands.cpp"
        exe = source.with_suffix("")
        source.write_text(checker_source())
        subprocess.run(["g++", "-O3", "-std=c++17", str(source), "-o", str(exe)], check=True)
        with subprocess.Popen([str(exe)], stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, text=True) as proc:
            try:
                run(proc)
            finally:
                proc.stdin.close()
            assert proc.wait() == 0
