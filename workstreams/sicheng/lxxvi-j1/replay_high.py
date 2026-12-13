"""Run from any directory with Python 3 and a C++17 compiler."""
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
root = Path(__file__).resolve().parent
with TemporaryDirectory() as tmp:
    exe = str(Path(tmp)/"high")
    flags = ["-fsanitize=undefined", "-fno-sanitize-recover=all"] if "--sanitize" in sys.argv else []
    subprocess.run(["c++", "-std=c++17", "-O3", *flags, str(root/"high.cpp"), "-o", exe], check=True)
    data = subprocess.check_output([exe, "40899000", "2000", "7000"], text=True)
    print(data.strip())
    assert list(map(int, data.split())) == [40899000, 2000, 7000, 197022000, 1649793714680991, 1629282253322874]
h = F(".1945")
t = F(1,4)
small = (t-h)**2/2
for j in range(1,501):
    u = 1+F(j,500)
    end = (u**4-u*u+2*u)/(2*(1+u*u)**2)
    small += (end-t)*max(0,u/(1+u*u)**2-h)
    t = end
assert small > F(".0016541")
# Machin's formula with alternating bounds
def atan(x, count):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(count))
assert 16*atan(F(1,5),7)-4*atan(F(1,239),4) < F(355,113)
base = F(1,48)+F(355,113*128)
loss = F(1649793714680991,10**18)
assert loss < small
assert base-F(1629282253322874,10**18) > F(".0437272942214410")
assert base-loss < F(".0437272942214410")
print("uniform upper", base-loss)
print("margin to .0437272942214410", F(".0437272942214410")-(base-loss))
