"""Exact parameter checks for (B) and finite tests for its directed fill receipts."""
from fractions import Fraction as Q
from itertools import combinations, product

a0,a1=Q(432,1000),Q(433,1000)
b0,b1=1-a1,1-a0
eps,ratio=Q(1,10**12),Q(1,10**7)
R,mu,eta=Q(48,100),Q(1,100),Q(1,10**5)
gamma=Q(1,50000)
volume=(a1*a1+b1*b1)/2
assert Q(1,100)*(Q(49,100)*(b0-Q(49,100))-3*a1*a1/16)>gamma
terminal=eta*mu*((a0-mu)*mu/2-2*b1*eta)/2
assert terminal>Q(1,10**11)>Q(2,10**12)
root_bound=Q(11,10**7)
assert root_bound**2>2*b1*eps
assert 2*a1*b1*R*128*ratio+a1*root_bound*Q(5,1000)/2+volume*eps<gamma
assert (b0-R)/(4*a1)>ratio
assert Q(3,4)*(a0-Q(5,1000))>Q(31,100)
assert 16*a1*a1*ratio<Q(2,10**4)
assert 7*Q(31,100)/8>Q(2,10)
q=Q(4799,10000)
assert R*R-2*b1*eps>q*q
assert 2*(b1-q)/(R+q)<Q(38,100)
ratio_a=1+eps/(eta-eps)
assert ratio_a<Q(1001,1000)
assert 2*(ratio_a-Q(1,2))/Q(3,2)<Q(67,100)
assert ratio_a/(2-ratio_a)<Q(101,100)
assert 2*a0/(a0-mu)<Q(205,100)
bill=Q(139,100)*(a1*a1+b1*b1-R*R)/2+Q(104,100)*(a1*mu+b1*eta)+volume*eps/a0
assert bill<Q(200,1000)<Q(99,100)*Q(205,1000)
assert a0*a0*(R*R-2*b1*eps)>(Q(205,1000)+Q(1,10**24))**2
assert ratio*R/a0<Q(3,16)
assert eps/a0*a1/2<(b0-2*eps)/4
assert 1+Q(2,10)/(Q(98,100)*(a0-Q(5,1000))-Q(2,10))<2
assert Q(2,100)*(b0-R)>=eps
assert 2*a1*16*eps<Q(2,10**4)
assert 32*ratio+ratio*R/(2*a0)<Q(3,32)
assert bill+512*eps**2<Q(99,100)*Q(205,1000)
assert (1-eps/a0)/2-32*ratio**2-256*ratio>Q(4999,10000)
print("All parameter inequalities in (B) and (B+) passed.")
print("Terminal inversion lower bound:",terminal)
print("Late fill bill upper bound:",bill)

def check(a,b):
    A=range(a)
    B=range(b)
    cross=list(product(A,B))
    bpairs=list(combinations(B,2))
    checks=0
    for states in product(range(3),repeat=a*b):
        orig={pair for pair,z in zip(cross,states) if z==2}
        present={pair for pair,z in zip(cross,states) if z>0}
        for bits in range(1<<len(bpairs)):
            adjacent=[set() for v in B]
            for i,(j,z) in enumerate(bpairs):
                if bits&(1<<i):
                    adjacent[j].add(z)
                    adjacent[z].add(j)
            # With no internal A edges this is the smallest possible debit.
            dead={(w,j) for w,j in orig if any((w,z) in present for z in adjacent[j])}
            for _,z in present-orig:
                candidate=[(w,j) for j in adjacent[z]
                           for w in A if (w,j) in orig and (w,z) in present]
                assert len(candidate)==len(set(candidate)) and set(candidate)<=dead
                checks+=1
    return checks
print("Finite directed receipt tests:",sum(check(a,b) for a,b in [(2,2),(2,3),(3,2),(3,3)]))
