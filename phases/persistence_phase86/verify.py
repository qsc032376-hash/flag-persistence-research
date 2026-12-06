from itertools import combinations, product
from math import comb, prod
from fractions import Fraction
import csv, random

def capacity_bound(k,E,w):
    N=[set() for _ in w]
    for i,j in E: N[i].add(j); N[j].add(i)
    coords=[(i,j) for i in range(k) for j in sorted(N[i])]
    ix={c:t for t,c in enumerate(coords)}
    dims=[w[i]+1 for i,j in coords]
    steps=[prod(dims[:t]) for t in range(len(dims))]
    size=prod(dims)
    cross=[]; internal=[]
    for i,j in combinations(range(k),2):
        if j not in N[i]:
            common=N[i]&N[j]
            cross.append((i,j,[ix[i,l] for l in common],[ix[j,l] for l in common]))
    for i in range(k): internal.append((i,[ix[i,l] for l in N[i]]))
    h=sum(w[i]*w[j] for i,j in E)
    dp=[0]*size; cap=[0]*size
    for zidx in range(size):
        z=[zidx//s%d for s,d in zip(steps,dims)]
        C=sum(min((z[t] for t in a),default=w[i])*min((z[t] for t in b),default=w[j]) for i,j,a,b in cross)
        C+=sum(comb(min((z[t] for t in a),default=w[i]),2) for i,a in internal)
        L=sum((w[i]-z[ix[i,j]])*(w[j]-z[ix[j,i]]) for i,j in E)
        cap[zidx]=C
        if zidx==0: dp[zidx]=C*L
        else: dp[zidx]=max(dp[zidx-s]+(C-cap[zidx-s])*L for t,s in enumerate(steps) if z[t])
    assert cap[-1]==comb(sum(w),2)-h
    return h*(h+1)//2+dp[-1],size

def exact(k,E,w):
    types=[i for i in range(k) for _ in range(w[i])]; n=len(types)
    edges=list(combinations(range(n),2)); ei={e:i for i,e in enumerate(edges)}
    E={tuple(sorted(e)) for e in E}
    H=[e for e in edges if tuple(sorted((types[e[0]],types[e[1]]))) in E]
    R=[e for e in edges if e not in H]; rid={e:i for i,e in enumerate(R)}
    req=[]
    for u,v in H:
        masks=[]
        for z in range(n):
            if z in (u,v):continue
            m=0
            for e in (tuple(sorted((u,z))),tuple(sorted((v,z)))):
                if e in rid:m|=1<<rid[e]
            assert m
            masks.append(m)
        req.append(masks)
    size=1<<len(R); dp=[0]*size
    for s in range(1,size):
        L=sum(all(s&m!=m for m in masks) for masks in req)
        if L==0:
            # predecessor may have accrued score, still need propagate
            pass
        b=s; best=0
        while b:
            t=b&-b; b-=t; best=max(best,dp[s^t])
        dp[s]=best+L
    return len(H)*(len(H)+1)//2+dp[-1],size

def check():
    rng=random.Random(86)
    cases=[]
    for k in range(2,6):
        allE=list(combinations(range(k),2))
        for mask in range(1,1<<len(allE)):
            E=[e for i,e in enumerate(allE) if mask>>i&1]; es=set(E)
            if any((i,j) in es and (i,l) in es and (j,l) in es for i,j,l in combinations(range(k),3)):continue
            # exhaustive labeled through 4; sample 5
            if k==5 and rng.random()>.15:continue
            cases.append((k,E,[1]*k))
    cases += [(2,[(0,1)],[3,4]),(3,[(0,1),(1,2)],[2,2,2]),(4,[(0,1),(1,2),(2,3)],[2,2,1,2]),(5,[(0,1),(1,2),(2,3),(3,4),(0,4)],[1,2,1,2,1]),(5,[(0,1),(1,2),(2,3),(3,4),(0,4)],[2,2,2,2,2])]
    rows=[]
    for k,E,w in cases:
        U,states=capacity_bound(k,E,w)
        M=comb(sum(w),2)-sum(w[i]*w[j] for i,j in E)
        q,exactstates=exact(k,E,w) if M<=16 else (None,0)
        assert q is None or q<=U
        rows.append([k,str(E),str(w),U,q,states,exactstates])
    with open('results.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['types','edges','weights','upper','exact','activation_states','exact_states']);wr.writerows(rows)
    print('cases',len(rows),'exact comparisons',sum(r[4] is not None for r in rows),'activation states',sum(r[5] for r in rows),'exact states',sum(r[6] for r in rows))
    print('selected weighted cases:')
    for r in rows[-5:]: print(r)
    # verify explicit sample bound and stated sizes with rational arithmetic
    B=Fraction(45378,10**6)
    for K,tol in [(273,Fraction(1,1000)),(2723,Fraction(1,10000)),(27227,Fraction(1,100000)),(272268,Fraction(1,1000000))]:
        assert B*(1-Fraction(K*(K-1)*(K-2)*(K-3),K**4))<tol
    print('all assertions passed')
if __name__=='__main__':check()
