"""Exact integer interval upper bound for triangle-free normal prefixes.
All densities are scaled by R^2; vertex masses by R. No floats in decisions.
"""
from math import isqrt,lcm
from fractions import Fraction as F
from pathlib import Path
import csv,sys

def ceildiv(a,b):return -(-a//b)
def envelope(t,R2):
    # rational u <= inverse t(u), E decreasing for u>=1
    Q=10**6
    lo=Q; hi=2*Q
    def good(p):
        return (p**4-p*p*Q*Q+2*p*Q**3)*R2 <= 2*(Q*Q+p*p)**2*t
    while good(hi):hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if good(m):lo=m
        else:hi=m
    return ceildiv(lo*Q**3*R2,(Q*Q+lo*lo)**2)

def cert(d=F(484,1000),N=4000,T=3000, h=None, robust=False):
    R=4*lcm(N,T,d.denominator,1 if h is None else h.denominator)
    R2=R*R; D=int(d*R); eps=R-2*D
    assert eps>0 and d>0
    hR=None if h is None else int(h*R2)
    grid=[]
    for i in range(1,N+1):
        a=(i-1)*R//N; s=i*R//N
        q=(R-a)**2//2
        # even R/N, exact q and s/2
        b=min(R2//4+eps*s,((R-D)*R+eps*s)//2) if h is None else min(hR+eps*s,(R-D)*R-hR)
        # Optional H[W] lower bound: w(d-s)_+/2, at upper s.
        deficit=0 if robust else max(0,(R-s)*(D-s)//2)
        grid.append((s,q+b-deficit,q+(R-D)*s,s*s//4))
    # Integrate [0,1/4] with prefix cap. For fixed h<1/4 use min(t,h).
    first=F(1,32) if h is None else h/4-h*h/2
    step=R2//(4*T); assert step*4*T==R2
    total=0;rows=[]
    for j in range(T):
        t=R2//4+j*step
        e=envelope(t,R2)
        if hR is not None:e=min(e,hR)
        best=0
        for s,A,V,cap in grid:
            # For s in cell, A>=t+eps*k, V>=t+L+eps*k.
            A-=t;V-=t
            if A<0 or V<=0 or cap<=best:continue
            K=min(s//2,ceildiv(A,eps))
            if K<=0:continue
            if V<cap+eps*(s//2):
                # unique crossing k(s-k)=V-eps*k in [0,s/2].
                disc=(s+eps)**2-4*V
                assert disc>=0
                root=ceildiv(s+eps-isqrt(disc),2) # upward root
                K=min(K,root)
            U=min(cap,K*(s-K),V)
            if U>best:best=U
            if best>=e:
                best=e;break # static cap already attained by upper estimate, not necessarily by graph
        U=min(best,e)
        total+=U
        rows.append((j,t,R2,e,U))
    value=first+F(total,4*T*R2)
    name=f'degree_{d.numerator}_{d.denominator}'+('' if h is None else f'_h{h.numerator}_{h.denominator}')+('_robust' if robust else '')+'.csv'
    with (Path(__file__).parent/name).open('w') as f:
        w=csv.writer(f);w.writerow(['bin','t_scaled','density_scale','static_upper_scaled','combined_upper_scaled']);w.writerows(rows)
    print('d',d,'h',h,'N',N,'T',T,'R',R,'robust',robust,'upper',value,'decimal',float(value),'excluded',value<F(437272,10**7),flush=True)
    return value
if __name__=='__main__':
    d=F(sys.argv[1]) if len(sys.argv)>1 else F(484,1000)
    N=int(sys.argv[2]) if len(sys.argv)>2 else 4000
    T=int(sys.argv[3]) if len(sys.argv)>3 else 3000
    h=F(sys.argv[4]) if len(sys.argv)>4 and sys.argv[4]!='-' else None
    cert(d,N,T,h, len(sys.argv)>5 and sys.argv[5]=='robust')
