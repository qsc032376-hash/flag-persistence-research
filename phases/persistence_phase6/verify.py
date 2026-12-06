"""Exact small-n normal-form DP, and symbolic check of global upper constant."""
from itertools import combinations
from math import pi
from fractions import Fraction as Q
import csv
from pathlib import Path

def solve(n):
    E=list(combinations(range(n),2)); m=len(E); ix={e:i for i,e in enumerate(E)}
    T=[sum(1<<ix[e] for e in combinations(t,2)) for t in combinations(range(n),3)]
    size=1<<m
    F=[-1]*size; A=[-1]*size; B=[-1]*size
    F[0]=A[0]=0
    for g in range(size):
        if g==0: continue
        p=list(range(n))
        def root(i):
            while p[i]!=i:i=p[i]
            return i
        c=n
        for i,(u,v) in enumerate(E):
            if g>>i&1:
                u,v=root(u),root(v)
                if u!=v:p[u]=v;c-=1
        basis={}; tri_edges=0
        for t in T:
            if t&g!=t:continue
            tri_edges|=t
            while t:
                j=t.bit_length()-1
                if j in basis:t^=basis[j]
                else:basis[j]=t;break
        beta=g.bit_count()-n+c-len(basis)
        a=g
        while a:
            e=a&-a; a-=e; h=g^e
            F[g]=max(F[g],F[h]+beta)
            if tri_edges&e:
                for k in (A[h],B[h]):
                    if k>=0:B[g]=max(B[g],k+beta)
            elif A[h]>=0:A[g]=max(A[g],A[h]+beta)
    assert F[-1]==max(A[-1],B[-1])
    return n,size,F[-1],max(A[-1],B[-1])

def check_constant():
    import sympy as s
    u=s.symbols('u', positive=True)
    t=(u**4-u**2+2*u)/(2*(u*u+1)**2)
    z=u/(1+u*u)**2*s.diff(t,u)
    assert s.simplify(s.diff(t,u)-(u-1)*(3*u*u-1)/(1+u*u)**3)==0
    assert s.simplify(z-(4*(u+1)/(1+u*u)**5-(3*u+7)/(1+u*u)**4+3/(1+u*u)**3))==0
    I={1:s.pi/4}
    for k in range(2,6):I[k]=s.Rational(2*k-3,2*k-2)*I[k-1]-s.Rational(1,(2*k-2)*2**(k-1))
    J=lambda k:s.Rational(1,2*(k-1)*2**(k-1))
    ans=s.simplify(s.Rational(1,32)+4*(J(5)+I[5])-3*J(4)-7*I[4]+3*I[3]); assert ans==s.Rational(1,48)+s.pi/128
    print('Upper constant:',ans,ans.evalf(20))
if __name__=='__main__':
    with open(Path(__file__).with_name('results.csv'),'w',newline='') as f:
        w=csv.writer(f);w.writerow(['n','labeled_states','global_max_GF2','normal_form_max_GF2'])
        for n in range(2,7):
            r=solve(n);w.writerow(r);print(r)
    check_constant()
