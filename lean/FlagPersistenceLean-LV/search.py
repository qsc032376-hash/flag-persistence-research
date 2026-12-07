from replay import *
import random
import numpy as np
from scipy.optimize import linprog

def solve(box,D,L,new=True):
 base,m,forms,tang=coeff(box);A,b=shared(m,D,L);A=[r+[0,0,0] for r in A]
 if not new:
  a,_,x,_,y,_=box; r=a-x;s=1-a-y
  A0=r/(2*y);B0=s/(2*x)
  forms=[[v+(A0 if j==1 else B0 if j==2 else -A0 if j==5 else -B0 if j==6 else 0) for j,v in enumerate(f)] for f in forms]
 for f in forms:A.append([-v for v in f]+[1,0,0]);b.append(0)
 if new:
  for i,rows in enumerate(tang):
   for row in rows:A.append(row+[0,-int(i==0),-int(i==1)]);b.append(0)
 res=linprog([0]*8+[-1,1,1],A_ub=np.array(A,float),b_ub=np.array(b,float),bounds=[(0,None)]*8+[(None,None),(0,None),(0,None)],method='highs')
 return res,base,m,forms,tang

def proposal(box,D,L):
 res,base,m,forms,tang=solve(box,D,L)
 if not res.success:return None
 p=[max(0,round(-v*10**7)) for v in res.ineqlin.marginals]
 w=[F(v,10**7) for v in p[:6]];q=p[10:19];lam=[F(v,sum(q)) for v in q]
 z=[];j=19
 for rows in tang:
  a=p[j:j+len(rows)];j+=len(rows);z.append([F(v,max(10**7,sum(a))) for v in a])
 return bound(box,D,L,w,lam,z),w,lam,z

def old_witness(box,D,L,res):
 base,m,forms,tang=coeff(box);a,_,x,_,y,_=box;r=a-x;s=1-a-y;A0=r/(2*y);B0=s/(2*x)
 d=[F(float(v)).limit_denominator(10**10) for v in res.x[:8]];A,b=shared(m,D,L)
 if min(d)<0 or any(sum(q*v for q,v in zip(row,d))>rhs for row,rhs in zip(A,b)):return None
 oldforms=[[v+(A0 if j==1 else B0 if j==2 else -A0 if j==5 else -B0 if j==6 else 0) for j,v in enumerate(f)] for f in forms]
 val=base+min(sum(q*v for q,v in zip(row,d)) for row in oldforms)-d[1]**2/(2*y*y)-d[2]**2/(2*x*x)
 return val,d

def main():
 rng=random.Random(20261207);N=0;sep=[];cross=[]
 for j in range(900):
  v=F(rng.randint(220,330),100);T,E=env(v);D=F(rng.randint(5,9),1000);L=E-F(11,10000)
  a=F(rng.randint(44,56),100);x=F(rng.randint(15,int(a*100)),100);y=F(rng.randint(5,min(int((1-a)*100),int(x*100))),100)
  if x*y<L-2*D or L<=2*D:continue
  box=(a,a,x,x,y,y);old,*_=solve(box,D,L,False);p=proposal(box,D,L)
  if not old.success or p is None:continue
  N+=1;ow=old_witness(box,D,L,old)
  if ow is None:continue
  lo,vec=ow;hi,*_=p
  if lo>hi:sep.append((lo-hi,a,x,y,D,L,lo,hi))
  if lo>=T>hi:cross.append((T-hi,a,x,y,D,L,lo,hi,T,v,vec,p))
 print('feasible',N,'exact separations',len(sep),'threshold crossings',len(cross),flush=True)
 for row in sorted(sep,reverse=True)[:5]:print('gap',float(row[0]),'params',list(map(str,row[1:6])),'lo hi',float(row[6]),float(row[7]))
if __name__=='__main__':main()
