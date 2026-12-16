"""Exact small-graph and analytic boundary regressions. Not used to prove the continuum."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("enable assertions")


def graph(n, links, bits):
    edges = [e for j,e in enumerate(links) if bits>>j&1]
    adj = [set() for _ in range(n)]
    for i,j in edges:
        adj[i].add(j)
        adj[j].add(i)
    candidates = [(i,j) for i,j in edges if not adj[i]&adj[j]]
    mu = 1-F(2*len(edges),n*n)
    z = min(F(1,2),1-F(max(map(len,adj)),n))
    for mask in range(1<<len(candidates)):
        marks = [(i,j) for k,(i,j) in enumerate(candidates) if mask>>k&1]
        w = [F(min(len(adj[i]),len(adj[j])),n) for i,j in marks]
        R = sum((1/x for x in w),F(0))/(n*n)
        basic = sum(((1-z)/x+x/z-2 for x in w),F(0))
        bonus = sum((max(0,1-x/z) for x in w),F(0))
        moment = max(0,1-R/z)*sum((max(0,x-2*z)/(2*(1-x)) for x in w),F(0))
        assert basic+bonus+moment <= (mu-z)*n*n
        g = [0]*n
        for i,j in marks:
            g[i]+=1
            g[j]+=1
        P = F(max(g),n)
        if 0<P<=F(1,2):
            strong = sum((1-z-x)/min(x,P)+max(0,x-z)/min(z,P) for x in w)
            assert strong <= (mu-z)*n*n
    return 1<<len(candidates)


def boundary():
    for u,E,r,T in [(2,F('.08'),F('.4'),F('.32')),(3,F('.03'),F('.3'),F('.39'))]:
        z = F(1,1+u*u)
        assert E==u*z*z and r==u*z and r*r==z*(1-z)
        assert z+E*(2*u-2)==1-2*T and z*r==E
    assert F(12,10**6)<4*F('.03')*(F('.034')*F('.3'))**2
    assert F('.4')-F('.039')>F('.3')+F('.039')
    assert 2*F('.02')*F('.005')**2==F(1,10**6)
    print('PASS shared-mark obstruction at u=2 and u=3')
    # Single signed sequence: sign and log comparison reverse under a swap.
    p = (F(1,4),-F(1,4))
    assert sum(p)==0 and F(4,10)>F(3,10)
    assert p[0]*(F(4,10)-F(3,10))>0>p[0]*(F(3,10)-F(4,10))
    print('PASS reversed endpoint order violates the signed comparison')


def delayed():
    # Keep the original chart moments and change only the rectangle size.
    records = runpy.run_path(str(Path(__file__).resolve().parent.parent/
                                 'e6-next'/'delayed'/'verify.py'))
    h,sigma = records['H'],records['SIGMA']
    M,e = F('.23'),F('.0005')
    for line,X,Y in records['DATA']:
        a,m = F(X),F(Y)
        b = 1-a
        D = a*b-h
        w = (D-b*m)/(M-m)
        u = ((b-w)*m)**2/(D-sigma-w*M*M-(b-w)*m*m-M*w*w-2*w*(b-w)*m)
        R = w+(b-w)*m/u
        assert 0<m<u<M<a and e<w<R<b
        assert D==w*M+(b-w)*m==u*R+(M-u)*w
        assert sigma==D-w*M*M-(b-w)*m*m-u*R*R-(M-u)*w*w
        assert min(a-2*M,b-2*R)>e
        assert (M-e)/a>F('.42') and (R-e)/b>F('.20')
        assert a-M>F('.07') and F('.07')**2/2>F('.0019') and D>F('.00001')
        p = max(b,a-m)
        cap = p*(1-p)-h+(0 if p==b else m*(b-R))
        x,y,_,_,d,_,_ = map(int,line.split())
        assert x<32*min(p,1-p)<x+1 and y<32*max(p,1-p)<y+1
        assert d<64*cap<d+1
        print('focus',line,'w',w,'u',u,'R',R,'p',p,'D',cap)


if __name__=='__main__':
    boundary()
    for n in range(1,6):
        links = list(combinations(range(n),2))
        k = sum(graph(n,links,b) for b in range(1<<len(links)))
        print('marked graphs',n,k)
    delayed()
