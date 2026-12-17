"""Exact finite regressions for WEIGHTED_SCORE.md; no upstream execution."""
from fractions import Fraction as Q
from itertools import combinations, permutations
import json


def envelope(h, V, mus, beta):
    delta = [x-y for x,y in zip(mus,mus[1:])]
    M = sum(delta)
    assert h > 0 and M > 0 and all(d >= 0 for d in delta)
    b = [sum(beta[j:], Q(0)) for j in range(1,len(mus))]
    bar = sum(d*x for d,x in zip(delta,b))/M
    E = V-V*V/(2*h)-V*V/M
    B = sum(d*(x-bar)**2 for d,x in zip(delta,b))
    A = 2*h*sum(x*y for x,y in zip(beta,mus))-V*sum(beta)+V*bar
    assert E >= 0 and B >= 0
    return A,E,B


def main():
    counts = dict(prefixes=0, orders=0, mixtures=0, zero_variance=0)
    for n in range(2,5):
        edges = list(combinations(range(n),2))
        full = (1<<len(edges))-1
        def deg(mask):
            return [sum(bool(mask>>i&1) and v in e for i,e in enumerate(edges)) for v in range(n)]
        def live(H,J):
            ns = [set() for _ in range(n)]
            for i,(u,v) in enumerate(edges):
                if J>>i&1:
                    ns[u].add(v)
                    ns[v].add(u)
            return Q(sum(bool(H>>i&1) and not(ns[u]&ns[v]) for i,(u,v) in enumerate(edges)),n*n)
        for H in range(1,full+1):
            if any(all(H>>edges.index(e)&1 for e in combinations(t,2)) for t in combinations(range(n),3)):
                continue
            missing = [i for i in range(len(edges)) if not H>>i&1]
            if not missing:
                continue
            counts['prefixes'] += 1
            h = Q(H.bit_count(),n*n)
            f = [Q(x,n) for x in deg(H)]
            V = sum((x-2*h)**2 for x in f)/n
            for order in permutations(missing):
                masks = [H]
                for i in order: masks.append(masks[-1]|(1<<i))
                ms = [[1-Q(x,n) for x in deg(mask)] for mask in masks]
                mus = [sum(m)/n for m in ms]
                Cs = [sum(x*y for x,y in zip(f,m))/n for m in ms]
                ls = [live(H,mask) for mask in masks]
                ds = [(x-y)/2 for x,y in zip(mus,mus[1:])]
                prefix = h*h/2+h/(2*n*n)
                score = prefix+sum(ls[1:])/ (n*n)
                counts['orders'] += 1
                counts['zero_variance'] += V == 0
                for mode in range(3):
                    z = [Q(0) if mode==0 else min(min(m),Q(1,4)) for m in ms[:-1]]
                    theta = [Q(1) if mode==0 else Q((i+mode)%3,2) for i in range(len(ds))]
                    beta = [d*t/(1-2*r) for d,t,r in zip(ds,theta,z)]
                    D = sum(d*((1-t)*h-2*h*r*t/(1-2*r)) for d,t,r in zip(ds,theta,z))
                    A,E,B = envelope(h,V,mus,beta)
                    actual = sum(x*y for x,y in zip(beta,Cs))
                    assert max(Q(0),actual-A)**2 <= E*B
                    assert sum(d*l for d,l in zip(ds,ls)) <= D+actual
                    assert score <= prefix+D+actual
                    for t in (Q(1),Q(1,100),Q(100)):
                        bound = prefix+D+A+(t*E+B/t)/2
                        assert score <= bound
                    counts['mixtures'] += 1
    k = 1000
    h,V = Q(1,5),Q(1,1000)
    mus = [Q(3,5)*(1-Q(i,k)) for i in range(k+1)]
    beta = [Q(3,10*k)]*k
    A,E,B = envelope(h,V,mus,beta)
    assert h-4*h*h-V == Q(39,1000)
    assert h*h/2+A > Q(11,200) > Q('0.0437272942214411')
    print(json.dumps(counts,sort_keys=True))
    print('PASS exact weighted support, mixed live caps and post-insertion score bounds')
    print('Uncapped scalar relaxation: prefix+A =',h*h/2+A,'E =',E,'B =',B)
    print('FAILURE OF APPROACH: uncapped certificate exceeds benchmark even before square-root term')
    print('No full-annulus coverage or new score gap certified')


if __name__ == '__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    main()
