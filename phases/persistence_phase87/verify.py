from itertools import combinations
from functools import lru_cache
from random import Random
import csv

def solve(n,H):
    H=tuple(sorted(H)); m=len(H); HS=set(H)
    R=tuple(e for e in combinations(range(n),2) if e not in HS); M=len(R); full=(1<<M)-1; rid={e:i for i,e in enumerate(R)}
    inc=[sum(1<<j for j,e in enumerate(R) if z in e) for z in range(n)]
    single=[]; pairs=[]; req=[]
    for u,v in H:
        f=0; pp=[]; rr=[]
        for z in range(n):
            if z in (u,v):continue
            a=rid.get(tuple(sorted((u,z)))); b=rid.get(tuple(sorted((v,z))))
            mask=(0 if a is None else 1<<a)|(0 if b is None else 1<<b)
            assert mask
            rr.append(mask)
            if a is None or b is None:f|=mask
            else:pp.append((a,b))
        single.append(f); pairs.append(pp); req.append(rr)
    caps=[[0]*(1<<m) for _ in range(3)]
    for l in range(1<<m):
        forbidden=0; adj=[0]*M; b=l
        while b:
            t=b&-b;b-=t;i=t.bit_length()-1;forbidden|=single[i]
            for a,c in pairs[i]:adj[a]|=1<<c;adj[c]|=1<<a
        allowed=full^forbidden
        @lru_cache(None)
        def alpha(s):
            if not s:return 0
            isolated=0;best=-1;deg=-1;b=s
            while b:
                t=b&-b;b-=t;i=t.bit_length()-1;d=(adj[i]&s).bit_count()
                if d==0:isolated|=t
                if d>deg:best=i;deg=d
            if isolated:return isolated.bit_count()+alpha(s^isolated)
            t=1<<best
            return max(alpha(s^t),1+alpha(s&~(t|adj[best])))
        caps[0][l]=allowed.bit_count()
        if any(adj[i]&allowed for i in range(M) if allowed>>i&1):
            caps[1][l]=min(caps[0][l],sum(alpha(allowed&ss) for ss in inc)//2)
            caps[2][l]=alpha(allowed)
        else:caps[1][l]=caps[2][l]=caps[0][l]
        assert caps[2][l]<=caps[1][l]<=caps[0][l]
    bounds=[]
    for cap in caps:
        dp=[0]*(1<<m);start=(1<<m)-1;dp[start]=cap[start]*m
        for l in range(start-1,-1,-1):
            b=start^l;best=0
            while b:
                t=b&-b;b-=t;p=l|t
                assert cap[p]<=cap[l]
                best=max(best,dp[p]+(cap[l]-cap[p])*l.bit_count())
            dp[l]=best
        bounds.append(m*(m+1)//2+dp[0])
    dp=[0]*(1<<M); max_seen=[-1]*(1<<m)
    for s in range(1<<M):
        l=sum(1<<i for i,r in enumerate(req) if all(s&mask!=mask for mask in r))
        assert s.bit_count()<=caps[2][l]
        max_seen[l]=max(max_seen[l],s.bit_count())
        if s:
            b=s;best=0
            while b:
                t=b&-b;b-=t;best=max(best,dp[s^t])
            dp[s]=best+l.bit_count()
    for i in range(m):
        for l in range(1<<m):
            if not l>>i&1:max_seen[l]=max(max_seen[l],max_seen[l|1<<i])
    assert max_seen==caps[2]
    q=m*(m+1)//2+dp[-1];assert q<=bounds[2]<=bounds[1]<=bounds[0]
    return bounds,q,1<<m,1<<M

def blow(weights,E):
    typ=[i for i,w in enumerate(weights) for _ in range(w)];E={tuple(sorted(e)) for e in E}
    return len(typ),[e for e in combinations(range(len(typ)),2) if tuple(sorted((typ[e[0]],typ[e[1]]))) in E]

def main():
    rng=Random(87);cases=[]
    for n in range(3,6):
        edges=list(combinations(range(n),2))
        for mask in range(1,1<<len(edges)):
            H=[e for i,e in enumerate(edges) if mask>>i&1];S=set(H)
            if any((i,j) in S and (i,k) in S and (j,k) in S for i,j,k in combinations(range(n),3)):continue
            cases.append((f'labeled{n}',n,H))
    for n in [6,7]:
        for _ in range(12):
            order=list(combinations(range(n),2));rng.shuffle(order);H=set()
            for u,v in order:
                if rng.random()<.75 and not any(tuple(sorted((u,z))) in H and tuple(sorted((v,z))) in H for z in range(n) if z not in (u,v)):H.add((u,v))
            if H and n*(n-1)//2-len(H)<=16:cases.append((f'random{n}',n,list(H)))
    C5=[(i,(i+1)%5) for i in range(5)]
    for name,w,E in [('C5',[1]*5,C5),('C5_7',[1,2,1,2,1],C5),('P4',[2,2,1,2],[(0,1),(1,2),(2,3)]),('K4,4',[4,4],[(0,1)]),('Gamma3',[1]*8,[(i,j) for i,j in combinations(range(8),2) if j-i in (3,4,5)])]:
        n,H=blow(w,E);cases.append((name,n,H))
    rows=[]
    for name,n,H in cases:
        bounds,q,states,suffix=solve(n,H)
        rows.append([name,n,len(H),*bounds,q,states,suffix,repr(sorted(H))])
        if not name.startswith(('labeled','random')):print(rows[-1],flush=True)
    with open('results.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['name','n','h','single_upper','star_upper','global_upper','exact','live_states','suffix_states','edges']);wr.writerows(rows)
    print('cases',len(rows),'live states',sum(r[7] for r in rows),'suffix states',sum(r[8] for r in rows),'strict star improvements',sum(r[4]<r[3] for r in rows),'strict global improvements',sum(r[5]<r[4] for r in rows),'exact global bounds',sum(r[5]==r[6] for r in rows),'all assertions passed',flush=True)
if __name__=='__main__':main()
