from fractions import Fraction as F
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from certify import dual_upper

def run():
    graphs=states=checks=strict=0;maxgain=0;example=None
    for n in (3,4,5):
      E=list(combinations(range(n),2));N=len(E);idx={e:i for i,e in enumerate(E)};ts=[[idx[e] for e in combinations(T,2)] for T in combinations(range(n),3)];tri=[sum(1<<i for i in t) for t in ts]
      for H in range(1,1<<N):
        if any(H&t==t for t in tri):continue
        hs=[i for i in range(N) if H>>i&1];ms=[i for i in range(N) if not H>>i&1];h=len(hs);m=len(ms);ix={e:i for i,e in enumerate(ms)};ey={e:i+m for i,e in enumerate(hs)};A=[];b=[];req=[0]*m
        for t in ts:
            old=[i for i in t if i in ey];new=[i for i in t if i in ix]
            if len(old)==2:
                for e in old:
                    row=[0]*N;row[ix[new[0]]]=1;row[ey[e]]=-1;A.append(row);b.append(0);req[ix[new[0]]]|=1<<(ey[e]-m)
            if len(old)==1:
                row=[0]*N
                for f in new:row[ix[f]]=1
                row[ey[old[0]]]=-1;A.append(row);b.append(1)
        caps=[0]*(h+1)
        for P in range(1<<h):caps[P.bit_count()]=max(caps[P.bit_count()],sum(P&r==r for r in req))
        actual=[]
        for S in range(1<<m):
            J=H|sum(1<<e for i,e in enumerate(ms) if S>>i&1);P=0
            for t in tri:
                if J&t==t:P|=t&H
            vec=[(S>>i)&1 for i in range(m)]+[(P>>e)&1 for e in hs]
            assert all(sum(a*v for a,v in zip(row,vec))<=rhs for row,rhs in zip(A,b));actual.append((S.bit_count(),P.bit_count()));states+=1
        graphs+=1
        for l in (F(1,2),F(1),F(3,2),F(2),F(3)):
            c=[F(1)]*m+[-l]*h
            r=linprog(-np.array(c,dtype=float),A_ub=np.array(A) if A else None,b_ub=np.array(b) if b else None,bounds=(0,1),method='highs');assert r.success
            z=[F(float(max(0,-v))).limit_denominator(10**6) for v in r.ineqlin.marginals];new=dual_upper(c,A,b,z);old=max(j-l*q for q,j in enumerate(caps));true=max(j-l*q for j,q in actual)
            assert true<=new and true<=old
            checks+=1;strict+=new<old
            if old-new>maxgain:maxgain=old-new;example=(n,H,str(l),str(old),str(new),str(true))
      print(n,graphs,states,checks,strict,maxgain,example,flush=True)
if __name__=='__main__':run()
