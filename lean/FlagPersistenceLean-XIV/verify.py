from itertools import combinations
from random import Random
from fractions import Fraction as F
from math import isqrt
rng=Random(1414)

def adj(n,edges):
    A=[set() for _ in range(n)]
    for u,v in edges:A[u].add(v);A[v].add(u)
    return A

def live(n,H,G):
    A=adj(n,G)
    return {e for e in H if not A[e[0]]&A[e[1]]}

def score(n,H,order):
    G=set(H); Q=len(H)*(len(H)+1)//2
    for e in order:G.add(e);Q+=len(live(n,H,G))
    return Q

def match(n,L):
    A=adj(n,L)
    def go(S):
        if not S:return 0
        u=min(S); S=S-{u}
        return max([go(S)]+[1+go(S-{v}) for v in A[u]&S])
    return go(set(range(n)))

stats=dict(graphs=0,root_cuts=0,edge_roots=0,core_states=0,comparison_schedules=0,comparison_events=0)
def graph_checks(n,H):
    A=adj(n,H); m=len(H); E=list(combinations(range(n),2)); sigma=n*m-sum(len(x)**2 for x in A)
    assert sigma>=0
    assert sigma==sum(n-len(A[u])-len(A[v]) for u,v in H)
    Is=Ds=0
    for u in range(n):
        X=A[u]; Y=set(range(n))-X
        I=sum(a in Y and b in Y for a,b in H)
        D=len(X)*len(Y)-(m-I)
        assert I>=0 and D>=0 and all(not(a in X and b in X) for a,b in H)
        Is+=I;Ds+=D;stats['root_cuts']+=1
    assert Is==sigma and Ds==2*sigma
    S=[sum(n-len(A[u])-len(A[v]) for v in A[u]) for u in range(n)]
    sumD=0; sumR=0; sumR2=0
    for u,v in H:
        X=A[u];Y=A[v]; R=set(range(n))-X-Y
        assert not X&Y
        D=len(X)*len(Y)-sum((a in X and b in Y) or (b in X and a in Y) for a,b in H)
        assert D<=min(S[u],S[v])
        sumD+=D;sumR+=len(R);sumR2+=len(R)**2;stats['edge_roots']+=1
    assert sumR==sigma and 2*sumD<=n*sigma-sumR2
    if m and sigma==0:
        u,v=next(iter(H)); X=A[u];Y=A[v];assert len(X)+len(Y)==n and m==len(X)*len(Y)
    stats['graphs']+=1
    return A,sigma

def core_checks(n,H,G,sigma):
    L=live(n,H,G); h=len(H); t=len(G); ell=len(L); A=adj(n,H); B=adj(n,G)
    for r in range(1,n//2+1):
        S=set(range(n)); C=set(L)
        while True:
            D=adj(n,C); v=next((v for v in S if len(D[v])<r),None)
            if v is None:break
            S.remove(v); C={e for e in C if v not in e}
        s=len(S);w=n-s; k=match(n,C); ep=len(C); a=sum(len(A[v]) for v in S); g=sum(len(B[v])-len(A[v]) for v in S)
        assert g*r<=sigma and ell-ep<=r*w
        assert ep<=k*(s-k)
        assert 2*t<=w*w+2*min(h,a)+2*g
        assert 2*(t+ep)<=w*w+2*a+2*g
        assert 2*t<=w*w+a+g+(s-k)*w
        assert sum((u in S) != (v in S) for u,v in G)<=(s-k)*w
        stats['core_states']+=1

def compare(n,H,order,X,eta):
    Y=set(range(n))-X; E=set(combinations(range(n),2)); K={e for e in E if (e[0] in X)!=(e[1] in X)}
    I=H-K; D=K-H; dm=[sum(v in e for e in D) for v in range(n)]
    R={v for v in range(n) if dm[v]>eta*n}
    kept=lambda e: e not in K and not(set(e)&R)
    retained=[e for e in order if kept(e)]
    init=sorted(e for e in I if kept(e)); final=sorted(E-K-set(init)-set(retained))
    G=set(H); Gk=K|set(init)
    for f in order:
        G.add(f)
        if kept(f):
            Gk.add(f)
            assert len(live(n,H,G))-len(live(n,K,Gk))<=len(I)+eta*n*n
            stats['comparison_events']+=1
    Q=score(n,H,order); Qk=score(n,K,init+retained+final)
    # exact finite inequality prior to normalizing
    cap=max(0,(len(H)*(len(H)+1)-len(K)*(len(K)+1))//2)
    assert Q-Qk<=cap+len(H)*(len(D)+len(R)*n)+(len(I)+eta*n*n)*(len(E)-len(K))
    assert eta*n*len(R)<=2*len(D)
    stats['comparison_schedules']+=1

# Exhaustive H on 5 vertices, and every supergraph G of each triangle-free H.
n=5; E=list(combinations(range(n),2)); full=(1<<len(E))-1
for mask in range(full+1):
    H={e for i,e in enumerate(E) if mask>>i&1}
    A=adj(n,H)
    if any(A[u]&A[v] for u,v in H):continue
    A,sigma=graph_checks(n,H)
    rem=full^mask; S=rem
    while True:
        G=H|{e for i,e in enumerate(E) if S>>i&1}
        core_checks(n,H,G,sigma)
        if not S:break
        S=(S-1)&rem
for z in range(300):
    n=rng.randint(6,14); E=list(combinations(range(n),2)); rng.shuffle(E); H=set(); A=[set() for _ in range(n)]
    for u,v in E:
        if not(A[u]&A[v]) and rng.random()<.7:H.add((u,v) if u<v else (v,u));A[u].add(v);A[v].add(u)
    A,sigma=graph_checks(n,H); order=list(set(E)-H);rng.shuffle(order); G=set(H)|set(order[:rng.randrange(len(order)+1)])
    core_checks(n,H,G,sigma)
    for u in rng.sample(range(n),min(n,3)):
        for eta in [F(1,10),F(1,4),F(1,2)]:compare(n,H,order,A[u],eta)
for k,v in stats.items():print(k,v)
print('all assertions passed')
