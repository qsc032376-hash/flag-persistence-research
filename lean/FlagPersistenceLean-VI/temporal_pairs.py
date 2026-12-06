from itertools import combinations
from ast import literal_eval
from pathlib import Path
import csv, time

def solve(n,H):
    H=tuple(sorted(H)); m=len(H); E=set(H); R=[e for e in combinations(range(n),2) if e not in E]; M=len(R); ri={e:i for i,e in enumerate(R)}; full=(1<<m)-1
    W=[]
    for u,v in H:
        W.append([sum(1<<ri[e] for e in [tuple(sorted((u,z))),tuple(sorted((v,z)))] if e in ri) for z in range(n) if z not in (u,v)])
        assert all(W[-1]); assert sum(x.bit_count() for x in W[-1])==(sum(W[-1])).bit_count()
    C=[0]*(1<<m); J=[[0]*m for _ in C]; exact=[0]*(1<<M); live=[0]*(1<<M); updates=0
    for s in range(1<<M):
        k=s.bit_count(); deaths=[sum(s&w==w for w in ww) for ww in W]; l=sum(1<<i for i,d in enumerate(deaths) if not d); live[s]=l
        if s:
            b=s; best=0
            while b:
                t=b&-b;b-=t;best=max(best,exact[s^t])
            exact[s]=best+l.bit_count()
        sub=l
        while True:
            C[sub]=max(C[sub],k); b=full^sub
            while b:
                t=b&-b;b-=t;i=t.bit_length()-1
                val=2*k-deaths[i]; J[sub][i]=max(J[sub][i],val);updates+=1
            if not sub:break
            sub=(sub-1)&l
    # pair capacity J[K][e] for K+e -> K. Chain groups with 1 or 2 levels.
    one=[0]*len(C); even=[0]*len(C); odd=[0]*len(C)
    gaps=0
    for l in range(1,len(C)):
        k=l.bit_count(); bs=[i for i in range(m) if l>>i&1]
        one[l]=C[l]+max(one[l^(1<<i)] for i in bs)
        for i in bs:
            K=l^(1<<i); assert J[K][i]<=C[l]+C[K]
            gaps+=J[K][i]<C[l]+C[K]
        if k==1:even[l]=odd[l]=C[l];continue
        even[l]=max(J[l^(1<<i)][i]+even[l^(1<<i)^(1<<j)] for i in bs for j in bs if i!=j)
        odd[l]=C[l]+max(even[l^(1<<i)] for i in bs)
    p=m*(m+1)//2
    assert exact[-1]<=min(even[-1],odd[-1])<=one[-1]
    return [p+exact[-1],p+one[-1],p+even[-1],p+odd[-1],p+min(even[-1],odd[-1]),gaps,updates,1<<M,1<<m],(W,live,C,J)

def direct_check(W,live,C,J):
    # independent nested-state brute force for tiny cases
    m=len(W); check=0
    for s2,l2 in enumerate(live):
        s1=s2
        while True:
            l1=live[s1]; b=l1
            while b:
                t=b&-b;b-=t;i=t.bit_length()-1
                k=l2
                while True:
                    if not k&t and k&l1==k:
                        assert s1.bit_count()+s2.bit_count()<=J[k][i];check+=1
                    if not k:break
                    k=(k-1)&l2
            if not s1:break
            s1=(s1-1)&s2
    # Independent exact maximum over all nested suffix states.
    brute=[[0]*m for _ in C]
    for s2,l2 in enumerate(live):
        s1=s2
        while True:
            b=live[s1]
            while b:
                t=b&-b;b-=t;i=t.bit_length()-1;k=l2&~t;base=k
                while True:
                    brute[k][i]=max(brute[k][i],s1.bit_count()+s2.bit_count())
                    if not k:break
                    k=(k-1)&base
            if not s1:break
            s1=(s1-1)&s2
    assert brute==J
    return check

def main():
    src=Path('prior_temporal_results.csv')
    cases=list(csv.DictReader(src.open())); rows=[]; checks=0
    for ix,r in enumerate(cases):
        n=int(r['n']);H=literal_eval(r['edges']);out,meta=solve(n,H)
        assert out[0]==int(r['exact']) and out[1]==int(r['global_upper'])
        if n<=4:checks+=direct_check(*meta)
        rows.append([ix,r['name'],n,len(H),*out,r['edges']])
        if ix%100==0:print('completed',ix+1,flush=True)
    with open('temporal_results.csv','w') as f:
        w=csv.writer(f);w.writerow(['id','name','n','h','exact','single_chain','pair_chain','shifted_chain','best_pair','strict_local_pairs','updates','suffix_states','live_states','edges']);w.writerows(rows)
    print('cases',len(rows),'single_exact',sum(r[4]==r[5] for r in rows),'pair_exact',sum(r[4]==r[8] for r in rows),'strict_improvements',sum(r[8]<r[5] for r in rows),'local_strict_pairs',sum(r[9] for r in rows),'updates',sum(r[10] for r in rows),'suffix_states',sum(r[11] for r in rows),'live_states',sum(r[12] for r in rows),'independent_checks',checks,flush=True)
if __name__=='__main__':main()
