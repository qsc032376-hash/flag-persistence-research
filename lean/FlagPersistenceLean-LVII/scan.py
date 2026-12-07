from joint import *
import numpy as np
from scipy.optimize import linprog
import random

def primal(B):
 base,m,forms,rows,rhs=B;A=[list(r)+[0] for r in rows];b=list(rhs)
 for i in range(4):A.append([int(j%4==i) for j in range(8)]+[0]);b.append(m[i])
 for f in forms:A.append([-v for v in f]+[1]);b.append(0)
 res=linprog([0]*8+[-1],A_ub=np.array(A,float),b_ub=np.array(b,float),bounds=[(0,None)]*8+[(None,None)],method='highs')
 if not res.success:return None
 z=[F(float(x)).limit_denominator(10**9) for x in res.x[:8]]
 if min(z)<0 or any(sum(q*v for q,v in zip(row,z))>b0 for row,b0 in zip(A[:-9],b[:-9])):return None
 val=base+min(sum(q*v for q,v in zip(f,z)) for f in forms)
 return val,z
rng=random.Random(20261207);count=0;best=None;gains=0
for i in range(1200):
 a=F(rng.randint(43,57),100);x=F(rng.randint(10,int(a*100)-2),100);y=F(rng.randint(5,min(int((1-a)*100)-2,int(x*100))),100);D=F(rng.randint(4,30),1000);L=F(rng.randint(10,70),1000)
 if x*y<L-2*D:continue
 k=(F(rng.randint(5,70),100),F(rng.randint(5,70),100));M=model(a,x,y,D,L);B=branch(M,k,k,False);pr=primal(B)
 if not pr:continue
 count+=1
 pp=propose(branch(M,k,k,True))
 if not pp:continue
 gap=pr[0]-pp[0]
 if gap>0:
  gains+=1
  if best is None or gap>best[0]:
   best=(gap,a,x,y,D,L,k,pr,pp);print('best',float(gap),'params',list(map(str,[a,x,y,D,L,*k])),'old',float(pr[0]),'new',float(pp[0]),flush=True)
print('feasible exact old',count,'strict',gains)
if best:
 gap,a,x,y,D,L,k,pr,pp=best
 obj=dict(params=list(map(str,[a,x,y,D,L,*k])),oldvec=list(map(str,pr[1])),old=str(pr[0]),new=str(pp[0]),weights=list(map(str,pp[1])),prices=list(map(str,pp[2])))
 Path(__file__).with_name('proposed_separation.json').write_text(json.dumps(obj,indent=2)+'\n')
