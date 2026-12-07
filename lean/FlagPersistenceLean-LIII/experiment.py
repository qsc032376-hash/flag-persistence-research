from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
import random
def model(a,x,y,D,L,beta1,beta2,gamma1,gamma2,theta1=F(0),theta2=F(0)):
 r=a-x;s=1-a-y;A=r/(2*y);B=s/(2*x);K=2*(A+B)
 m=[x*y,r*y,x*s,r*s]
 q=[-1+beta1*r/x+beta2*s/y,x/y+A-1+gamma2*s/y,y/x+B-1+gamma1*r/x,-1+beta1+beta2]
 k=[K,A+beta1,B+beta2,gamma1+gamma2]
 base=(1-x*x-y*y)/2+(theta1*theta1*y*y+theta2*theta2*x*x)/2
 q[1]-=theta1;q[2]-=theta2
 return m,q,k,base
def lp(m,q,k,D,L,good=True):
 U=[[0,0],[1,0],[0,1],[1,1]];V=[[1,1],[0,1],[1,0],[0,0]]
 A=[[1]*4+[0]*4,[0]*4+[-1]*4];b=[D,-L]
 for j in range(2):A.append([-v[j] for v in U]+[v[j] for v in U]);b.append(0)
 for j in range(4):A.append([int(i==j) for i in range(4)]*2);b.append(m[j])
 if good:
  for j in range(2):A.append([v[j] for v in V]+[-v[j] for v in V]);b.append(0)
 res=linprog(-np.array(q+[-v for v in k],float),A_ub=np.array(A,float),b_ub=np.array(b,float),bounds=(0,None),method='highs')
 return res,A,b
def old_lp(m,q,k,D,L):
 K=k[0];u1=max(0,K-k[1]);u2=max(0,K-k[2]);assert u1+u2>=K-k[3]
 C=[q[0],q[1]+u1,q[2]+u2,q[3]+u1+u2]
 A=[[1]*4,[1,-1,-1,-2]];b=[D,m[0]-L]
 res=linprog(-np.array(C,float),A_ub=A,b_ub=np.array(b,float),bounds=[(0,float(t)) for t in m],method='highs')
 return res,C
def cert(m,q,k,D,L,z,good=True):
 w,v,u1,u2=z[:4];g1,g2=z[8:10] if good else (F(0),F(0))
 U=[0,u1,u2,u1+u2];V=[g1+g2,g2,g1,0]
 return w*D-v*L+sum(m[i]*max(F(0),q[i]-w+U[i]-V[i],v-k[i]-U[i]+V[i]) for i in range(4))
def run():
 rng=random.Random(20261207);rows=[];count=0;strict=0;goodgain=0
 for j in range(2400):
  a=F(rng.randint(44,56),100);x=F(rng.randint(22,int(100*a)),100);y=F(rng.randint(5,min(int(100*(1-a)),int(100*x))),100)
  D=F(rng.randint(4,10),1000);L=F(rng.randint(22,75),1000)
  if x*y<L-2*D or L<=2*D:continue
  r=a-x;s=1-a-y;A=r/(2*y);B=s/(2*x);K=2*(A+B);c=x/y
  beta=min(c,K/2+B);gamma=max(0,beta-K/2)
  m,q,k,base=model(a,x,y,D,L,beta,F(0),gamma,F(0))
  old,C=old_lp(m,q,k,D,L)
  new,AA,bb=lp(m,q,k,D,L);basic,_,_=lp(m,q,k,D,L,False)
  if not (old.success and new.success and basic.success):continue
  count+=1
  z=[F(float(max(0,-v))).limit_denominator(100000) for v in new.ineqlin.marginals]
  U=base+cert(m,q,k,D,L,z)
  d=[F(float(v)).limit_denominator(100000) for v in old.x]
  if not (all(0<=d[i]<=m[i] for i in range(4)) and sum(d)<=D and d[0]-d[1]-d[2]-2*d[3]<=m[0]-L):continue
  oldlo=base-K*L+sum(C[i]*d[i] for i in range(4))
  if oldlo>U:
   strict+=1;rows.append((oldlo-U,a,x,y,D,L,beta,gamma,oldlo,U,d,z))
  if basic.fun<new.fun-1e-9:goodgain+=1
 print('feasible comparisons',count,'strict exact separations',strict,'good-support gains (float only)',goodgain)
 rows.sort(reverse=True)
 for row in rows[:8]:print([str(v) for v in row[:10]],'d=',[str(v) for v in row[10]],'z=',[str(v) for v in row[11]])
 if rows:
  import json
  from pathlib import Path
  Path(__file__).with_name('witnesses.json').write_text(json.dumps([[str(v) for v in row[:10]]+[[str(v) for v in row[10]],[str(v) for v in row[11]]] for row in rows[:8]],indent=2))
if __name__=='__main__':run()
