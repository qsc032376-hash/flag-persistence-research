from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
import json

def t(k):return 2*k/(1+k*k)
def sqrt_hi(z,scale=10**8):
 assert z>=0
 return F(isqrt(z.numerator*scale*scale//z.denominator)+1,scale) if z else F(0)
def sqrt_lo(z,scale=10**8):
 assert z>=0
 return F(isqrt(z.numerator*scale*scale//z.denominator),scale)
def cap(m,tau):
 c=1-tau
 return c-sqrt_lo(c*c-m) if m<c*c else min(F(1),m/c)
def model(a,x,y,D,L):
 r,s=a-x,1-a-y
 assert min(x,y,r,s)>0
 A,B=r/(2*y),s/(2*x);c,cp=x/y,y/x
 base=(1-x*x-y*y)/2;m=[x*y,r*y,x*s,r*s];forms=[]
 for i,j in product(range(3),repeat=2):
  b1,b2=int(i>0),int(j>0);g1,g2=int(i==2),int(j==2)
  q=[-1+2*b1*A+2*b2*B,c-1+2*g2*B,cp-1+2*g1*A,-1+b1*c+b2*cp]
  k=[2*(A+B),b1*c,b2*cp,g1*c+g2*cp]
  forms.append(q+[-v for v in k])
 rows=[[1]*4+[0]*4,[0]*4+[-1]*4,[0,-1,0,-1,0,1,0,1],[0,0,-1,-1,0,0,1,1],[1,0,1,0,-1,0,-1,0],[1,1,0,0,-1,-1,0,0]];rhs=[D,-L,0,0,0,0]
 sets=[[(r,y,[1]),(r,s,[3]),(r,1-a,[1,3])],[(s,x,[2]),(s,r,[3]),(s,a,[2,3])]]
 return base,m,forms,rows,rhs,sets,(r,s),D

def branch(M,lo,hi,new):
 base,m,forms,rows,rhs,sets,mass,D=M;rows=rows[:];rhs=rhs[:]
 for ss,k in zip(sets,hi):
  if k==1:continue
  for u,w,inds in ss:
   row=[F(0)]*8
   for i in inds:row[i]=-2*k/(1-k);row[4+i]=1
   rows.append(row);rhs.append(u*w*2*k*k/(1+k*k))
 if new:
  z1,z2=[t(k)**2 for k in hi]; area=m[3];C=z1*z2
  def add(b,c):
   row=[F(0)]*8;row[3]=-b;row[7]=1;rows.append(row);rhs.append(c)
  for al in [F(1,2),F(5,8),F(3,4),F(7,8),F(1)]:
   a=1-2*(1-al)**2;add(2*al*al/a,area*C/a)
  dmax=min(D,area);u=area*t(hi[0])*t(hi[1]);v=sqrt_hi(u*u+dmax*dmax)
  if dmax:add((v-u)/dmax,u)
  for a,b in product(map(F,['1/8','1/4','1/2','3/4']),repeat=2):add((1-a)/a+(1-b)/b,area*cap(z1,a)*cap(z2,b))
 loss=sum(u*u*t(k)**2/2 for u,k in zip(mass,lo))
 return base-loss,m,forms,rows,rhs

def bound(B,w,p):
 base,m,forms,rows,rhs=B
 assert len(w)==9 and sum(w)==1 and min(w)>=0 and len(p)==len(rows) and min(p)>=0
 c=[sum(q*f[i] for q,f in zip(w,forms))-sum(q*r[i] for q,r in zip(p,rows)) for i in range(8)]
 return base+sum(q*r for q,r in zip(p,rhs))+sum(m[i]*max(0,c[i],c[i+4]) for i in range(4))
def propose(B):
 import numpy as np
 from scipy.optimize import linprog
 base,m,forms,rows,rhs=B
 N=len(rows);A=[];b=[]
 for i in range(8):
  A.append([-r[i] for r in rows]+[f[i] for f in forms]+[-int(i%4==j) for j in range(4)]);b.append(0)
 res=linprog(np.array(rhs+[0]*9+m,float),A_ub=np.array(A,float),b_ub=b,A_eq=[[0]*N+[1]*9+[0]*4],b_eq=[1],bounds=[(0,1000)]*N+[(0,1)]*9+[(0,None)]*4,method='highs')
 if not res.success:return None
 pp=[F(max(0,round(v*10**7)),10**7) for v in res.x[:N]];ww=[max(0,round(v*10**7)) for v in res.x[N:N+9]];w=[F(v,sum(ww)) for v in ww]
 return bound(B,w,pp),w,pp

def search(M,target,new,depth=16,maxnodes=10000):
 leaves=[];nodes=0;mass=M[6];unresolved=[]
 def walk(lo,hi,path):
  nonlocal nodes
  nodes+=1
  if nodes>maxnodes:unresolved.append(path);return False
  B=branch(M,lo,hi,new);p=propose(B)
  if p and p[0]<target:
   leaves.append((path,*p));return True
  if len(path)>=depth:
   unresolved.append((path,float(p[0]) if p else None,lo,hi));return False
  i=max(range(2),key=lambda j:mass[j]**2*(t(hi[j])**2-t(lo[j])**2));mid=(lo[i]+hi[i])/2;ll=list(lo);hh=list(hi);ll[i]=mid;hh[i]=mid
  return walk(lo,tuple(hh),path+'0') and walk(tuple(ll),hi,path+'1')
 ok=walk((F(0),F(0)),(F(1),F(1)),'');return ok,nodes,leaves,unresolved
if __name__=='__main__':
 M=model(*map(F,['1/2','3/10','1/10','1/100','7/250']))
 for new in (False,True):
  for T in map(F,['.388','.387','.386']):
   ok,n,leaves,unresolved=search(M,T,new,depth=16)
   print(new,T,ok,n,len(leaves),float(max([q[1] for q in leaves],default=0)),unresolved[:1],flush=True)
