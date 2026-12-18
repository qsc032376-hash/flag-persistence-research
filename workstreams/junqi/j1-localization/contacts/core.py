"""J1 nonbipartite terminal cores. Exact interval verification, no optimizer."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from hashlib import sha256
import runpy

if not __debug__:
    raise RuntimeError("enable assertions")

LEVELS = Path(__file__).resolve().parents[2]/"e6-chain/levels/verify.py"
B = F(".04372729422144104836")
CUT = F(".1997")
X, U = F(".194"), F(".0434")
LAM, FRAC = F(".0375"), F(".83")
SCHEDULE = [(F(i,1000),F(k,1000)) for i,k in
            [(1,30),(2,50),(3,60),(4,70),(20,75)]]


def primitive(y,c):
    """Integral from zero to y of the increasing, piecewise convex G (one upward jump)."""
    v = c*c
    t = 4*v/5
    if y <= t:
        return y**3/(6*v)
    first = t**3/(6*v)
    if y <= v:
        return first+(y-t)*(3*(y+t)/2-2*v)
    return first+7*v*v/50+2*(y**3-v**3)/(3*v)-(y*y-v*v)/2


def upper(m, H, a, b, lo, hi):
    # r in [a,b], d in [lo,hi]. Use the limiting (or finite, see CORE.md) inequalities.
    def top(r):
        return m/2+(H-m/2)*r*r
    h = top(b)-lo
    assert h >= CUT and h-X <= SCHEDULE[-1][0]
    e = 1-a
    # Integrated t_R: h - H*r^2 - (1-r)^2/4. Increasing in (1-r).
    assert m-(m+F(1,2))*e > 0
    A = max(0,m*(1-b*b)/2-hi-(1-b)**2/4)
    v = U+(h-X)**2/2
    start = 0
    for end,c in SCHEDULE:
        assert c <= (3*m-1)*a and m > c
        # Outside vs core. First use a single chord through all t <= m.
        S = max(0, ((m*a+c)*A-c*a*e)/(m-c))
        # Also use contact concentration, clipping t at p.
        pmin = m*(1-FRAC*e)
        pmax = m*(1-FRAC*(1-b))
        tmin = c*a/(m*a+c)
        tmax = c*b/(m*b+c)
        assert tmax < pmin
        C = min((m*a+c)/max((2-5*m)*b+LAM,c+2*LAM),
                max(0,m*a-hi/LAM)/(pmax-tmin))
        S = max(S,C*(A-tmax*e-m*(FRAC*e)**2/2))
        # Both outside. Distinct from the core and mixed pair budgets.
        V = max(0,(A*A/b-c*e*e)/(2*(m-c)))
        W = max(0,(1-m)*(1-a*a)/2+hi-S-V)
        y = min(h-X,end)
        v += W*(y-start)+primitive(y,c)-primitive(start,c)
        start = y
    return v


def cover(m,limit,tape):
    H = 1-4*m+5*m*m
    assert F(4,11) <= m < F(2,5) and H >= CUT and H > m/2
    start = F('.84')
    assert m/2+(H-m/2)*start**2 < CUT
    assert (3*m-1)*start >= SCHEDULE[-1][1]
    rejected = verified = 0
    peak = (0,)
    digest = sha256()
    pending = [(start,F(1),F(0),H-CUT,0)]
    while pending:
        a,b,lo,hi,depth = pending.pop()
        if m/2+(H-m/2)*b*b-lo < CUT:
            print(m,a,b,lo,hi,'density',file=tape,sep=',')
            rejected += 1
            continue
        v = upper(m,H,a,b,lo,hi)
        if v <= limit:
            print(m,a,b,lo,hi,v,file=tape,sep=',')
            verified += 1
            peak = max(peak,(v,a,b,lo,hi))
            digest.update(f"{a} {b} {lo} {hi} {v}\n".encode())
            continue
        if depth>=42:
            raise RuntimeError((a,b,lo,hi,v))
        if b-a >= 12*(hi-lo):
            mid = (a+b)/2
            pending.extend([(a,mid,lo,hi,depth+1),(mid,b,lo,hi,depth+1)])
        else:
            mid = (lo+hi)/2
            pending.extend([(a,b,lo,mid,depth+1),(a,b,mid,hi,depth+1)])
    assert verified and peak[0]<=limit<B
    print('peel',m,'completion cap',H,'structural',rejected,'score',verified)
    print('leaves SHA256',digest.hexdigest())
    print('largest certificate leaf (value,r-,r+,d-,d+)',*peak)
    print('ceiling /1e12',-(-peak[0]*10**12//1),'target',limit,'margin',B-limit)
    print('bipartite core fraction squared lower',(CUT-m/2)/(F(1,4)-m/2))


def template():
    # Jin k=3, relabel the third Andrasfai graph to the Mobius ladder.
    adj = lambda u,v: (u-v)%8 in (1,4,7)
    colors=[None,1,2,3,4,0,1,2]
    for i,j in product(range(8),repeat=2):
        assert adj(i,j)==((3*i-3*j)%8 in (3,4,5))
        assert sum(adj(j,v) for v in (i-1,i,i+1))==1+(i==j)
        if i and j and adj(i,j):
            assert (colors[i]-colors[j])%5 in (1,4)
    assert F(23,121)<CUT
    for i,j in product(range(5),repeat=2):
        assert sum((j-k)%5 in (1,4) for k in (i-1,i,i+1))==1+(i==j)
    print('PASS template identities, proper image coloring')


if __name__=='__main__':
    template()
    old=runpy.run_path(str(LEVELS))
    assert old['bound'](14000,193999,194000)<U
    import sys
    with open(sys.argv[1], 'x') as tape:
        print('m,r_min,r_max,d_min,d_max,upper',file=tape)
        cover(F(4,11),F('.043723'),tape)
        cover(F(3,8),F('.04365'),tape)
