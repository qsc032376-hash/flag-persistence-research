"""XXVII exact interval certificate, Python 3 standard library only."""
from fractions import Fraction as F

R=10000
dx=5
dd=2
B0=F(437272,10000000)

def certify(e,c0):
    worst=(F(-1),None)
    for a in range(3900,4000,dd):
        b=a+dd
        total=0
        for j in range(0,R,dx):
            lo,hi=0,R+1
            while hi-lo>1:
                l=(lo+hi)//2
                if R*((a+2*e)*l*l+1250*l*(R-l))<=a*j*R*R:
                    lo=l
                else:
                    hi=l
            coeff=2*(a-e)-j-dx
            v=lo if coeff>=0 else R
            num=a*(2*(R-b+e)*j+max(j-c0,0)*R)+(a+e)*coeff*v
            total+=max(0,num)
        u=F(b,4*R)-F(b*b,8*R*R)-F(a*total*dx,8*R**4*(a+e))
        if u>worst[0]:
            worst=(u,(a,b))
    return worst

cases=[
    (0,8000,F(349258267981803,8000000000000000),True),
    (5,8010,F(1400090300707094639,32024000000000000000),True),
    (6,8000,F(50016385261281591,1144000000000000000),True),
    (6,8010,F(350194317148896137,8008000000000000000),False),
]
for e,c0,expected,excluded in cases:
    u,cell=certify(e,c0)
    assert u==expected and cell==(3998,4000)
    assert (u<B0)==excluded
    print(e,c0,u,float(u),excluded)
