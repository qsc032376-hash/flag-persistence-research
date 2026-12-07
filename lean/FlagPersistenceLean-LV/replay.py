from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

def env(v):return (v**4-v*v+2*v)/(2*(1+v*v)**2),v/(1+v*v)**2

def coeff(box):
 a,b,x,X,y,Y=box
 r,R=max(F(0),a-X),max(F(0),b-x);s,S=max(F(0),1-b-Y),max(F(0),1-a-y)
 A,B=R/(2*y),S/(2*x);c,C=X/y,Y/x
 m=[X*Y,R*Y,X*S,R*S];base=(1-x*x-y*y)/2
 forms=[]
 for i,j in product(range(3),repeat=2):
  b1,b2=int(i>0),int(j>0);g1,g2=int(i==2),int(j==2)
  q=[-1+2*b1*A+2*b2*B,c-1+2*g2*B,C-1+2*g1*A,-1+b1*c+b2*C]
  k=[r/Y+s/X,b1*x/Y,b2*y/X,g1*x/Y+g2*y/X]
  forms.append(q+[-k0 for k0 in k])
 tang=[[],[]]
 for side,items in enumerate([[(r/(2*Y),[1]),(r/(2*S) if S else F(0),[3]),(r/(2*(1-a)),[1,3])],[(s/(2*X),[2]),(s/(2*R) if R else F(0),[3]),(s/(2*b),[2,3])]]):
  for h,inds in items:
   for z in range(1,9):
    alpha=F(z,8);row=[F(0)]*8
    for i in inds:row[i]=-h*alpha*alpha;row[4+i]=h*(2*alpha-alpha*alpha)
    tang[side].append(row)
 return base,m,forms,tang

def shared(m,D,L):
 A=[[1]*4+[0]*4,[0]*4+[-1]*4,[0,-1,0,-1,0,1,0,1],[0,0,-1,-1,0,0,1,1],[1,0,1,0,-1,0,-1,0],[1,1,0,0,-1,-1,0,0]]
 b=[D,-L,0,0,0,0]
 for i in range(4):A.append([int(j%4==i) for j in range(8)]);b.append(m[i])
 return A,b

def bound(box,D,L,w,lam,z):
 base,m,forms,tang=coeff(box);assert len(w)==6 and len(lam)==9 and len(z)==2 and all(len(v)==24 for v in z)
 assert min(w)>=0 and sum(lam)==1 and min(lam)>=0 and all(min(v)>=0 and sum(v)<=1 for v in z)
 A,b=shared(m,D,L);c=[sum(q*f[i] for q,f in zip(lam,forms))-sum(q*t[i] for q,t in zip(w,A[:6])) for i in range(8)]
 for zz,rows in zip(z,tang):
  for q,row in zip(zz,rows):c=[v-q*t for v,t in zip(c,row)]
 return base+sum(q*t for q,t in zip(w,b[:6]))+sum(m[i]*max(0,c[i],c[i+4]) for i in range(4))

def main():
 z=json.loads(Path(__file__).with_name('certificate.json').read_text());box=tuple(map(F,z['box']));D,L,T,v,v1,gap=map(F,[z[k] for k in ['D','L','T','v','v1','gap']]);assert 1<=v<=v1 and T==env(v)[0] and L==env(v1)[1]-F(1,1000)-gap
 al,au,xl,xu,yl,yu=box;assert 0<xl<=xu<=al<=au<1 and 0<yl<=yu<=1-au
 w=list(map(F,z['prices']));lam=list(map(F,z['mixture']));tau=[list(map(F,s)) for s in z['tangents']]
 ub=bound(box,D,L,w,lam,tau);assert ub==F(z['upper']) and ub<T
 a,x,y=(al+au)/2,(xl+xu)/2,(yl+yu)/2;center=(a,a,x,x,y,y);L0=env(v)[1]-F(1,1000)-gap
 base,m,forms,tang=coeff(center);r=a-x;s=1-a-y;A0=r/(2*y);B0=s/(2*x);d=list(map(F,z['oldvec']));A,b=shared(m,D,L0)
 assert len(d)==8 and min(d)>=0 and all(sum(q*t for q,t in zip(row,d))<=rhs for row,rhs in zip(A,b))
 forms=[[t+(A0 if i==1 else B0 if i==2 else -A0 if i==5 else -B0 if i==6 else 0) for i,t in enumerate(f)] for f in forms]
 old=base+min(sum(q*t for q,t in zip(f,d)) for f in forms)-d[1]**2/(2*y*y)-d[2]**2/(2*x*x)
 assert old==F(z['oldval']) and old>T
 print('exact box upper',ub,float(ub),'target',T,float(T),'margin',float(T-ub))
 print('old nine-endpoint quadratic feasible',old,float(old),'margin',float(old-T))
 print('REPLAY PASSED; no numerical optimizer')
if __name__=='__main__':main()
