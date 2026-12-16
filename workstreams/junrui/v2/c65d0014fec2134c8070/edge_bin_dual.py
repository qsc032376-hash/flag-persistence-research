"""Offline exact regressions for L; no file writes or external code."""
from fractions import Fraction as F
from itertools import combinations
import json

if not __debug__:
    raise RuntimeError('assertions required')

def pos(x):
    return max(F(0), x)

counts = dict(graphs=0, thresholds=0, duals=0, uncertain_cells=0,
              forbidden_pairs=0)

def check(n, edges):
    pairs = list(combinations(range(n), 2))
    es = set(edges)
    deg = [sum(v in e for e in es) for v in range(n)]
    h = F(len(es), n*n)
    f = [F(d,n) for d in deg]
    X = [x-2*h for x in f]
    V = sum(x*x for x in X)/n
    fs = sorted(set(f))
    p = [F(f.count(x),n) for x in fs]
    d = [pa*x for pa,x in zip(p,fs)]
    m = len(fs)
    C = [[p[a]*p[b]-(p[a]/n if a==b else 0)
          for b in range(m)] for a in range(m)]
    tri_free = not any(all(tuple(sorted(e)) in es for e in combinations(t,2))
                       for t in combinations(range(n),3))
    t = [[F(sum((f[u]==fs[a] and f[v]==fs[b])+
                 (f[v]==fs[a] and f[u]==fs[b]) for u,v in es), n*n)
          for b in range(m)] for a in range(m)]
    for a in range(m):
        assert sum(t[a]) == d[a]
        for b in range(m):
            if tri_free and fs[a]+fs[b]>1:
                assert t[a][b] == 0
                C[a][b] = F(0)
                counts['forbidden_pairs'] += 1
            assert 0 <= t[a][b] <= C[a][b]
    atoms = sorted(set((x+y)/2 for x in X for y in X))
    rs = sorted(set(atoms+[F(0),atoms[0]-1,atoms[-1]+1]+
                    [(a+b)/2 for a,b in zip(atoms,atoms[1:])]))
    for r in rs:
        E = F(2,n*n)*sum(pos(r-(X[u]+X[v])/2) for u,v in es)
        P = F(2,n*n)*sum(pos(r-(X[u]+X[v])/2) for u,v in pairs if (u,v) not in es)
        Q = sum(pos(r-(x+y)/2) for x in X for y in X)/n**2
        D = sum(pos(r-x) for x in X)/n
        assert P == Q-D/n-E
        c = [[pos(r+2*h-(a+b)/2) for b in fs] for a in fs]
        candidates = [[F(0)]*m, [(r+2*h-a)/2 for a in fs],
                      [(-1)**a*F(a+1,7) for a in range(m)]]
        for y in candidates:
            z = [[pos(y[a]+y[b]-c[a][b]) for b in range(m)] for a in range(m)]
            lower = 2*sum(ya*da for ya,da in zip(y,d))-sum(
                z[a][b]*C[a][b] for a in range(m) for b in range(m))
            em = max(F(0),pos(2*h*r-V),lower)
            assert em <= E and P <= Q-D/n-em
            counts['duals'] += 1
        # Uncertain h and degree endpoints, including signed dual terms.
        eps = F(1,100)
        hlo,hhi=h-eps,h+eps
        lo,up=[a-eps for a in fs],[a+eps for a in fs]
        # Forbidden pairs must be forbidden throughout the outward cell.
        cp = [[F(0) if tri_free and lo[a]+lo[b]>1 else
               p[a]*p[b]-(p[a]/n if a==b else 0)
               for b in range(m)] for a in range(m)]
        y=candidates[-1]
        clo=[[pos(r+2*hlo-(a+b)/2) for b in up] for a in up]
        z=[[pos(y[a]+y[b]-clo[a][b]) for b in range(m)] for a in range(m)]
        dl=[p[a]*lo[a] for a in range(m)]
        du=[p[a]*up[a] for a in range(m)]
        lower=2*sum(y[a]*(dl[a] if y[a]>=0 else du[a]) for a in range(m))
        lower-=sum(z[a][b]*cp[a][b] for a in range(m) for b in range(m))
        em=max(F(0),lower,pos(2*r*(hlo if r>=0 else hhi)-(V+eps)))
        qp=sum(p[a]*p[b]*pos(r+2*hhi-(lo[a]+lo[b])/2)
               for a in range(m) for b in range(m))
        dm=sum(p[a]*pos(r+2*hlo-up[a]) for a in range(m))
        assert em<=E and P<=qp-dm/n-em
        counts['uncertain_cells']+=1
        counts['thresholds']+=1
    counts['graphs']+=1

for n in range(2,5):
    pairs=list(combinations(range(n),2))
    for mask in range(1<<len(pairs)):
        check(n,[e for j,e in enumerate(pairs) if mask>>j&1])

base=[(0,1),(2,3),(2,4),(2,5)]
check(6,base)
for k in range(1,9):
    n=6*k
    edges=[(u*k+i,v*k+j) for u,v in base for i in range(k) for j in range(k)]
    deg=[sum(v in e for e in edges) for v in range(n)]
    f=[F(d,n) for d in deg]; h=F(len(edges),n*n)
    X=[a-2*h for a in f]
    V=sum(x*x for x in X)/n
    y=[F(1,36) if a==F(1,6) else F(-1,36) for a in f]
    assert all(y[u]+y[v]<=pos(-(X[u]+X[v])/2) for u,v in combinations(range(n),2))
    E=F(2,n*n)*sum(pos(-(X[u]+X[v])/2) for u,v in edges)
    Q=sum(pos(-(a+b)/2) for a in X for b in X)/n**2
    D=sum(pos(-a) for a in X)/n
    dual=2*sum(a*b for a,b in zip(y,f))/n
    assert h==F(1,9) and V==F(5,324)
    assert E==dual==F(1,324) and Q==F(25,648)
    assert D/n==F(5,648*k)
    assert Q-D/n-E==F(23,648)-F(5,648*k)
print(json.dumps(counts,sort_keys=True))
print('PASS capacities, row sums, rational duals, endpoint thresholds and signed uncertain cells')
print('PASS 8 blow-ups: exact dual correction 1/324 versus Jensen zero')
print('Witness outside assigned density domain; residual annulus OPEN')
