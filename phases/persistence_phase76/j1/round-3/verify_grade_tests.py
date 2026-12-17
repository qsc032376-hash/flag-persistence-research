from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb
e=F(".1")
q=F(".0437272942214410")
p=list(map(F,[".6521",".3016",".04055",".0057",".00005"]))
b=[comb(4,j)*e**j*(1-e)**(4-j) for j in range(5)]
A=b[0]-p[0]; C=b[4]-p[4]; B=b[1]-p[1]+2*A
assert sum(p)==1 and sum(j*p[j] for j in range(5))==4*e
assert all(q*p[j]<=b[j]/12 for j in range(5))
assert A+C+B>0 and min(A,C)>=0 and B**2>4*A*C and B<0
assert [A,B-2*A,A-2*B+C,B-2*C,C]==[b[j]-p[j] for j in range(5)]
u=F(3)
f=sum(p[j]*u**j for j in range(5))/(1+(u-1)*e)**4
assert f==1+F(".0062")/F("1.2")**4>F("1.0029")
for n in range(1,6):
    es=list(combinations(range(n),2))
    for d in range(n+1):
        ins=[ij for ij in es if ij[1]<d]
        def max_live(z):
            return d-next(v for v in range(d+1) if comb(v,2)>=z)
        envelope=d*(len(es)-len(ins))+sum(max_live(z) for z in range(1,len(ins)+1))
        if n<5:
            best=0
            for order in permutations(es):
                dead=set()
                count=0
                for i,j in order:
                    if j<d:dead.update([i,j])
                    count+=d-len(dead)
                best=max(best,count)
            assert best==envelope
        else:
            # At n=5 compare in each neighbor set with the exact finite clique-growth order.
            order=[e for e in es if e not in ins]+sorted(ins,key=lambda e:(e[1],e[0]))
            dead=set();value=0
            for i,j in order:
                if j<d:dead.update([i,j])
                value+=d-len(dead)
            assert value==envelope
print("quartic obstruction, finite three-endpoint capacity and nested attainability passed")

# Check every possible four-vertex triangle-free prefix and every suffix.
es=list(combinations(range(4),2))
tri=[sum(1<<es.index(e) for e in combinations(t,2)) for t in combinations(range(4),3)]
D=[sum(1<<j for j,e in enumerate(es) if not set(e)&set(f)) for f in es]
nchecked=0
for H in range(64):
    if any(H&t==t for t in tri):continue
    orig=[i for i in range(6) if H>>i&1]
    for tail in permutations([i for i in range(6) if not H>>i&1]):
        graph=score=0
        for i in orig+list(tail):
            graph|=1<<i;dead=0
            for t in tri:
                if graph&t==t:dead|=t
            score+=(graph&H&~dead&D[i]).bit_count()
        assert score<=2
        nchecked+=1
print(nchecked,"four-point complete orders checked, maximum two disjoint credits")
