"""No solver needed. Reads fixed rational inequalities for a four-clock potential."""
from pathlib import Path
import gzip
import subprocess
import tempfile
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("enable assertions")

HERE = Path(__file__).resolve().parent
N, S = 110, 10**6
h = Q(7, 32)
r, s = Q(73224, S), Q(426777, S)
assert r+s == Q(1, 2)+Q(1, S)
assert (r-Q(1, S))*s < Q(1, 32) < (s-Q(1, S))*r
with tempfile.TemporaryDirectory() as tmp:
    exe = Path(tmp)/'verify'
    subprocess.run(['c++', '-std=c++17', '-O3', str(HERE/'check.cpp'), '-o', str(exe)], check=True)
    transcript = gzip.decompress((HERE/'potential.gz').read_bytes())
    assert 4*len(transcript) == (N+1)**4-1
    result = subprocess.run([str(exe)], input=transcript, stdout=-1, check=True)
    count, numerator = map(int, result.stdout.split())
    assert count == 4*N*(N+1)**3
    potential = Q(numerator, 2*(S*N)**4)
    score = h*h/2 + h*r*r/2 + 2*r**3*s + potential
    assert score < Q('.043335340672213')
    print('oriented inequalities', count)
    print('initial potential', potential)
    print('all orders upper', score)
    print('ceiling in 10^-15 units', -((-score*10**15)//1))
