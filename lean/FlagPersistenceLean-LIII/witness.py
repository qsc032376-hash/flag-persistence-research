from fractions import Fraction as F
a,x,y,D,L=map(F,['27/50','41/100','1/20','1/125','3/100'])
r,s=a-x,1-a-y
A,B=r/(2*y),s/(2*x);K=2*(A+B);c,cp=x/y,y/x
beta,gamma=F(23,10),F(1,2)
assert 0<=gamma<=beta<=c
m=[x*y,r*y,x*s,r*s]
q=[-1+beta*r/x,c+A-1,cp+B-1+gamma*r/x,-1+beta]
k=[K,A+beta,B,gamma]
base=(1-x*x-y*y)/2
u1,u2=K-k[1],K-k[2]
assert min(u1,u2)>=0 and u1+u2>=K-k[3]
C=[q[0],q[1]+u1,q[2]+u2,q[3]+u1+u2]
d=list(map(F,['0','13/2000','0','3/2000']))
assert all(0<=d[i]<=m[i] for i in range(4))
assert sum(d)<=D and d[0]-d[1]-d[2]-2*d[3]<=m[0]-L
old=base-K*L+sum(C[i]*d[i] for i in range(4))
oldquad=old-d[1]**2/(2*y*y)-d[2]**2/(2*x*x)
w,v,u1,u2=map(F,['129/20','113/20','0','103/20'])
U=[0,u1,u2,u1+u2]
new=base+w*D-v*L+sum(m[i]*max(0,q[i]-w+U[i],v-k[i]-U[i]) for i in range(4))
assert old==F(7371,20000) and oldquad==F(3601,10000) and new==F(7043,20000)
assert oldquad-new==F(159,20000)
print('old linear feasible',old,'old quadratic feasible',oldquad,'new upper',new,'strict gap',oldquad-new)
