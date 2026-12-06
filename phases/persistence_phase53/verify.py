"""Independent small-instance checks and exact aggregate assertions."""
import csv, itertools, math
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
root=Path(__file__).parent

def rows(name):
    return list(csv.DictReader((root/name).open()))
def weights(r): return tuple(int(r[k]) for k in 'abcde')
def direct(w):
    g=[i for i,v in enumerate(w) for _ in range(v)]; n=len(g)
    H=[]; R=[]
    for u,v in itertools.combinations(range(n),2):
        (H if (g[u]-g[v])%5 in (1,4) else R).append((u,v))
    full=(1<<len(R))-1; h=len(H)
    V=[0]*(full+1)
    for s in range(full-1,-1,-1):
        adj=[0]*n
        for u,v in H+[edge for j,edge in enumerate(R) if s>>j&1]:
            adj[u]|=1<<v;adj[v]|=1<<u
        live=sum(not (adj[u]&adj[v]) for u,v in H)
        V[s]=live+max(V[s|1<<j] for j in range(len(R)) if not s>>j&1)
    return h*(h-1)//2+V[0]

def profile(w, continuum=False):
    end=w+w
    def cap(s):
        t=tuple(min(v+1,z) for v,z in zip(s,end)) if continuum else s
        chord=sum(t[i]*t[5+(i+2)%5] for i in range(5))
        mins=[min(t[i],t[i+5]) for i in range(5)]
        return (2*chord+sum(v*v for v in mins)) if continuum else (chord+sum(v*(v-1)//2 for v in mins))
    def live(s):return sum((w[i]-s[i])*(w[(i+1)%5]-s[5+(i+1)%5]) for i in range(5))
    h=live((0,)*10)
    @lru_cache(None)
    def dp(s):
        if not any(s):return cap(s)*h
        C=cap(s); L=live(s); ans=0
        for i,v in enumerate(s):
            if v:
                p=s[:i]+(v-1,)+s[i+1:]
                ans=max(ans,dp(p)+(C-cap(p))*L)
        return ans
    return dp(end)+(h*h if continuum else h*(h+1)//2)

exact=rows('exact.csv')+rows('target11.csv')
grid=rows('profile_grid.csv')
lookup={weights(r):r for r in grid}
small=[r for r in exact if int(r['n'])<=7]
for r in small:
    assert direct(weights(r))==int(r['Q'])
    assert profile(weights(r))==int(lookup[weights(r)]['upper'])
for r in exact:
    assert int(r['Q'])<int(r['bip_best'])
    assert int(r['Q'])<=int(lookup[weights(r)]['upper'])
for n in range(5,16):
    expected=set()
    for bars in itertools.combinations(range(1,n),4):
        pts=(0,)+bars+(n,);w=tuple(pts[j+1]-pts[j] for j in range(5))
        expected.add(min(tuple(z[i:]+z[:i]) for z in (w,w[::-1]) for i in range(5)))
    assert {weights(r) for r in grid if int(r['n'])==n}==expected
cert={weights(r) for r in exact}|{weights(r) for r in grid if int(r['gap'])>0}
assert all(weights(r) in cert for r in grid if int(r['n'])<=11)
cont=rows('continuum.csv')+rows('continuum_extra.csv')
r=cont[0];assert profile(weights(r),True)==int(r['numerator'])
r=next(r for r in cont if weights(r)==(5,)*5)
U=Fraction(int(r['numerator']),int(r['denominator'])); assert U==Fraction(33902,781250)<Fraction(437272,10**7)
print('Independent direct adjacency DP and generic profile recurrence:',len(small),'instances passed')
print('Exact state spaces:',sum(int(r['states']) for r in exact))
print('Positive live states:',sum(int(r['positive_states']) for r in exact))
print('Exact instances:',len(exact),'all strictly below bipartite benchmark')
print('Profile states:',sum(int(r['profile_states']) for r in grid))
print('Profile certificates:',sum(int(r['gap'])>0 for r in grid),'/',len(grid))
print('Combined certificates:',len(cert),'/',len(grid))
print('All positive C5 compositions n=5..11 covered:',sum(int(r['n'])<=11 for r in grid))
print('Continuum numerator independently checked on equal weights at resolution 2')
print('Equal-weight resolution-5 bound:',U,float(U))
