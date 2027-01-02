"""Exact arithmetic controls for H87 (no optional dependencies)."""
from fractions import Fraction as F
from itertools import permutations, combinations
from math import factorial


def check_order():
    # On six cells, each of 15 choices of g and six disjoint choices
    # of e has exactly one sixth of all permutations protected.
    n = 6
    pairs = list(combinations(range(n), 2))
    masks = [(g,e) for g in pairs for e in pairs if not set(g)&set(e)]
    counts = {m:0 for m in masks}
    for pi in permutations(range(n)):
        pos = {v:i for i,v in enumerate(pi)}
        for g,e in masks:
            if max(pos[v] for v in e) < min(pos[v] for v in g):
                counts[g,e] += 1
                key = max(pos[v] for v in e)
                assert all(not set(g)&set(f) for f in pairs
                           if max(pos[v] for v in f) <= key)
    assert all(c == factorial(n)//6 for c in counts.values())
    print("PASS",len(masks)*factorial(n),"permutation masks and safe predecessor checks")


def control():
    a,b,h,p = F(1,4),F(1,16),F(1,8),F(1,2)
    m=n=p*b*h/2
    loss=p*(1-p)*b*h
    strict=loss
    Q=p*h
    Eh=F(1,2)-h-b*(1+p*p)-2*(1-p)*b
    k=Q*Eh
    assert (m,n,loss,strict,Q,Eh,k,k/6)==(
        F(1,512),F(1,512),F(1,512),F(1,512),F(1,16),F(15,64),F(15,1024),F(5,2048))
    # Reduced guarantee for rho=r/2: exact rank-integral by
    # midpoint quadrature (linear function) at several mesh sizes.
    for N in (1,2,7,16,31,64):
        debit=sum(h/N*2*(1-p)*b*F(2*i+1,2*N)/2
                  for i in range(N))
        assert debit==F(1,512)
        restored=strict+debit
        ell=loss+debit-restored-k/6
        assert ell==-F(5,2048)
    # Six vertex types: K-selected, K-other, I, J-selected,
    # J-other, L; reconstruct Q and E_h from pair adjacency,
    # with diagonal pairs carrying half unordered mass.
    mass=[a*p,a*(1-p),a,a*p,a*(1-p),a]
    group=['K','K','I','J','J','L']
    selected=[True,False,False,True,False,False]
    W=lambda i,j: set((group[i],group[j])) in ({'I','J'},{'K','L'})
    aff=lambda i,j: W(i,j) and (selected[i] or selected[j])
    def high(i,j):
        g=set((group[i],group[j]))
        return not W(i,j) and g not in ({'K','I'},{'J','L'}) and (
            g != {'K','J'} or selected[i] or selected[j])
    dq=[sum(mass[j] for j in range(6) if aff(i,j)) for i in range(6)]
    dh=[sum(mass[j] for j in range(6) if high(i,j)) for i in range(6)]
    assert dq==[a,0,p*a,a,0,p*a]
    assert dh==[2*a,(1+p)*a,2*a,2*a,(1+p)*a,2*a]
    assert sum(x*y for x,y in zip(mass,dq))/2==Q
    assert sum(x*y for x,y in zip(mass,dh))/2==Eh
    roots=[Eh*x+Q*y for x,y in zip(dq,dh)]
    assert sum(x*y for x,y in zip(mass,roots))==4*k
    olddelta=[-a*b*p*(2-p) if g in 'KJ' else a*b*p*(2-p) for g in group]
    R=[x+y/6 for x,y in zip(olddelta,roots)]
    assert sum(x*y for x,y in zip(mass,R))==-4*ell
    print("PASS actual balanced control, reduced debit, exact signed pair/root masses",k,k/6,ell,R)


if __name__=='__main__':
    check_order()
    control()
