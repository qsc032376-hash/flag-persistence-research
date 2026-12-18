"""Replay a fixed table of directed potentials and verify every aspect cell."""
from fractions import Fraction as Q
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

assert __debug__
S = 10**6
H = Q('.24013')
h0 = Q('.24007')
benchmark = Q('.0437272942')
claimed = Q('.04372')

# First four entries are row cap, minimum missing fraction, row mass, internal rate.
nodes = [(400000,31300,4541,0), (500000,31300,4650,0), (500000,31300,4800,0),
         (550000,31300,5000,0), (700000,31300,5000,0), (700000,31300,5200,0),
         (700000,31300,5400,0), (700000,31300,5459,0), (S,36000,5000,0),
         (S,36000,5150,0), (S,36000,5300,0), (S,39480,5000,40000)]
variance_intervals = [(5300,5350,34700,9800),(5350,5400,33200,7300),
                      (5400,5430,32300,4200),(5430,5450,31600,2200),
                      (5450,5459,31300,700),(4541,4542,31300,64)]
variances = [0]*len(nodes)
for left, right, d, v in variance_intervals:
    for a in (left,right):
        nodes.append((S,d,a,0))
        variances.append(v)
with TemporaryDirectory() as tmp:
    exe = Path(tmp)/'verify'
    run(['g++','-std=c++17','-Wall','-Wextra','-Werror','-O3',
         str(Path(__file__).resolve().with_name('verify.cpp')), '-o', str(exe)], check=True)
    report = run([str(exe)], check=True, capture_output=True, text=True).stdout
print('row_cap minimum_holes row_mass internal T F variance potential')
print(report,end='')
scores = []
for expected, line in zip(nodes, report.splitlines(), strict=True):
    *data, score = line.split()
    assert tuple(map(int, data[:4])) == expected
    assert int(data[6]) == variances[len(scores)]
    scores.append(Q(score))
    assert 0 < scores[-1] < Q('0.25')


def check_interval(i, j):
    k1, d1, x1, _ = nodes[i]
    k2, d2, x2, _ = nodes[j]
    assert x1 < x2 and d1 == d2
    r1, r2 = Q(x1,10000-x1), Q(x2,10000-x2)
    def chord(x):
        r = Q(x,100000-x)
        assert r1 <= r <= r2
        return (scores[i]*(r2-r) + scores[j]*(r-r1))/(r2-r1)
    assert 1-4*h0 < Q('.04')
    largest = 0
    for t in range(10*x1,10*x2):
        left, right = Q(t,100000), Q(t+1,100000)
        z1, z2 = left*(1-left), right*(1-right)
        assert right <= Q(1,2) or left >= Q(1,2)
        z = max(z1,z2)
        assert (1-Q(d1,S))*min(z1,z2) >= H
        if variances[i]:
            assert variances[i] == variances[j]
            # The numerator decreases in h, increases in z, and decreases in sigma.
            residual = h0-Q('.007576368')-h0*h0/z
            assert residual <= Q(variances[i],S)*left*(1-right)**2
        upper = z*H-H**2/2+z**2*max(chord(t),chord(t+1))
        assert upper < claimed
        largest = max(largest,upper)
    print(f'rows [{x1},{x2}] at cap {min(k1,k2)} ceiling in 1e-10 units',
          -(-largest*10**10//1))

for ij in [(0,1),(1,2),(2,3),(4,5),(5,6),(6,7),(8,9),(9,10)]:
    check_interval(*ij)

for i in range(12,len(nodes),2):
    check_interval(i,i+1)
for i in (8,11):
    assert 1-4*H >= Q(nodes[i][1],S)
    upper = H/4-H**2/2 + scores[i]/16
    assert upper < claimed
    print(f'balanced node {i} upper', upper, 'ceiling in 1e-10 units',-(-upper*10**10//1))
assert claimed < benchmark

# Unit weights, full focused aspect interval, conditional stationarity.
assert scores[3] < Q('.19148')
print('stationary unit potential', scores[3], '< .19148')

# The fixed two-patch example from E6, with any allowed biregular second mask.
k = Q('.000847592')/Q('.0049')
s = Q('.0049')/k
assert Q('.02')+s < Q(1,2) and 0 < 4*k < 1
d = Q('.02')/4+s*k
assert d == Q('.0099') and Q(1,4)-d == Q('.2401')
assert 4*s*k == Q('.0196') and 2*max(k,Q(1,4)) == Q(1,2)
sigma = d-Q('.02')/16-s*k*k-(Q('.02')**2+(4*s*k)**2)/4
assert sigma == Q('.007606368')
patch = Q('.2401')/4-Q('.2401')**2/2 + scores[3]/16
print('two patches upper', patch, 'ceiling in 1e-10 units',-(-patch*10**10//1))
assert patch < Q('.043124')

# Rational host constructions, identified in the canonical chart. Which of
# x or y is the maximum degree p does not change the fixed scoring cut.
def example(a, first, fifth, orientation, left, right):
    h = Q('.2401')
    sigma = Q('.007606368')
    b = 1-a
    z = a*b
    delta = z-h
    col = delta/b
    row = 1-sigma/delta-col
    subset = delta/row
    assert 0 < subset < a and 0 < row < b and 0 < col < subset
    assert row/b == col/subset and col/a <= Q('.04')
    assert (a-subset)*b+subset*(b-row) == b*(a-col) == h
    assert h-((a-subset)*b**2+subset*(b-row)**2+b*(a-col)**2) == sigma
    assert Q('.24007') < h < H and Q('.007576368') < sigma < Q('.007636368')
    p = max(b,a-col)
    assert b != a-col and p != Q(1,2)
    internal = 0 if p == b else col*(b-row)
    canonical = p*(1-p)-h+internal
    x,y = sorted((p,1-p))
    assert (x if orientation == 'x' else y) == p
    assert 32*x > first and 32*x < first+1 and 31-first < 32*y < 32-first
    assert fifth < 64*canonical < fifth+1 and 2*internal <= canonical
    r = a/b
    k1, d1, a1, _ = nodes[left]
    k2, d2, a2, _ = nodes[right]
    assert S*row/b <= min(k1,k2) and S*delta/z >= max(d1,d2)
    r1, r2 = Q(a1,10000-a1), Q(a2,10000-a2)
    assert r1 <= r <= r2 and r1 < r2
    bound = (scores[left]*(r2-r)+scores[right]*(r-r1))/(r2-r1)
    upper = z*h-h**2/2+z**2*bound
    assert upper < claimed
    print(f'cell ({first},{31-first},0,0,{fifth},0,0) p={orientation}',
          'a',a,'p',p,'i',internal,'D',canonical,
          'ceiling in 1e-10 units',-(-upper*10**10//1))

assert 2*h0 > Q(15,32)
example(Q('.46'),14,0,'y',0,1)
example(Q('.49'),15,0,'y',2,3)
example(Q('.512'),15,0,'x',4,5)
example(Q('.518'),15,1,'x',4,5)
example(Q('.52'),15,1,'y',4,5)
print('All directed and rational bounds passed.')
