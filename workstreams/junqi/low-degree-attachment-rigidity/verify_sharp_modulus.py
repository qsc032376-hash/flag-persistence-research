"""Propagate the pinned curvature enclosure and check the extremizing family's cut formula."""
from fractions import Fraction as Q
from pathlib import Path
import re

line = next(line for line in
            (Path(__file__).resolve().parents[1] / 'exceptional-vertex-rigidity' /
             'verify_constants.log').read_text().splitlines()
            if line.startswith("F'' on [0.4325840424700965"))
interval = re.search(r'\[(-[0-9.]+), (-[0-9.]+)\]$', line)
lo, hi = -Q(interval[2]), -Q(interval[1])
left, right = (k/(2*(1+k)) for k in (lo, hi))
assert Q('.1598167563505') < left <= right < Q('.1598167563508')
print('Sharp coefficient enclosure from certified curvature:', left, right)
count = 0
for n in range(6, 49):
    for k in range(1, n//2):
        for a in range(k+1, n//2):
            for r in range(1, n-2*a):
                b = n-a-r
                best = max(x*(b-y)+y*(a-x)
                           for z in range(min(r,k)+1)
                           for x in range(k-z+1)
                           for y in [k-z-x])
                assert best == b*k
                h = a-k
                assert a*b+k*(n-k)-2*best == n*h+k*r-h*h-h*r
                count += 1
print('Integer extremizing-family cut profiles checked:', count)
