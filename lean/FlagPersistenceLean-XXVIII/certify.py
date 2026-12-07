"""XXVIII exact rational interval certificate. Python 3 stdlib only."""
from fractions import Fraction as F
R=100000
DX=25
DD=10
B0=F(437272,10000000)

def certify(sig,e,L,c):
    assert e>0 or sig==0
    shift=(2*sig*sig*R+e*e-1)//(e*e) if e else 0
    worst=(F(-1),None)
    for a in range(39000,40000,DD):
        b=a+DD
        total=0
        for j in range(0,R,DX):
            t=max(0,j-shift)
            T=max(0,j+DX-shift)
            lo,hi=0,R+1
            while hi-lo>1:
                l=(lo+hi)//2
                if a*l*l+L*l*(R-l)+sig*l*R<=a*t*R:
                    lo=l
                else:
                    hi=l
            coeff=2*(a-e)-T
            v=lo if coeff>=0 else R
            num=2*a*(R-b+e)*t+a*R*max(t-c,0)-(2*R-a+e)*sig*R+a*coeff*v
            total+=max(0,num)
        u=F(b,4*R)-F(b*b,8*R*R)-F(DX*total,8*R**4)
        if u>worst[0]: worst=(u,(a,b))
    return worst,shift

if __name__=='__main__':
    for params in [(1,60,12700,80200),(2,100,12500,80100),(0,0,13000,80200),(3,100,12500,80000)]:
        (u,cell),shift=certify(*params)
        print(params,u,float(u),cell,shift,u<B0,flush=True)
