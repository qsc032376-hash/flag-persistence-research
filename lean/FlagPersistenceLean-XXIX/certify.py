"""XXIX exact rational certificate; Python 3 standard library only."""
from fractions import Fraction as F
from math import isqrt
R=100000; DX=25; DD=10
B0=F(437272,10000000)
def certify(sig,e,c):
    assert 0<=sig and (e>0 or sig==0) and R//2<c<=R
    shift=(2*sig*sig*R+e*e-1)//(e*e) if e else 0
    worst=(F(-1),None)
    for a in range(39000,40000,DD):
        b=a+DD; total=0
        for j in range(0,R,DX):
            t=max(0,j-shift); T=max(0,j+DX-shift)
            l=max(isqrt(2*a*t),isqrt(4*a*t*t//(2*c-R+t)),t-(sig*R+2*a-1)//(2*a))
            l=min(l,R)
            coeff=2*(a-e)-T
            v=l if coeff>=0 else R
            num=2*a*(R-b+e)*t+a*R*max(t-c,0)-(2*R-a+e)*sig*R+a*coeff*v
            num2=R*(a*(2*j-c)-sig*R)
            total+=max(0,num,num2)
        u=F(b,4*R)-F(b*b,8*R*R)-F(DX*total,8*R**4)
        if u>worst[0]:worst=(u,(a,b))
    return worst,shift
if __name__=='__main__':
    for params in [(0,0,85000),(0,0,86000),(0,0,87000),(10,400,84000),(50,1000,80000),(30,800,82000),(20,500,83000)]:
        (u,cell),shift=certify(*params)
        print(params,u,float(u),cell,shift,u<B0,flush=True)
