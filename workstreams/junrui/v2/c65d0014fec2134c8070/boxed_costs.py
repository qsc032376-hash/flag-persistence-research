"""Exact regressions for bounded chronological costs; standard library only."""
from fractions import Fraction as Q
from itertools import combinations, permutations
import json


def dual(h, V, mus, beta, invn, lam, eta):
    delta = [x-y for x,y in zip(mus,mus[1:])]
    M = 1-invn-2*h
    R = (1-invn)*V-V*V/(2*h)
    b = [sum(beta[j:],Q(0)) for j in range(1,len(mus))]
    total = 2*h*sum(x*y for x,y in zip(beta,mus))-V*sum(beta)-eta*V+lam*R
    for d,bj in zip(delta,b):
        if lam:
            x = min(M,max(-2*h,-(bj+eta)/(2*lam)))
            psi = -(bj+eta)*x-lam*x*x
        else:
            psi = max((bj+eta)*2*h,-(bj+eta)*M)
        total += d*psi
    return total


def main():
    counts = dict(orders=0,partitions=0,dual_checks=0,zero_intervals=0)
    for n in range(2,5):
        edges = list(combinations(range(n),2))
        full = (1<<len(edges))-1
        def deg(mask):
            return [sum(bool(mask>>i&1) and v in e for i,e in enumerate(edges)) for v in range(n)]
        def live(H,J):
            ns=[set() for _ in range(n)]
            for i,(u,v) in enumerate(edges):
                if J>>i&1: ns[u].add(v); ns[v].add(u)
            return Q(sum(bool(H>>i&1) and not(ns[u]&ns[v]) for i,(u,v) in enumerate(edges)),n*n)
        for H in range(1,full):
            if any(all(H>>edges.index(e)&1 for e in combinations(t,2)) for t in combinations(range(n),3)):
                continue
            h=Q(H.bit_count(),n*n)
            f=[Q(x,n) for x in deg(H)]
            V=sum((x-2*h)**2 for x in f)/n
            M=1-Q(1,n)-2*h
            R=(1-Q(1,n))*V-V*V/(2*h)
            for order in permutations([i for i in range(len(edges)) if not H>>i&1]):
                masks=[H]
                for i in order: masks.append(masks[-1]|1<<i)
                ls=[live(H,J) for J in masks]
                prefix=h*h/2+h/(2*n*n)
                score=prefix+sum(ls[1:])/(n*n)
                counts['orders']+=1
                for snapshots in (masks,[masks[0],masks[0],masks[len(masks)//2],masks[-1]]):
                    ms=[[1-Q(x,n) for x in deg(J)] for J in snapshots]
                    mus=[sum(m)/n for m in ms]
                    Cs=[sum(x*y for x,y in zip(f,m))/n for m in ms]
                    delta=[x-y for x,y in zip(mus,mus[1:])]
                    aa=[x-y-2*h*d for x,y,d in zip(Cs,Cs[1:],delta)]
                    assert sum(aa)==-V
                    assert sum(a*a/d for a,d in zip(aa,delta) if d)<=R
                    for a,d in zip(aa,delta):
                        assert -2*h*d<=a<=M*d
                        counts['zero_intervals']+=d==0
                    for mode in range(3):
                        z=[min(min(m),Q(1,4)) for m in ms[:-1]]
                        theta=[Q((i+mode)%3,2) for i in range(len(delta))]
                        beta=[d*t/(2*(1-2*r)) for d,t,r in zip(delta,theta,z)]
                        D=sum(d*((1-t)*h-2*h*r*t/(1-2*r))/2 for d,t,r in zip(delta,theta,z))
                        actual=sum(b*c for b,c in zip(beta,Cs))
                        for lam,eta in ((Q(0),Q(0)),(Q(1,100),Q(-1,3)),(Q(1,2),Q(1,7))):
                            upper=dual(h,V,mus,beta,Q(1,n),lam,eta)
                            assert actual<=upper
                            assert score<=prefix+D+upper
                            counts['dual_checks']+=1
                    counts['partitions']+=1
    h,V=Q(1,5),Q(1,1000)
    delta=[Q(1,10000),Q(5999,10000)]
    R=V-V*V/(2*h)
    bad=[Q(-1,5000),Q(-1,1250)]
    good=[Q(-1,25000),Q(-3,3125)]
    for a in (bad,good):
        assert sum(a)==-V
        assert sum(x*x/d for x,d in zip(a,delta))<R
    assert bad[0]<-2*h*delta[0]
    assert all(-2*h*d<=a<=Q(3,5)*d for a,d in zip(good,delta))
    mus=[Q(3,5),delta[1],Q(0)]
    beta=[Q(0),Q(1)]
    A0=2*h*mus[1]-V
    assert dual(h,V,mus,beta,Q(0),Q(0),Q(0))-A0==Q(1,25000)==-good[0]
    assert -bad[0]+good[0]==Q(1,6250)
    print(json.dumps(counts,sort_keys=True))
    print('PASS bounded costs, diagonal energy correction, rational duals and mixed score bounds')
    print('PASS scalar energy-only obstruction: 1/5000 versus boxed optimum 1/25000')
    print('No graph counterexample or complete residual-annulus certificate')


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    main()
