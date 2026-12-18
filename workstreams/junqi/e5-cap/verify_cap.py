"""Replay the weighted path bounds and the aspect reduction using exact integers."""
from fractions import Fraction as Q
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

assert __debug__

# At fixed h the between-side variance forces z=ab at least h²/(h-sigma).
hmin = Q(".24007")
hmax = Q(".24013")
sigma = Q(".007576368")
a0 = Q(".4541")
z0 = a0*(1-a0)
assert hmin > 2*sigma and hmin**2 > (hmin-sigma)*z0
assert 1-hmax/z0 > Q(".0313")
assert 1-4*hmin < Q(".04")
B = Q(".0437272")
R = Q(".19148")
def margin(z):
    return B*(6*z-1) - (1-2*z)*(hmax*z-hmax**2/2) - 2*R*z**3

derivative = 6*B+4*hmax*z0-hmax-hmax**2-6*R/16
assert derivative > 0 and margin(z0)>0
print("aspect floor", a0, "z floor", z0)
print("aspect polynomial lower bound", margin(z0))
print("derivative lower bound", derivative)

# Rebuild the sixteen exact path bounds with checked arithmetic.
src = Path(__file__).resolve().with_name("focused_cap.cpp")
with TemporaryDirectory() as tmp:
    exe = Path(tmp)/"check"
    run(["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror", "-O3",
         "-fsanitize=undefined", "-fno-sanitize-recover=all",
         str(src), "-o", str(exe)], check=True)
    result = run([str(exe)], capture_output=True, text=True, check=True)
    print(result.stdout, end="")
upper = [Q(line.split()[-1]) for line in result.stdout.splitlines()
         if line.startswith("weighted upper ")]
assert len(upper) == 16
assert upper[0] <= Q(".19079799") < R
assert upper[1] <= Q(".18555617")
assert upper[2] <= Q(".21075825")
joint = [18535915, 18541716, 18547039, 18551359, 18554113, 18555035, 18553911,
         18550725, 18544067, 18532049, 18515679, 18494489, 18467372]
for r, target in zip(upper[3:],joint,strict=True):
    assert target-1 < 10**8*r <= target
print("All comparisons passed.")
