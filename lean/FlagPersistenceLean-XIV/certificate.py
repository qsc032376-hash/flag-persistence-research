"""Rigorous interval certificate for prefix-only score. numpy int64 arithmetic, R=10^6.
All quantities are rounded outward. No floating point decisions."""
import numpy as np
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
import csv
R=10**6; R2=R*R
N=1000; T=1000
RHOS=[F(x,1000) for x in (1,2,3,4,5,7,10,15,20,30,40,60,80,100,150,200)]
def ceildiv(a,b):return -(-a//b)
def envelope(t):
    Q=10**6; lo=Q; hi=2*Q
    def good(p):return (p**4-p*p*Q*Q+2*p*Q**3)*R2 <= 2*(Q*Q+p*p)**2*t
    while good(hi):hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if good(m):lo=m
        else:hi=m
    return ceildiv(lo*Q**3*R2,(Q*Q+lo*lo)**2)
TS=R2//4+np.arange(T,dtype=np.int64)*(R2//(4*T)); ES=np.array([envelope(int(t)) for t in TS],dtype=np.int64)

def bound(hlo,hhi,sigma,write=False):
    assert F(1,8)<=hlo<=hhi<=F(1,4)
    H=ceildiv(hhi.numerator*R2,hhi.denominator)
    # var<=h-4h²; decreasing for h>=1/8
    var=hlo*(1-4*hlo); V0=ceildiv(var.numerator*R2,var.denominator)
    sig=ceildiv(sigma.numerator*R2,sigma.denominator)
    rows=[]
    for i in range(N):
        a=i*R//N; b=(i+1)*R//N; wlo=R-b; whi=R-a
        p=min(max(R//2,a),b); sw=p*(R-p)
        sq=isqrt(V0*sw); sq+=sq*sq<V0*sw
        A=min(2*H,b*R,ceildiv(2*H*b,R)+sq)
        rows.append((b,wlo,whi,ceildiv(whi*whi,2),sw,A,ceildiv(b*b,4)))
    b,wlo,whi,c,sw,A,cap=np.array(rows,dtype=np.int64).T
    assert max(H,sig,V0)<=R2
    new=np.minimum(ES,H); old=new.copy()
    ts=TS[:,None]
    for rho in RHOS:
        rhoR=int(rho*R); assert rhoR>0 and rhoR<=R
        g=ceildiv(sig*R,rhoR); assert g<10**16 # prevents int64 overflow for this grid
        p=rhoR*whi
        # t<=c+min(h,A)+g; t+ell'<=c+A+g
        V=c+A+g-ts
        f=(c+H+g>=ts)&(V>=0)
        U0=np.max(np.where(f,np.minimum(cap,V)+p,0),axis=1)
        old=np.minimum(old,np.maximum(rhoR*R,U0))
        # t<=c+(A+g+sw-k*w)/2. Use wlo in k constraint.
        U=2*(c-ts)+A+g+sw
        K=np.minimum(b//2,ceildiv(np.maximum(U,0),np.maximum(wlo,1)))
        K[:,wlo==0]=b[wlo==0]//2
        # for upper k, use upper b; b even, increasing k(b-k) on range
        F2=(c+np.minimum(H,A)+g>=ts)&(V>=0)&(U>=0)
        U1=np.max(np.where(F2,np.minimum(np.minimum(cap,V),K*(b-K))+p,0),axis=1)
        new=np.minimum(new,np.maximum(rhoR*R,U1))
    prefix=hhi/4-hhi*hhi/2
    oldval=prefix+F(int(old.sum()),4*T*R2); newval=prefix+F(int(new.sum()),4*T*R2)
    if write:
        name=f'certificate_{hlo.numerator}_{hlo.denominator}_{hhi.numerator}_{hhi.denominator}_{sigma.numerator}_{sigma.denominator}.csv'
        with (Path(__file__).parent/name).open('w') as f:
            wr=csv.writer(f); wr.writerow(['t_scaled','static_scaled','old_upper_scaled','new_upper_scaled','density_scale']);wr.writerows(zip(TS,ES,old,new,[R2]*T))
    print('h',hlo,hhi,'sigma',sigma,'old',float(oldval),'new',float(newval),'exact',newval,'excluded',newval<F(437272,10**7),flush=True)
    return newval
if __name__=='__main__':
    for hi in (F(1,5),F(41,200),F(21,100),F(43,200),F(11,50)):
        for sig in (F(1,10000),F(1,2500),F(1,2000)):
            bound(hi-F(1,200),hi,sig,True)
