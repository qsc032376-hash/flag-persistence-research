"""H46+47. Sorted deletion and reserved fill prices allowing monochromatic edges."""
from fractions import Fraction as Q
from pathlib import Path
from math import ceil
from tempfile import TemporaryDirectory
import subprocess
from tail9 import change, checker_source, grid, profile, G, BLO, up

if not __debug__:
    raise RuntimeError("assertions required")

A0, A1, BUDGET = map(Q, (".4996", ".5004", ".0206"))
BANDS = [(12, 300), (18, 283), (22, 268), (26, 246), (30, 226),
         (33, 196), (36, 172), (38, 144), (40, 130)]


def check(sp):
    n, v = 480, Q("1.001")
    e0, k0, spent = Q(0), Q(1), Q(0)
    gaps, robust = [], []
    for r, cut in BANDS:
        e, k = Q(r, 1000), Q(cut, n)
        assert e0 < e < A0 and 0 < k < k0
        c = 1-e
        lo, hi = (A0-e)/c, (A1-e)/c
        assert 0 < lo < hi < Q(1, 2)
        a, A = int(G*lo), ceil(G*hi)
        z = Q(a, G)*(1-Q(a, G))
        Z = Q(A, G)*(1-Q(A, G))
        l = ceil(n*Q(".045")*A0/(A0-e))
        assert Q(l, n) <= Q(".05")
        D = ceil(G*min(BUDGET/A0, (BUDGET-spent)/(A0-e)))
        assert 0 < Q(D, G) <= min(k, Q(l, n))
        args = (n, 120, cut, l, a, A, 0, D)
        psi = grid(sp, args)
        fee = Q(0)
        if 2*cut >= n:
            H = z*(1-Q(D, G))
            I = (Q(1, 2)*Q(D, G))**2/(4*k*(1-k))
            assert I < Q(1, 2)-2*H
            fee = I*(Q(1, 2)-2*H-I/2)
        U = Q(up(profile(a)+max(z*psi, Z*psi)+fee))
        P = A0*max(Q(0), e-BUDGET)
        coeff = v-(c+e*v)**4
        gap = (coeff*BLO-(v-1)*c**4*U)/v+(v-1)*P**2/2
        print("band", r, *args, "psi", psi, "fee", fee, "U", up(U),
              "gap", gap, flush=True)
        assert coeff > 0 and gap > Q("6e-9")
        spent += (e-e0)*k
        gaps.append(gap)
        # A single perturbation for pre-deletion plus the selected band.
        assert U < BLO
        left = c*(1-Q(".0004"))
        coeff2 = v-(left+(1-left)*v)**4
        robust_gap = (coeff2*BLO-(v-1)*left**4*U)/v+(v-1)*(1-Q(".0004"))**4*P**2/2
        assert coeff2 > 0 and robust_gap > Q("2e-9")
        robust.append(robust_gap)
        e0, k0 = e, k
    print("pre-deletion 1/2500 minimum gap", min(robust))
    assert spent > BUDGET
    print("disjoint bands", spent, "excess", spent-BUDGET, "minimum gap", min(gaps))


if __name__ == "__main__":
    src = change(checker_source(), "n*a*B*D;", "n*a*B*(2*k>=n ? D*19/20 : D);")
    with TemporaryDirectory() as folder:
        cpp = Path(folder)/"oddstrip.cpp"
        exe = cpp.with_suffix("")
        cpp.write_text(src)
        subprocess.run(["g++", "-std=c++17", "-O3", str(cpp), "-o", str(exe)], check=True)
        with subprocess.Popen([str(exe)], stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, text=True) as sp:
            try:
                check(sp)
            finally:
                sp.stdin.close()
            assert sp.wait() == 0
    assert (Q('.25')-Q('.24007')+Q('.00036'))/A0 < BUDGET
    assert 480*10**7*413*480**2*120**2 < 10**23
    assert Q('.50019')/(1-Q('.0004')) < A1
    assert (Q('.25')-Q('.24007')+Q('.00035'))/((1-Q('.50019')-Q('.0004'))*(1-Q('.0004'))) < BUDGET
