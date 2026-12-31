"""H43. Replay the signed leaves and all intervening continuous inclusions."""
from __future__ import annotations

import csv
from fractions import Fraction as Q
from math import ceil, floor
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('assertions are required')

HERE = Path(__file__).resolve().parent
PREV = HERE.parent/'round-7'
sys.path.insert(0, str(PREV))
from focus7 import BLO, G, L, H, vmin, vmax, grid, profile, v, UNIT, GAP

HEAD = 'id a A d D n F k l potential upper15 gap15'.split()
CASES = {
    # actual point cap, small-side mean cap, cutoff, interval for deletion,
    # secondary cutoff, secondary mass lower, sufficient edit (0 if unused)
    'A': '.501 .501 .416 .024 .030 .416 0 0',
    'B': '.501 .501 .430 .030 .035 .416 .030 0',
    'C': '.532 .510 .440 .014 .029 .440 0 .04435',
    'D': '.532 .520 .440 .014 .020 .440 0 .0357',
    'E': '.532 .525 .440 .014 .017 .440 0 .0314',
}


class Domain:
    def __init__(self, name):
        self.name = name
        p, b, t, lo, hi, r, w, edit = map(Q, CASES[name].split())
        self.p, self.b, self.t, self.hi = p, b, t, hi
        self.r, self.w = r, w
        c, C = 1-hi, 1-lo
        self.c, self.C = c, C
        assert 0 <= w <= lo < hi < Q('.04') and b <= p and r <= t
        assert (t-hi)/c > Q('.37') and L*(2-hi) > t and 2*L > t*(1+hi)
        if edit:
            al, au = Q('.432584'), Q('.432585')
            cross = (H+au*(1-au)-edit)/2
            assert cross < b*al
            assert L-t*hi > cross*(1-(L-t*hi)/p)/(1-au)
        else:
            assert b == p
        assert b*(t+r-1)+L-t*hi > 0
        assert c*(t-b/2) > t*(2*t-Q('.5'))
        assert 12*BLO > v*L and v > (1+(v-1)*hi)**4
        amin = (L-t*hi)/(b*c)
        assert Q('.433') < amin < Q('.5')
        # Use the sharper left endpoint if its exclusion is checked again.
        start = floor(amin*G)
        assert t+r+Q(start, G)*c > 1
        end = 5000
        while start < end:
            j = (start+end)//2
            if self.partial(j) is None:
                start = j+1
            else:
                end = j
        i = max(floor(amin*G), start-1)
        assert i == floor(amin*G) or self.partial(i) is None
        self.domain = i, 5000, 0, ceil(G*(1-4*L))

    def partial(self, j):
        """At right endpoint A. Exclusions here cover every smaller aspect."""
        p, b, t, c, C = self.p, self.b, self.t, self.c, self.C
        A = Q(j, G)
        miss = max(0, p-c*A-self.hi)
        base = vmin-(p-2*L)*(2*H-t)+miss*(2*L-t-(b-t)*C*A)

        def defect(r, w):
            assert p+t-r-miss > 0
            return (base+(t-r)*t*w)/(p+t-r-miss)

        delta = max(0, (t-self.r)*self.w, defect(t, 0), defect(self.r, self.w))
        assert L+delta < t
        if b*c*A < L-t*self.hi+delta:
            return None
        low = (L-t*(1-C)+delta)/C**2
        zmax = A*(1-A)
        return delta, low, floor(G*max(0, 1-b/(c*(1-A)))), ceil(G*(1-low/zmax))

    def restrict(self, box):
        i, j, m, M = box
        vals = self.partial(j)
        if vals is None:
            return None
        delta, low, m0, M0 = vals
        m, M = max(m, m0), min(M, M0)
        if m > M:
            return None
        a, A, d, D = (Q(y,G) for y in (i,j,m,M))
        z, Z = a*(1-a), A*(1-A)
        b, t, e, c, C = self.b, self.t, self.hi, self.c, self.C
        bot, top = max(low,z*(1-D)), min(Z*(1-d),b*A/c)
        if bot > top:
            return None
        assert L <= bot <= top <= Q('.25')
        x = max(0,c*c*(bot-H)-e*e*(Q('.25')-L))
        y = max(0,(1-A)*max(c*c*bot,L-t*e+delta)-A*H)
        if x*x/(e*c)+y*y/(C*Z) > vmax:
            return None

        def ext(r, w):
            assert t+r+c*A > 1
            return (b*c*A-L+t*e-(t-r)*w)/(t+r+c*A-1)

        extcap = min(e,ext(t,0),ext(self.r,self.w))
        assert 0 <= extcap <= e
        k = max(D,1-(t-extcap)/(c*(1-a)))
        l = max(D,1-(t-e)/(c*A))
        return (i,j,m,M), (k,l,top,z,Z)

    def receipt(self, prog, box, vals, n):
        k, l, top, z, Z = vals
        args = n,n//4,ceil(n*k),ceil(n*l),*box
        raw = grid(prog,args)
        U = profile(box[0])-(z*Q(box[2],G))**2/2+max(z*raw,Z*raw)
        U = Q(ceil(UNIT*U), UNIT)
        c, e = self.c, self.hi
        P = max(0,L-c*c*top)
        gap = ((v-(1+(v-1)*e)**4)*BLO-(v-1)*c**4*U)/v+(v-1)*P**2/2
        return list(map(str,(self.name,*box,*args[:4],raw,int(U*UNIT),floor(gap*UNIT))))


def split(box):
    i,j,m,M = box
    if M-m > j-i and M-m > 1:
        x = (m+M)//2
        return (i,j,m,x), (i,j,x,M)
    assert i+1 < j
    x = (i+j)//2
    return (i,x,m,M), (x,j,m,M)


def replay(domain, prog, rows):
    index = 0
    gaps, caps = [], []

    def read(box):
        nonlocal index
        result = domain.restrict(box)
        if result is None:
            return
        box, vals = result
        assert index < len(rows)
        row = rows[index]
        if list(map(int,row[1:5])) != list(box):
            for child in split(box):
                read(child)
            return
        assert domain.receipt(prog, box, vals, int(row[5])) == row
        upper, gap = map(int,row[-2:])
        assert 0 < upper < UNIT*BLO and gap > UNIT*GAP
        index += 1
        caps.append(upper)
        gaps.append(gap)

    read(domain.domain)
    assert index == len(rows) > 0
    print(domain.name, 'leaves', index, 'max U x 1e15', max(caps),
          'minimum floored gap x 1e15', min(gaps), flush=True)


def main():
    assert G == 10000 and UNIT == 10**15 and GAP == Q('1e-10')
    assert BLO == Q('.04372729422144104836') and v == Q('1.001')
    with open(HERE/'certificates'/'tail8_cells.csv',newline='') as f:
        header, *rows = csv.reader(f)
    assert header == HEAD and all(len(x)==len(HEAD) and x[0] in CASES for x in rows)
    with TemporaryDirectory() as temp:
        binary = Path(temp)/'tail8-grid'
        subprocess.run(['g++','-O3','-std=c++17',str(PREV/'focus7_grid.cpp'),
                        '-o',str(binary)],check=True)
        with subprocess.Popen([binary],stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                              text=True) as prog:
            for name in CASES:
                replay(Domain(name),prog,[x for x in rows if x[0]==name])
            prog.stdin.close()
            assert prog.wait() == 0
    print('H43 CLOSED-GLOBAL only on the stated tail subdomains. Four signatures OPEN.')


if __name__=='__main__':
    main()
