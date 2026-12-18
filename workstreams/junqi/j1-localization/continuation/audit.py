"""L6. Check the archived outputs without executing their production jobs."""
from fractions import Fraction as F
from pathlib import Path
if not __debug__:
    raise RuntimeError('enable assertions')
old = Path(__file__).resolve().parents[1]/'residual'
heavy,variance,high = [(old/k/'replay.log').read_text() for k in ('heavy','variance','high')]
B = F('.0437272942214410')
assert 'floor, unit 10^-8): 567604' in heavy
assert 'nonbipartite upper ceiling, 10^-12 43721671782' in variance
assert 'bipartite upper ceiling, 10^-12 43687120662' in variance
assert 'PASS variance extension to 5/10^9' in variance
assert '4087500 2685 19662250 1649941870446214' in high
cost = F(high.split('uniform upper ')[1].split()[0])
for key,margin in [('heavy coefficient',F('.00567604')-F('.005')),
                   ('variance ceiling',B-F('.043723')),
                   ('high ceiling',B-cost)]:
    assert margin>0
    print(key,margin)
