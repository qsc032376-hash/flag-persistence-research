"""Check all extended high-tail cells, the two end regimes and the margin."""
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run

if not __debug__:
    raise SystemExit("assertions required")


def checked(tmp, cmd):
    print("$", *cmd, flush=True)
    cp = run(cmd, cwd=tmp, text=True, stdout=-1)
    print(cp.stdout, end="")
    print("exit", cp.returncode, flush=True)
    cp.check_returncode()
    return cp.stdout


with TemporaryDirectory() as tmp:
    here = Path(__file__).resolve().parent
    (Path(tmp)/'extension.cpp').write_bytes((here/'extension.cpp').read_bytes())
    checked(tmp, ['timeout', '60', 'c++', '-std=c++17', '-O3', '-fsanitize=undefined',
                  '-fno-sanitize-recover=all', 'extension.cpp', '-o', 'extension'])
    data = checked(tmp, ['timeout', '320', './extension'])
    summary = list(map(int, data.strip().splitlines()[-1].split()))
    assert summary == [4087500, 2685, 19662250, 1649941870446214]

sig = F('.040875')
lo = F('.1945')
dh = F(150, 10**8)
hi = lo + 2685*dh
assert hi-4*hi*hi < sig <= hi-dh-4*(hi-dh)**2
assert lo-4*lo*lo-sig < F('.003')
print("last endpoint", hi, "terminal variance", hi-4*hi*hi-sig)
old = F('.040899')
assert old-sig == F(24,10**6)
t = F(1,4)
small = (t-lo)**2/2
for i in range(1,501):
    u = 1+F(i,500)
    next_t = (u**4-u*u+2*u)/(2*(1+u*u)**2)
    small += (next_t-t)*max(0,u/(1+u*u)**2-lo)
    t = next_t
assert small > F('.0016541')


def atan(x, n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))


assert 16*atan(F(1,5),7)-4*atan(F(1,239),4) < F(355,113)
required = F('.0437272942214410')
loss = F(summary[-1],10**18)
assert loss < small
upper = F(1,48)+F(355,113*128)-loss
print("uniform upper", upper)
print("margin to", required, required-upper)
assert required-upper > F(2,10**7)
print("PASS extended high tail, loss > 2/10^7 below the benchmark")
