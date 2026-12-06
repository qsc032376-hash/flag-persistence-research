"""Lean-XXX exact interval certificate; Python 3 standard library."""
from fractions import Fraction as F
from math import isqrt
R=100000; DX=25; DD=10
B0=F(437272,10000000)
def certify(sig,e,c,dlo,dhi):
    assert 0<=sig and (e>0 or sig==0) and R//2<c<=R and dlo>e
    shift=(2*sig*sig*R+e*e-1)//(e*e) if e else 0
    worst=(F(-1),None); count=0
    for a in range(dlo,dhi,DD):
        b=min(a+DD,dhi); total=0
        eps=(sig*R+2*a-1)//(2*a)
        for j in range(0,R,DX):
            t=max(0,j-shift); T=max(0,j+DX-shift)
            l=min(R,max(isqrt(2*a*t),isqrt(4*a*t*t//(2*c-R+t)),t-eps))
            p=max(0,t//2,t-(c+1)//2)-eps; p=max(0,p)
            porig=max(0,max(j//2,j-(c+1)//2)-eps)
            A=max(a-e,porig)
            Bnum=(t+max(t-c,0))*R-2*A*T-2*(R-A)*eps+2*porig*R
            num1=Bnum+2*(A-porig)*l
            num2=2*p*R
            num3=(p*Bnum+(A-porig)*4*p*R)//(p+A-porig) if p+A-porig else num1
            num4=2*porig*R
            total+=max(0,num1,num2,num3,num4)
            count+=1
        u=F(b,4*R)-F(b*b,8*R*R)-F(a*DX*total,8*R**4)
        if u>worst[0]:worst=(u,(a,b))
    return worst,shift,count
if __name__=='__main__':
    for params in [(0,0,87000,35000,40000),(0,0,87100,35000,40000),(0,0,88000,35000,40000),(0,0,86000,10000,40000),(10,400,85000,35000,40000),(30,800,83000,35000,40000),(50,1000,81000,35000,40000),(50,1000,80000,35000,40000)]:
        (u,cell),shift,count=certify(*params)
        print(params,u,float(u),cell,shift,count,u<B0,flush=True)
