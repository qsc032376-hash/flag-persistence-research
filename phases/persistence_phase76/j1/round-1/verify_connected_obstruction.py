"""Exact replay for CONNECTED_OBSTRUCTION.md. Standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import lcm

def template(m, name):
    blocks = [list(range(m))] if name != "split" else [list(range(5)),list(range(5,10))]
    E = [(i,j) for B in blocks for i,j in zip(B,B[1:]+B[:1])]
    P = [0, {"shared":2,"separate":4,"split":5}[name]]
    K = [{v for u,v in E+[(j,i) for i,j in E] if u==p} for p in P]
    assert all(len(T)==2 for T in K)
    E += [(m,m+2),(m+1,m+2)]+[(p,m) for p in P]
    adj = [set() for i in range(m+3)]
    for i,j in E:
        adj[i].add(j); adj[j].add(i)
    assert all(not(adj[i]&adj[j]) for i,j in E)
    seen = {0}
    for _ in adj:
        seen |= set().union(*(adj[i] for i in seen))
    assert len(seen)==len(adj)
    return E, K

def check_cut(m,name,a,e):
    # Enumerate all box-slice extreme cuts, including fractional splitting
    # of core classes. With sum fixed, a two-variable transfer makes the
    # internal mass concave or affine, so at most one class need be split.
    E,K = template(m,name)
    U,s = 1-e,F(1,5)
    W = [e/m]*m+[U*s,U*(a-s),U*(1-a)]
    L = lcm(a.denominator,*(x.denominator for x in W))
    w = [int(x*L) for x in W]
    d = [0]*len(w)
    h = 0
    for i,j in E:
        h += w[i]*w[j]
        d[i]+=w[j]; d[j]+=w[i]
    assert F(h,L**2)==U**2*a*(1-a)+U*e*2*s/m+e**2/m
    target = int(a*L)
    unrestricted=best=h
    for mask in range(1<<len(w)):
        x = [v*((mask>>i)&1) for i,v in enumerate(w)]
        internal = sum(x[i]*x[j]+(w[i]-x[i])*(w[j]-x[j]) for i,j in E)
        unrestricted=min(unrestricted,internal)
        need = target-sum(x)
        if need<0: continue
        if not need: best=min(best,internal); continue
        for i,wi in enumerate(w):
            if x[i] or wi<=need: continue
            side = sum(x[k] for j,k in E if i==j)+sum(x[j] for j,k in E if i==k)
            best=min(best,internal+need*(2*side-d[i]))
    assert F(best,L**2)==(e**2/50 if name=="split" else e**2*(1-2*a)/m)
    assert F(unrestricted,L**2)==(e**2/50 if name=="split" else e**2*(m%2)/m**2)
    return sorted(zip(w,d)),h,best,unrestricted

def check_game(m,name,ncols):
    # All orders of all relevant unit fills via exact subset DP; credit
    # is live mass immediately before that step (finite-cell tie rule).
    E,K=template(m,name)
    killers=sorted(set.union(*K))
    c=len(killers)
    assert c==(3 if name=="shared" else 4)
    deaths=[sum(1<<(j*c+killers.index(v)) for v in N)
            for j in range(ncols) for N in K]
    end=(1<<(c*ncols))-1
    @lru_cache(None)
    def optimum(mask):
        if mask==end: return 0
        alive=sum((mask&bits)==0 for bits in deaths)
        return alive+max(optimum(mask|1<<i) for i in range(c*ncols) if not (mask>>i)&1)
    debit=2*ncols*c*ncols-optimum(0)
    assert debit==c*ncols**2
    return F(debit,(5*m*ncols)**2)

for m in (9,10):
    names=["shared","separate"]+(["split"] if m==10 else [])
    for a,e in [(F(432,1000),F(1,100)),(F(432584,10**6),F(1,500)),(F(433,1000),F(1,1000))]:
        vals=[check_cut(m,N,a,e) for N in names]
        assert vals[0]==vals[1] and all(v[:2]==vals[0][:2] for v in vals)
    for ncols in (1,2,3):
        vals=[check_game(m,N,ncols) for N in names]
        assert vals[1]-vals[0]==F(1,25*m**2)
        if m==10: assert vals[1]==vals[2]
    print("m =",m,"exact cut, degree-law and fill DP checks passed; gap",vals[1]-vals[0])

def check_color(seq):
    # Color columns use the same killer-cell convention. Check the optimum
    # for a single column of each color by a full event-subset recurrence.
    assert all(seq[i]!=seq[(i+1)%9] for i in range(9))
    assert [seq.count(c) for c in "ABC"]==[3]*3
    killers=[(c,j) for c in "ABC" for j in range(9) if c in (seq[j-1],seq[(j+1)%9])]
    bits=[sum(1<<killers.index((c,j)) for j in ((i-1)%9,(i+1)%9)) for i,c in enumerate(seq)]
    full=(1<<len(killers))-1
    value=[0]*(full+1)
    for mask in range(full-1,-1,-1):
        live=sum(not (mask&b) for b in bits)
        todo=full^mask
        best=0
        while todo:
            b=todo&-todo; todo-=b
            best=max(best,value[mask|b])
        value[mask]=live+best
    return 9*len(killers)-value[0]

d0,d1=map(check_color,("ABCABCABC","ABACBCABC"))
assert (d0,d1)==(81,67)
print("positive-degree color DP debit gap:",(d0-d1)*F(7,50*9)**2)

for T,ratio in [({0,3,6},F(2)),({0,2,4},F(4,3))]:
    def N(S): return {(i+j)%9 for i in S for j in (-1,1)}
    assert not (N(T)&T)
    assert all(sum((x-i)%9 in T for i in range(9))==3 for x in range(9))
    assert min(F(len(N(S)),k) for k in (1,2,3) for S in combinations(T,k))==ratio
print("regular incidence expansion: 2 vs 4/3; gap a^2/27")
