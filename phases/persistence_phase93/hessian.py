from fractions import Fraction as F
from collections import defaultdict
from transfer import fixed_paths,score

def poly(H,bs,paths):
    p=defaultdict(F)
    def add(inds,c):
        if c:p[tuple(sorted(inds))]+=c
    for e in H:
        for f in H:add(e+f,F(1,2))
    for (i,j,L,X,Y),(c,d) in zip(bs,paths):
        for s,t in L:add((i,j,s,t),F(1))
        for z in X:add((i,i,j,z),c)
        for z in Y:add((i,j,j,z),d)
    return p

def evaluate(p,w):
    n=len(w);g=[F(0)]*n;J=[[F(0)]*n for _ in w];val=F(0)
    for inds,c in p.items():
        x=c
        for i in inds:x*=w[i]
        val+=x
        for i in set(inds):
            mi=inds.count(i);g[i]+=x*mi/w[i]
            for j in set(inds):J[i][j]+=x*mi*(inds.count(j)-(i==j))/(w[i]*w[j])
    return val,g,J

def jets(H,bs,w):
    paths=fixed_paths(bs,w);val,g,J=evaluate(poly(H,bs,paths),w);R=[[F(0)]*len(w) for _ in w]
    for i,j,L,X,Y in bs:
        A=sum(w[z] for z in X);B=sum(w[z] for z in Y)
        if not A or not B:continue
        if A*w[i]>B*w[j]:i,j,A,B,X,Y=j,i,B,A,Y,X
        r=A*w[i]/(B*w[j]);v=[F(0)]*len(w)
        v[i]+=r/w[i];v[j]-=r/w[j]
        for z in X:v[z]+=r/A
        for z in Y:v[z]-=r/B
        k=B*w[i]*w[j]**2/3
        for u in range(len(w)):
            for t in range(len(w)):R[u][t]+=k*v[u]*v[t]
    return val,g,J,R

def numeric(H,bs):
    import numpy as np
    def fun(w):
        g=np.zeros(len(w));h=sum(w[i]*w[j] for i,j in H);v=h*h/2
        for i,j in H:g[i]+=h*w[j];g[j]+=h*w[i]
        for i,j,L,X,Y in bs:
            a,b=w[i],w[j];A=sum(w[z] for z in X);B=sum(w[z] for z in Y);ell=sum(w[s]*w[t] for s,t in L)
            v+=a*b*ell;g[i]+=b*ell;g[j]+=a*ell
            for s,t in L:g[s]+=a*b*w[t];g[t]+=a*b*w[s]
            p,q=A*a,B*b
            if p<=q:r=p/q if q>0 else 0.;c,d=r/3,.5-r*r/6
            else:r=q/p;c,d=.5-r*r/6,r/3
            v+=c*A*a*a*b+d*B*a*b*b
            g[i]+=2*c*A*a*b+d*B*b*b;g[j]+=c*A*a*a+2*d*B*a*b
            for z in X:g[z]+=c*a*a*b
            for z in Y:g[z]+=d*a*b*b
        return v,g
    return fun
