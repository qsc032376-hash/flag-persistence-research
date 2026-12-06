from fractions import Fraction as F
from math import isqrt
R=10**12
B=F(437272,10**7)
def floor(q):return q.numerator//q.denominator
def sqrtlo(q):return F(isqrt(floor(q*R*R)),R)
def death(g,r):
    r=max(F(0),r)
    if r<=2*g*g:return max(F(0),g*sqrtlo(2*r)-r/2)
    return g*sqrtlo(r/2)
def t(u):return (u**4-u*u+2*u)/(2*(1+u*u)**2)
def E(u):return u/(1+u*u)**2
def certificate(h,g,w):
    length=max(F(0),F(1,4)-h-w)
    early=sum((length/1000)*death(g,length*j/1000) for j in range(1000))
    tail=F(0)
    for j in range(1900):
        u=1+F(j,100);v=u+F(1,100)
        cap=max(F(0),h-death(g,t(u)-h-w))
        tail+=(t(v)-t(u))*min(E(u),cap)
    tail+=(F(1,2)-t(F(20)))*E(F(20))
    return h/4-h*h/2-early+tail,early,tail
if __name__=='__main__':
    cs=[(200,100,0),(210,100,0),(220,100,0),(230,100,0),(240,100,0),(250,100,0),(220,80,0),(240,80,0),(250,80,0),(250,60,0),(250,50,0),(250,100,10),(250,100,20),(250,100,30),(250,150,20),(250,150,40),(230,100,20),(220,80,20),(250,180,50),(250,200,50),(250,200,80),(250,250,50),(200,100,5),(200,100,10),(200,120,10),(205,150,0),(205,150,5),(205,150,10),(205,180,10),(210,150,0),(210,200,0),(210,200,5),(210,200,10),(215,200,0),(215,250,0),(220,250,0),(230,300,0),(240,350,0),(250,400,0),(250,450,0),(205,150,20),(200,150,30),(195,80,20),(205,180,20),(210,250,20),(220,300,20)]
    p=0
    for h,g,w in cs:
        u,_,_=certificate(F(h,1000),F(g,1000),F(w,1000))
        z=-floor(-u*R);ok=F(z,R)<B;p+=ok
        print(h,g,w,z,int(ok),flush=True)
    print('total',len(cs),'passed',p)
