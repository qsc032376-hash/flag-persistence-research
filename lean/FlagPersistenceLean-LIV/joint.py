from fractions import Fraction as F
from itertools import product

def coefficients(box):
    al,au,xl,xu,yl,yu=box
    assert 0<xl<=xu and 0<yl<=yu and 0<=al<=au<=1
    rl,rh=max(F(0),al-xu),max(F(0),au-xl)
    sl,sh=max(F(0),1-au-yu),max(F(0),1-al-yl)
    Alo,Ahi=rl/(2*yu),rh/(2*yl)
    Blo,Bhi=sl/(2*xu),sh/(2*xl)
    clo,chi=xl/yu,xu/yl
    elo,ehi=yl/xu,yu/xl
    base=(1-xl*xl-yl*yl)/2
    m=[xu*yu,rh*yu,xu*sh,rh*sh]
    forms=[]
    for i,j in product(range(3),repeat=2):
        b1,b2=int(i>0),int(j>0);g1,g2=int(i==2),int(j==2)
        q=[-1+2*b1*Ahi+2*b2*Bhi,chi+Ahi-1+2*g2*Bhi,ehi+Bhi-1+2*g1*Ahi,-1+b1*chi+b2*ehi]
        k=[2*(Alo+Blo),Alo+b1*clo,Blo+b2*elo,g1*clo+g2*elo]
        forms.append(q+[-v for v in k])
    return base,m,forms

def exact_bound(box,D,L,weights,z,theta=(F(0),F(0))):
    base,m,forms=coefficients(box)
    assert len(weights)==9 and sum(weights)==1 and min(weights)>=0 and min(z)>=0 and min(theta)>=0
    w,v,u1,u2,g1,g2=z
    U=[0,u1,u2,u1+u2];G=[g1+g2,g2,g1,0]
    qk=[sum(weights[j]*forms[j][i] for j in range(9)) for i in range(8)]
    _,_,_,xu,_,yu=box
    th=[0,*theta,0]
    return base+(theta[0]**2*yu**2+theta[1]**2*xu**2)/2+w*D-v*L+sum(m[i]*max(0,qk[i]-th[i]-w+U[i]-G[i],qk[4+i]+v-U[i]+G[i]) for i in range(4))

def propose(box,D,L,theta=(F(0),F(0)),choices=None):
    import numpy as np
    from scipy.optimize import linprog
    base,m,forms=coefficients(box)
    if choices is None:choices=list(range(9))
    A=[];b=[]
    U=[[0,0],[1,0],[0,1],[1,1]];G=[[1,1],[0,1],[1,0],[0,0]]
    th=[0,*theta,0]
    for i in range(4):
        row=[-1,0,*U[i],*(-v for v in G[i])]+[f[i] for f in forms]+[int(j==i)*-1 for j in range(4)]
        A.append(row);b.append(th[i])
        row=[0,1,*(-v for v in U[i]),*G[i]]+[f[i+4] for f in forms]+[int(j==i)*-1 for j in range(4)]
        A.append(row);b.append(0)
    c=[D,-L,0,0,0,0]+[0]*9+m
    res=linprog(np.array(c,float),A_ub=np.array(A,float),b_ub=np.array(b,float),A_eq=[[0]*6+[1]*9+[0]*4],b_eq=[1],bounds=[(0,1000)]*6+[(0,1) if i in choices else (0,0) for i in range(9)]+[(0,None)]*4,method='highs')
    if not res.success:return None
    z=[F(round(max(0,t)*10**6),10**6) for t in res.x[:6]]
    ww=[max(0,round(t*10**6)) for t in res.x[6:15]]
    if not sum(ww):return None
    weights=[F(t,sum(ww)) for t in ww]
    return exact_bound(box,D,L,weights,z,theta),weights,z,theta

def env(v):return (v**4-v*v+2*v)/(2*(1+v*v)**2),v/(1+v*v)**2
def point(a,x,y):return (a,a,x,x,y,y)
