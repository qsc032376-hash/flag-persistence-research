from experiment import *
import json
from pathlib import Path
def box_bound(a0,a1,x0,x1,y0,y1,D,L,beta,gamma,z):
 r0=max(F(0),a0-x1);r1=a1-x0;s0=max(F(0),1-a1-y1);s1=1-a0-y0
 assert 0<=gamma<=beta<=x0/y1
 A0=r0/(2*y1);A1=r1/(2*y0);B0=s0/(2*x1);B1=s1/(2*x0)
 m=[x1*y1,r1*y1,x1*s1,r1*s1]
 q=[-1+beta*r1/x0,x1/y0+A1-1,y1/x0+B1-1+gamma*r1/x0,-1+beta]
 k=[2*(A0+B0),A0+beta,B0,gamma]
 return (1-x0*x0-y0*y0)/2+cert(m,q,k,D,L,z)
def env(v):return (v**4-v*v+2*v)/(2*(1+v*v)**2),v/(1+v*v)**2
rng=random.Random(442);rows=[];N=0;strict=0
for j in range(4500):
 v=F(rng.randint(220,330),100);T,E=env(v);I=F(1,1000);L=E-I-F(1,10000)
 a=F(rng.randint(42,58),100);D=F(7,1000)-(a-F(1,2))**2
 if D<=0 or L<=2*D:continue
 x=F(rng.randint(25,int(100*a)),100);y=F(rng.randint(4,min(int(100*(1-a)),int(100*x))),100)
 if x*y<L-2*D:continue
 r=a-x;s=1-a-y;A=r/(2*y);B=s/(2*x);K=2*(A+B);c=x/y
 beta=min(c*F(999,1000),K/2+B);gamma=max(0,beta-K/2)
 m,q,k,base=model(a,x,y,D,L,beta,F(0),gamma,F(0));old,C=old_lp(m,q,k,D,L);new,_,_=lp(m,q,k,D,L)
 if not(old.success and new.success):continue
 N+=1
 if base-K*L-old.fun < float(T) or float(base)-new.fun>=float(T):continue
 d=[F(float(w)).limit_denominator(10**10) for w in old.x];z=[F(float(max(0,-w))).limit_denominator(100000) for w in new.ineqlin.marginals]
 if not(all(0<=d[i]<=m[i] for i in range(4)) and sum(d)<=D and d[0]-d[1]-d[2]-2*d[3]<=m[0]-L):continue
 lo=base-K*L+sum(C[i]*d[i] for i in range(4));hi=base+cert(m,q,k,D,L,z)
 if not(lo>=T>hi):continue
 strict+=1
 eps=F(1,100000);Dbox=F(7,1000)-max(F(0),abs(a-F(1,2))-eps)**2
 if x+eps>a-eps or y+eps>1-a-eps or beta>(x-eps)/(y+eps):continue
 ub=box_bound(a-eps,a+eps,x-eps,x+eps,y-eps,y+eps,Dbox,L,beta,gamma,z)
 if ub<T:rows.append([v,a,x,y,D,L,T,beta,gamma,lo,hi,eps,ub,d,z])
print('feasible',N,'point separations',strict,'box separations',len(rows))
rows.sort(key=lambda t:t[6]-t[12],reverse=True)
for row in rows[:5]:print([str(v) for v in row[:13]],'d=',list(map(str,row[13])),'z=',list(map(str,row[14])))
Path(__file__).with_name('critical.json').write_text(json.dumps([list(map(str,row[:13]))+[list(map(str,row[13])),list(map(str,row[14]))] for row in rows[:5]],indent=2))
