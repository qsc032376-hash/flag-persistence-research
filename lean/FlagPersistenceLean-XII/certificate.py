from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import csv,sys

def sqrt_hi(q,N=10**10):
    assert q>=0
    return F(isqrt(q.numerator*N*N//q.denominator)+1,N)

def repair(d):
    p=F(1,2)-sqrt_hi(d); D=2*d
    assert p>0 and F(77,100)**2>=F(16,27)
    I=min(d,F(77,100)*D*sqrt_hi(D)/p+D*D/p**2)
    for _ in range(4):
        D=d+I; p=F(1,2)-sqrt_hi(D); assert p>0
        Ds=D+4*D*D/p**2
        I=min(I,F(77,100)*Ds*sqrt_hi(Ds)/p+4*D*D/p**2)
        I=F(-(-I.numerator*10**12//I.denominator),10**12)
    return I

def env(u): return (u**4-u*u+2*u)/(2*(1+u*u)**2),u/(1+u*u)**2

def certify(t,target,d,I,depthmax=36):
    e=d+I; q=F(1,2)+sqrt_hi(e);p=1-q;Lc=target-I;L0=Lc-2*e
    if L0<=0: return False,0,0
    # Since x*y >= L0, y >= L0/q. x>=y.
    stack=[(L0/q,q,L0/q,q,0)];count=0;deep=0
    while stack:
        xl,xu,yl,yu,k=stack.pop();count+=1;deep=max(k,deep)
        yu=min(yu,xu)
        if yu<yl or xu*yu<L0 or xl+yl>1: continue
        # K >= K_min(x,y) = (1-x-y)/x + max(0,p-x)*(1/y-1/x).
        # On x>=y, x,y<=q it is decreasing in each coordinate.
        K=max(F(0),(1-xu-yu)/xu+max(F(0),p-xu)*(1/yu-1/xu))
        base=F(1,2)-(xl*xl+yl*yl)/2
        # One missing rectangle budget; Lc>2e ensures negative K coefficients.
        B1=base-(Lc-e)*K+e*(xu/yl-1)
        B2=base-(Lc-2*e)*K-e
        if max(B1,B2)<t: continue
        if k>=depthmax: return False,count,deep
        if xu-xl>=yu-yl:
            m=(xl+xu)/2;stack.extend([(xl,m,yl,yu,k+1),(m,xu,yl,yu,k+1)])
        else:
            m=(yl+yu)/2;stack.extend([(xl,xu,yl,m,k+1),(xl,xu,m,yu,k+1)])
    return True,count,deep

if __name__=='__main__':
    d=F(sys.argv[1]) if len(sys.argv)>1 else F(1,400)
    I=repair(d);area=F(0);rows=[]; gap=F(1,10000)
    # Search disjoint time intervals using exact arithmetic only.
    for u in range(2250,3350,10):
        t0,_=env(F(u,1000));t1,E=env(F(u+10,1000))
        ok,boxes,depth=certify(t0,E-gap,d,I)
        if ok: area+=(t1-t0)*gap;rows.append([u,u+10,str(t0),str(t1),str(E-gap),str(gap),boxes,depth])
        if area>d*d/2:break
    print('delta',d,'I',I,'certified intervals',len(rows),'boxes',sum(r[-2] for r in rows),'area',float(area),'required',float(d*d/2),'PASS',area>d*d/2,flush=True)
    with (Path(__file__).parent/f'certificate_{d.numerator}_{d.denominator}.csv').open('w') as f:
        w=csv.writer(f);w.writerow(['u0_milli','u1_milli','t0','t1','L_upper','gap','boxes','depth']);w.writerows(rows)
