"""Reverse checker for all grids. Optional arbitrary-precision forward checker."""
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import subprocess
from tempfile import TemporaryDirectory
from fractions import Fraction as Q
from pathlib import Path
import argparse
import inspect
from tail9 import change, joint8

if not __debug__:
    raise RuntimeError("assertions required")
CERT = Path(__file__).resolve().parent/"certificates"


def verify(job):
    name, args, mode, target = job
    src = inspect.getsource(joint8.audit)
    n, F, k, l, a, A, d, D = args
    if name != "odd9":
        # Absolute crossing clock. The additional price has no rounded reciprocal.
        src = change(src, "E = H", """E = H
            if u>2*l:
                E = min(E, p - ((-M*l*S)//((u-l)*span)))
            if v>2*k:
                E = min(E, q - ((-M*k*S)//((v-k)*span)))""")
    fill = d if name == "odd9" else D
    if mode == 2:
        fill = fill*19//20
    src = change(src, "*d*(2*w-1)", "*"+str(fill)+"*(2*w-1)")
    if mode == 1:
        src = change(src, "X.append((", """old_live = E
            E -= (-6*S*n*n*D**2*w**4)//(5*span**2)
            X.append((""")
        src = change(src, "max(dead,low-E)", "max(dead,low-old_live)")
    env = vars(joint8).copy()
    exec(src, env)
    actual = env["audit"](args)
    assert actual == target, (name, args, actual, target)
    return " ".join(map(str, (name, *args, mode, actual)))


def jobs():
    for name, token, offset, length in [
        ("tail9", "cell", 1, 10), ("joint9", "band", 2, 9), ("odd9", "grid", 1, 8)
    ]:
        lines = [s.split() for s in (CERT/(name+".log")).read_text().splitlines()
                 if s.startswith(token+" ")]
        assert len(lines) == length
        for fields in lines:
            args = tuple(map(int, fields[offset:offset+8]))
            if name == "odd9":
                mode = int(fields[9])
            else:
                mode = 2 if name == "joint9" and 2*args[2] >= args[0] else 0
            yield name, args, mode, Q(fields[fields.index("psi")+1])


def reverse(exe, job):
    name, args, mode, target = job
    n, F = args[:2]
    variant = {"tail9": 3, "joint9": 4}.get(name, mode)
    data = " ".join(map(str, (*args, variant)))+"\n"
    cost = int(subprocess.check_output([exe], input=data, text=True))
    actual = Q(cost, 48*n**4*10**19*F**2)
    assert actual == target, (name, args, actual, target)
    return " ".join(map(str, (name, *args, mode, actual)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--python", type=int, metavar="N",
                        help="Use Python integers for the first N grids instead")
    opts = parser.parse_args()
    tests = list(jobs())
    if opts.python is not None:
        assert 1 <= opts.python <= len(tests)
        with ProcessPoolExecutor(max_workers=opts.workers) as executor:
            for line in executor.map(verify, tests[:opts.python]):
                print(line, flush=True)
    else:
        with TemporaryDirectory() as folder:
            exe = Path(folder)/"backward"
            subprocess.run(["g++", "-std=c++17", "-O3", "-fsanitize=signed-integer-overflow",
                            "-fno-sanitize-recover=all", str(CERT.parent/"backward9.cpp"),
                            "-o", str(exe)], check=True)
            with ThreadPoolExecutor(max_workers=opts.workers) as executor:
                for line in executor.map(lambda test: reverse(exe, test), tests):
                    print(line, flush=True)
        print("All 27 terminal potentials matched by reverse propagation.")
