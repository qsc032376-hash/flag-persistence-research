from fractions import Fraction as F
from itertools import combinations
from random import Random

def supports(n,H,order):
    G=set(); live=set(); out=[]
    for f in order:
        G.add(f)
        if f in H:live.add(f)
        live={e for e in live if not any(tuple(sorted((e[0],z))) in G and tuple(sorted((e[1],z))) in G for z in range(n) if z not in e)}
        out.extend(tuple(sorted(e+f)) for e in live if not set(e)&set(f))
    return out

def check(n,S,A):
    a=F(len(A),n); z=[F(i in A)-a for i in range(n)];p=F(len(S),n**4)
    # scaled perturbation lambda=1/2
    lam=F(1,2); coeff=[F(0)]*5
    from math import prod,comb
    for s in S:
        for k in range(5):coeff[k]+=F(sum(prod(z[i] for i in v) for v in combinations(s,k)))/n**4
    plus=sum(lam**k*c for k,c in enumerate(coeff));minus=sum((-lam)**k*c for k,c in enumerate(coeff))
    directplus=sum(prod((1+lam*z[i])/n for i in s) for s in S);directminus=sum(prod((1-lam*z[i])/n for i in s) for s in S)
    assert plus==directplus and minus==directminus
    assert (plus+minus)/2==p+lam**2*coeff[2]+lam**4*coeff[4]
    assert abs(coeff[4])<=p
    assert coeff[2] <= (max(plus,minus,p)-p)/lam**2+lam**2*p
    if S:
        K=[len(set(s)&A) for s in S];EK=F(sum(K),len(K));E2=F(sum(comb(k,2) for k in K),len(K));var=F(sum(k*k for k in K),len(K))-EK**2
        assert coeff[2]/p==E2-3*a*EK+6*a*a
        assert var==2*coeff[2]/p+6*a*EK-12*a*a+EK-EK**2
    return coeff[2]

def main():
    rng=Random(8701);cases=0;terms=0;positive=0
    for _ in range(240):
        n=rng.randint(4,12);edges=list(combinations(range(n),2));rng.shuffle(edges);H=set()
        for u,v in edges:
            if rng.random()<.8 and not any(tuple(sorted((u,z))) in H and tuple(sorted((v,z))) in H for z in range(n) if z not in (u,v)):H.add((u,v))
        pre=sorted(H);suf=[e for e in edges if e not in H];rng.shuffle(pre);rng.shuffle(suf);S=supports(n,H,pre+suf)
        for j in range(3):
            A=set(rng.sample(range(n),rng.randint(1,n-1)));positive+=check(n,S,A)>0;cases+=1;terms+=len(S)
    print('exact rational cut checks',cases,'support occurrences',terms,'positive quadratic coefficient directions',positive,'all assertions passed')
if __name__=='__main__':main()
