"""Exact focused states that do not imply the partial chronology/cap hypotheses."""
from fractions import Fraction as Q
from pathlib import Path
if not __debug__:
    raise RuntimeError("enable assertions")

rows = Path(__file__).resolve().parents[1].joinpath('focused.chart.txt').read_text().splitlines()[1:]
for line, data in zip(rows, [('.468','.015','.060'), ('.490','.017','.045'),
                            ('.520','.0195','.050')], strict=True):
    a, m, M = map(Q, data)
    b = 1-a
    h, sig = Q('.2401'), Q('.007606368')
    D = a*b-h
    w = (D-b*m)/(M-m)
    R = 1-(sig+w*M*M+(b-w)*m*m)/D
    u = D/R
    assert 0 < u < a and 0 < w < b and 0 < m < M < u
    assert (b-w)*m+w*M == u*R == D
    assert a*b-D == h and a-M > 0 and 0 < R < b
    assert h-((a-u)*b*b+u*(b-R)**2+w*(a-M)**2+(b-w)*(a-m)**2) == sig
    assert max(R/b,M/a) > Q('.20') and min(R/b,M/a) > Q('.04')
    p = max(b,a-m)
    assert a-m != b
    i = 0 if p==b else m*(b-R)
    canonical = p*(1-p)+i-h
    x, y, _, _, d, _, _ = map(int, line.split())
    assert x < 32*min(p,1-p) < x+1 and y < 32*max(p,1-p) < y+1
    assert d < 64*canonical < d+1
    assert a-u > Q('.07') and Q('.07')**2/2 > Q('.0019') and D > Q('.00001')
    print(line,'a',a,'p',p,'canonical D',canonical,'w',w,'u',u,'R',R)
