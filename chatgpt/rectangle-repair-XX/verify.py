from itertools import combinations
from functools import lru_cache
from fractions import Fraction as F
import random
from previous import edge,trace,solve

def score(n,H,O):return len(H)*(len(H)+1)//2+sum(map(len,trace(n,H,O)))

def compressed(C,H):
    n=sum(map(len,C));E=set(combinations(range(n),2));cls={v:i for i,A in enumerate(C) for v in A};pos={v:i for A in C for i,v in enumerate(A)}
    T=sorted(f for f in E-H if cls[f[0]]!=cls[f[1]]); ix={f:1<<i for i,f in enumerate(T)}
    def rule(f):
        if f in H:return (0,0,0)
        if f in ix:return (1,ix[f],0)
        return (2,cls[f[0]],max(pos[f[0]],pos[f[1]])+1)
    W=[[(rule(edge(u,z)),rule(edge(v,z))) for z in range(n) if z not in (u,v)] for u,v in H]
    @lru_cache(None)
    def live(k,s):
        def present(r):return r[0]==0 or (r[0]==1 and s&r[1]) or (r[0]==2 and k[r[1]]>=r[2])
        return sum(not any(present(a) and present(b) for a,b in ws) for ws in W)
    def opts(k,s):
        for i,ki in enumerate(k):
            if ki<len(C[i]) and len(C[i])>=2:
                kk=list(k);kk[i]=ki+1 if ki else 2;kk=tuple(kk)
                block=list(combinations(C[i][:2],2)) if not ki else [edge(v,C[i][ki]) for v in C[i][:ki]]
                yield kk,s,block
        for i,f in enumerate(T):
            if not s>>i&1:yield k,s|1<<i,[f]
    @lru_cache(None)
    def dp(k,s):
        if not live(k,s):return 0
        return max((len(B)*live(kk,ss)+dp(kk,ss) for kk,ss,B in opts(k,s)),default=0)
    k=(0,)*len(C);s=0;q=len(H)*(len(H)+1)//2+dp(k,s);O=[]
    while (choices:=list(opts(k,s))):
        k,s,B=max(choices,key=lambda x:len(x[2])*live(x[0],x[1])+dp(x[0],x[1]));O+=B
    assert len(O)==len(E-H) and set(O)==E-H and score(n,H,O)==q
    return q,O,dp.cache_info().currsize,len(T)

def data(n,H,O,P):
    G=set(H);rows=[]
    for t in O:
        G.add(t)
        for e in H|P:
            if e==t:continue
            W=set();dead=False
            for z in range(n):
                if z in e:continue
                a,b=edge(e[0],z),edge(e[1],z)
                if a in G and b in G:dead=True;break
                if a in G and b in P-G:W.add(b)
                if b in G and a in P-G:W.add(a)
            if not dead:
                if t in P:W.add(t)
                rows.append((e,frozenset(W)))
    return rows

def expectation(H,P,rows,pr):
    h=len(H);v=F(h*(h+1),2)+(h+1)*sum(pr.values())+sum(pr[a]*pr[b] for a,b in combinations(P,2))
    for e,W in rows:
        val=F(1) if e in H else pr[e]
        for w in W:val*=1-pr[w]
        v+=val
    return v

def derandomize(H,P,rows,p):
    pr={e:p for e in P};ex=expectation(H,P,rows,pr)
    for e in sorted(P):
        pr[e]=F(0);a=expectation(H,P,rows,pr);pr[e]=F(1);b=expectation(H,P,rows,pr)
        if a>b:pr[e]=F(0)
    v=expectation(H,P,rows,pr);assert v>=ex
    return {e for e in P if pr[e]},v

def single_gain(n,H,O,f):
    hist=trace(n,H,O);m=len(O);t=O.index(f)+1;R={e:0 for e in H};R.update({e:i+1 for i,e in enumerate(O)})
    def tau(e):return min((max(R[edge(e[0],z)],R[edge(e[1],z)]) for z in range(n) if z not in e),default=m+1)
    df=tau(f);loss=0
    for e in H:
        if len(set(e)&set(f))!=1:continue
        g=tuple(sorted(set(e)^set(f)));loss+=max(0,min(t,tau(e))-R[g])
    return len(H)-len(hist[t-1])+df-int(t<df)-loss

def check(n,H,O,P,rng):
    rows=data(n,H,O,P);base=score(n,H,O);singles=[]
    assert expectation(H,P,rows,{e:F(0) for e in P})==base
    for f in P:
        v=score(n,H|{f},[e for e in O if e!=f]);assert v-base==single_gain(n,H,O,f);singles.append(v-base)
    for _ in range(5):
        K={e for e in P if rng.random()<.5};assert score(n,H|K,[e for e in O if e not in K])==expectation(H,P,rows,{e:F(int(e in K)) for e in P})
    K,v=derandomize(H,P,rows,F(1,2));assert v==score(n,H|K,[e for e in O if e not in K]);return max(singles,default=0),v-base

def main():
    rng=random.Random(2020);stats=[0,0,0,0]
    for n in range(3,9):
        for _ in range(35):
            cut=rng.randrange(1,n);J={edge(u,v) for u in range(cut) for v in range(cut,n)};H={e for e in J if rng.random()<.7};P=J-H;O=sorted(set(combinations(range(n),2))-H);rng.shuffle(O)
            check(n,H,O,P,rng);stats[0]+=1;stats[1]+=len(P);stats[2]+=5;stats[3]+=1
    print('random, single, subset, derandomization checks',stats,flush=True)
    rows=[];independent=0
    for n in range(4,8):
        for cuts in combinations(range(1,n),3):
            C=[list(range(a,b)) for a,b in zip((0,)+cuts,cuts+(n,))];w=tuple(map(len,C));H={edge(u,v) for i in range(3) for u in C[i] for v in C[i+1]};q,O,states,cross=compressed(C,H)
            q0,_=solve(n,H);assert q==q0;independent+=1
            P={edge(u,v) for u in C[0] for v in C[3]};J=H|P;single,gain=check(n,H,O,P,rng);full=score(n,J,[f for f in O if f not in P])-q
            rows.append((w,q,states,cross,single,full,gain,100*len(H)>=19*n*n))
    dense=[r for r in rows if r[-1]]
    print('P4 count, independent exact full DP, compressed states:',len(rows),independent,sum(r[2] for r in rows))
    print('dense>=.19: count, positive single, positive full replay, positive derandom:',len(dense),*[sum(r[i]>0 for r in dense) for i in (4,5,6)])
    print('all P4: positive single, full replay, derandom:',*[sum(r[i]>0 for r in rows) for i in (4,5,6)])
    print('dense failures:',[r for r in dense if r[4]<=0]);print('all assertions passed')
if __name__=='__main__':main()
