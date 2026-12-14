"""Exact independent regression of the shared chronological variance budget."""
from fractions import Fraction as Q
from itertools import combinations, product
import json


def term(a, mass):
    assert mass >= 0
    if mass == 0:
        assert a == 0
        return Q(0)
    return a*a/mass


def check(f, ms):
    n = len(f)
    avg = lambda xs: sum(xs, Q(0))/n
    mean = avg(f)
    V = avg([(x-mean)**2 for x in f])
    ds = [[x-y for x,y in zip(left,right)] for left,right in zip(ms,ms[1:])]
    assert all(x >= 0 for d in ds for x in d)
    assert all(sum(d[v] for d in ds) <= 1-f[v] for v in range(n))
    delta = [avg(d) for d in ds]
    w = [avg([x*y for x,y in zip(f,d)]) for d in ds]
    a = [x-mean*y for x,y in zip(w,delta)]
    lhs = term(V,mean)+sum(term(x,y) for x,y in zip(a,delta))
    lhs += term(V+sum(a),1-mean-sum(delta))
    assert lhs <= V
    return V, delta, w, a


def main():
    counts = dict(prefixes=0, nested_triples=0, full_suffixes=0, zero_intervals=0)
    for n in range(2,5):
        edges = list(combinations(range(n),2))
        full = (1<<len(edges))-1
        def deg(mask):
            return [sum(bool(mask>>i&1) and v in e for i,e in enumerate(edges)) for v in range(n)]
        def omission(mask):
            return [1-Q(x,n) for x in deg(mask)]
        for H in range(full+1):
            if any(all(H>>edges.index(e)&1 for e in combinations(t,2)) for t in combinations(range(n),3)):
                continue
            counts['prefixes'] += 1
            f = [Q(x,n) for x in deg(H)]
            h = Q(H.bit_count(),n*n)
            sigma = Q(sum(sum(bool(H>>edges.index(e)&1) for e in combinations(t,2))==1 for t in combinations(range(n),3)),n**3)
            missing = [i for i in range(len(edges)) if not H>>i&1]
            for labels in product(range(4),repeat=len(missing)):
                masks = [H,H,H]
                for i,label in zip(missing,labels):
                    for j in range(label,3): masks[j] |= 1<<i
                V,delta,w,a = check(f,[omission(mask) for mask in masks])
                assert V == h-4*h*h-sigma
                counts['nested_triples'] += 1
                counts['zero_intervals'] += sum(x==0 for x in delta)
            for labels in product(range(2),repeat=len(missing)):
                mid = H
                for i,label in zip(missing,labels):
                    if label: mid |= 1<<i
                V,delta,w,a = check(f,[omission(H),omission(mid),omission(full)])
                assert sum(delta)==1-Q(1,n)-2*h
                assert sum(w)==h+sigma-2*h/n
                assert sum(a)==-V
                assert sum(term(x,y) for x,y in zip(a,delta))<=V-term(V,2*h)
                counts['full_suffixes'] += 1
    h,V,d,a = Q(1,5),Q(1,1000),Q(1,10),Q(7,1000)
    single = term(V,2*h)+term(a,d)+term(V+a,1-2*h-d)
    joint = term(V,2*h)+2*term(a,d)+term(V+2*a,1-2*h-2*d)
    assert single==Q(1241,2000000)<V<joint==Q(309,200000)
    assert 0<2*(a+2*h*d)<h+Q(39,1000)
    print(json.dumps(counts,sort_keys=True))
    print('PASS exact nested-snapshot budgets and full-suffix diagonal identities')
    print('Scalar obstruction: single =',single,'joint =',joint,'V =',V)
    print('No residual-annulus coverage or new score gap certified')


if __name__ == '__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    main()
