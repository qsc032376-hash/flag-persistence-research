from fractions import Fraction as F
from math import isqrt
R=10**10
OUT=10**15
B=F(437272,10**7)

def floor(x): return x.numerator//x.denominator
def ceil(x): return -floor(-x)
def root(r,up=False):
    z=F(r)*R*R
    a=isqrt(floor(z))
    if up and a*a<z:a+=1
    return min(F(1),F(a,R))

def deaths(u,gs,ws,mode,up=False):
    z=[root(2*max(F(0),u-w),up) for w in ws]
    if mode=='single':
        return max(max(g*s/2,g*s-s*s/4) for g,s in zip(gs,z))
    increments=[g-p for g,p in zip(gs,[F(0)]+gs[:-1])]
    def P(s):return sum(d*min(s,v) for d,v in zip(increments,z))
    candidates=[F(0),F(1)]+z+[min(F(1),2*g) for g in gs]
    return max(P(F(1))/2,max(P(s)-s*s/4 for s in candidates))

def t(v): return (v**4-v*v+2*v)/(2*(1+v*v)**2)
def E(v): return v/(1+v*v)**2

def bound(h,gs,ws,mode,upper=True,fine=False):
    early=5000 if fine else 500
    scale=1000 if fine else 100
    def live(x,up):
        return max(F(0),h-deaths(x-h,gs,ws,mode,not up))
    ans=(ceil if upper else floor)(h*h/2*OUT)
    for j in range(early):
        a=h+(F(1,4)-h)*j/early;b=h+(F(1,4)-h)*(j+1)/early
        ans+=(ceil if upper else floor)((b-a)*live(a if upper else b,upper)*OUT)
    for j in range(19*scale):
        a=1+F(j,scale);b=a+F(1,scale);v=a if upper else b
        ans+=(ceil if upper else floor)((t(b)-t(a))*min(E(v),live(t(v),upper))*OUT)
    if upper:ans+=ceil((F(1,2)-t(F(20)))*E(F(20))*OUT)
    return ans

CASES=[
(220, [240,360],[5,25]),
(225, [280,360],[0,20]),
(220, [280,360],[10,20]),
(215, [280,360],[20,30]),
(220, [240,360],[10,20]),
(220, [200,320],[0,20]),
(215, [200,320],[10,30]),
(225, [280,320],[0,10]),
(230, [280,360],[0,20]),
(225, [240,360],[10,30]),
(220, [160,240,360],[0,5,25]),
(225, [200,280,360],[0,5,20]),
]
def main():
    for h,gs,ws in CASES:
        H=F(h,1000); G=[F(g,1000) for g in gs]; W=[F(w,1000) for w in ws]
        new=bound(H,G,W,'multi',True)
        oldlo=bound(H,G,W,'single',False)
        oldhi=bound(H,G,W,'single',True)
        print(h,gs,ws,new,oldlo,oldhi,int(F(new,OUT)<B),int(F(oldlo,OUT)>F('0.0437272942214411')),flush=True)
    H=F(81,400);G=[F(i,20) for i in (1,3,5,6,7,8,11)];W=[F(i,800) for i in (0,30,42,112,167,176,213)]
    print('C5 fine',bound(H,G,W,'multi',True,True),bound(H,G,W,'single',False,True),bound(H,G,W,'single',True,True),flush=True)
if __name__=='__main__':main()
