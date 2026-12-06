"""Vertex-star time-chain relaxation. HiGHS only proposes prices; bounds are exact rational evaluations."""
from itertools import combinations, product
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix
import networkx as nx
import random, csv, time

def solve(n,H,targets,weights,cuts=()):
    E=list(combinations(range(n),2)); H=set(tuple(sorted(e)) for e in H); R=[e for e in E if e not in H]; m=len(R); r=len(targets)
    # local lists of candidate incident suffix edges, and viable star schedules
    cols=[]; scores=[]; offsets=[0]; local=[]; static2=0
    for v in range(n):
        incident=[i for i,e in enumerate(R) if v in e]
        nbr=[next(x for x in R[i] if x!=v) for i in incident]
        fixed={u for u in range(n) if tuple(sorted((v,u))) in H}
        valid=[]
        for t in range(r):
            masks=[]
            for s in range(1<<len(incident)):
                N=fixed|{u for j,u in enumerate(nbr) if s>>j&1}
                if not any(a in N and b in N for a,b in targets[t]):masks.append(s)
            valid.append(set(masks));static2+=weights[t]*max(s.bit_count() for s in masks)
        vals=[]
        for times in product(range(r+1),repeat=len(incident)):
            masks=[sum(1<<j for j,k in enumerate(times) if k<=t) for t in range(r)]
            if not all(s in valid[t] for t,s in enumerate(masks)):continue
            obj=sum(w*s.bit_count() for w,s in zip(weights,masks)); coeff={v:1}
            for j,i in enumerate(incident):
                sign=1 if v==R[i][0] else -1
                for t in range(times[j],r):coeff[n+i*r+t]=sign
            cols.append(coeff);scores.append(obj);vals.append(obj)
        local.append(max(vals));offsets.append(len(cols))
    rows=[];ci=[];data=[]
    for j,col in enumerate(cols):
        for i,x in col.items():rows.append(i);ci.append(j);data.append(x)
    A=csc_matrix((data,(rows,ci)),shape=(n+m*r,len(cols)))
    b=np.r_[np.ones(n),np.zeros(m*r)]
    # Each cut counts a suffix edge once, at its smaller endpoint.
    cut_rows=[]; cut_cols=[]; cut_data=[]
    for k,(t,edges,rhs) in enumerate(cuts):
        for e in edges:
            i=R.index(tuple(sorted(e)));v=R[i][0];row=n+i*r+t
            for j in range(offsets[v],offsets[v+1]):
                if cols[j].get(row,0)==1:cut_rows.append(k);cut_cols.append(j);cut_data.append(1)
    B=csc_matrix((cut_data,(cut_rows,cut_cols)),shape=(len(cuts),len(cols)))
    sol=linprog(-np.array(scores,dtype=float),A_eq=A,b_eq=b,A_ub=B if cuts else None,b_ub=[x[2] for x in cuts] if cuts else None,bounds=(0,None),method='highs')
    assert sol.success,sol.message
    # min of sum local maxima; sign of scipy minimization dual reversed
    price=[-Fraction(float(p)).limit_denominator(100000) for p in sol.eqlin.marginals[n:]]
    cp=[max(Fraction(0),-Fraction(float(p)).limit_denominator(100000)) for p in sol.ineqlin.marginals]
    penalties=[Fraction(0)]*len(cols)
    for k,j,x in zip(cut_rows,cut_cols,cut_data):penalties[j]+=cp[k]*x
    cert2=sum(p*cut[2] for p,cut in zip(cp,cuts))
    for v in range(n):
        cert2+=max(Fraction(scores[j])-penalties[j]-sum(price[i-n]*x for i,x in cols[j].items() if i>=n) for j in range(offsets[v],offsets[v+1]))
    # exact global chain via subset-max DP on suffix masks
    valid=[]
    for T in targets:
        witnesses=[]
        for a,b in T:
            for v in range(n):
                if v in (a,b):continue
                witness=0
                for e in (tuple(sorted((a,v))),tuple(sorted((b,v)))):
                    if e not in H:witness|=1<<R.index(e)
                assert witness
                witnesses.append(witness)
        valid.append([not any(s&w==w for w in witnesses) for s in range(1<<m)])
    C=sum(w*max(s.bit_count() for s in range(1<<m) if ok[s]) for w,ok in zip(weights,valid))
    dp=[0]*(1<<m)
    for t in range(r):
        best=dp[:]
        for i in range(m):
            for s in range(1<<m):
                if s>>i&1:best[s]=max(best[s],best[s^(1<<i)])
        dp=[best[s]+weights[t]*s.bit_count() if valid[t][s] and best[s]>=0 else -10**8 for s in range(1<<m)]
    J=max(dp); local2=sum(local)
    assert 2*J<=cert2<=local2<=static2 and 2*J<=2*C<=static2
    assert abs(float(cert2)+sol.fun)<1e-5
    return static2,local2,cert2,2*C,2*J,len(cols),len(price)

def main():
    rng=random.Random(20261206); rows=[]; start=time.monotonic()
    graphs=[g for g in nx.graph_atlas_g() if 3<=len(g)<=6 and nx.is_connected(g) and not any(nx.triangles(g).values())]
    for G in graphs:
        H=list(G.edges);n=len(G);h=len(H)
        for trial in range(12):
            order=H[:];rng.shuffle(order);r=min(h,3 if trial%2 else 2)
            sizes=sorted(rng.sample(range(1,h+1),r),reverse=True)
            targets=[set(order[:k]) for k in sizes];weights=[rng.randrange(1,5) for _ in sizes]
            st,lt,lp,c,j,cols,prices=solve(n,H,targets,weights)
            rows.append([nx.to_graph6_bytes(G,header=False).decode().strip(),str(H),str(targets),str(weights),st,lt,str(lp),c,j,cols,prices])
    with open('star_results.csv','w') as f:
        w=csv.writer(f);w.writerow(['graph6','H','targets','weights','twice_star_static','twice_star_temporal','twice_price_certificate','twice_global_static','twice_exact','columns','prices']);w.writerows(rows)
    print('graphs',len(graphs),'chains',len(rows),'columns',sum(x[9] for x in rows),'prices',sum(x[10] for x in rows))
    print('local temporal strict',sum(x[5]<x[4] for x in rows),'price strict',sum(Fraction(x[6])<x[5] for x in rows),'price beats global static',sum(Fraction(x[6])<x[7] for x in rows),'price exact',sum(Fraction(x[6])==x[8] for x in rows),'price integrality gap',sum(Fraction(x[6])>x[8] for x in rows))
    print('all exact bounds passed; seconds',round(time.monotonic()-start,3))
if __name__=='__main__':main()
