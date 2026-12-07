from itertools import combinations
from collections import Counter
import networkx as nx


def subs(x):
    y=x
    while True:
        yield y
        if not y:return
        y=(y-1)&x


def closure(n,E,H,chain,weights,side):
    missing=[j for j in range(len(E)) if not H>>j&1]
    lookup={e:j for j,e in enumerate(E)}
    G=nx.DiGraph(); source='s'; sink='t'; G.add_nodes_from([source,sink]); inf=1+len(missing)*sum(weights)
    # x=1 means inserted; z=x on crossing pairs and z=1-x on internal pairs.
    def cross(j):u,v=E[j];return ((side>>u)^(side>>v))&1
    def add(a,b):G.add_edge(a,b,capacity=inf)
    const=0; positive=0
    for r,S in enumerate(chain):
        for j in missing:
            v=(r,j);G.add_node(v)
            w=weights[r] if cross(j) else -weights[r]
            if w>0:G.add_edge(source,v,capacity=w);positive+=w
            else:G.add_edge(v,sink,capacity=-w);const+=weights[r]
            if r:
                if cross(j):add((r-1,j),v)
                else:add(v,(r-1,j))
        for j,(u,v) in enumerate(E):
            if not S>>j&1:continue
            for w in range(n):
                if w in (u,v):continue
                a,b=(lookup[tuple(sorted((u,w)))],lookup[tuple(sorted((v,w)))])
                # both present in H impossible since H triangle-free
                if H>>a&1 or H>>b&1:
                    f=b if H>>a&1 else a
                    assert not H>>f&1
                    if cross(f):add((r,f),sink)
                    else:add(source,(r,f))
                else:
                    assert cross(a)!=cross(b)
                    if not cross(a):a,b=b,a
                    add((r,a),(r,b))
    cut,(reachable,other)=nx.minimum_cut(G,source,sink)
    assert cut<inf
    return const+positive-cut


def test():
    cumulative=Counter();example=None;tested=0
    for n in (3,4,5):
        E=list(combinations(range(n),2));N=len(E)
        tris=[sum(1<<E.index(e) for e in combinations(t,2)) for t in combinations(range(n),3)]
        counts=Counter()
        for H in range(1,1<<N):
            if any(H&t==t for t in tris):continue
            # all protected chains that start with a bipartite subset of H
            m=[j for j in range(N) if not H>>j&1]; M=1<<len(m)
            live=[]
            for a in range(M):
                J=H|sum(1<<j for i,j in enumerate(m) if a>>i&1);L=H
                for t in tris:
                    if J&t==t:L&=~t
                live.append(L)
            caps={S:max(a.bit_count() for a,L in enumerate(live) if L&S==S) for S in subs(H)}
            counts['graphs']+=1
            joint={}
            for S in subs(H):
                if not S:continue
                side=next((a for a in range(1,1<<n) if all(((a>>u)^(a>>v))&1 for j,(u,v) in enumerate(E) if S>>j&1)),None)
                if side is None:continue
                early=[a.bit_count() if L&S==S else -N for a,L in enumerate(live)]
                # max over early completions contained in late mask
                for j in range(len(m)):
                    for a in range(M):
                        if a>>j&1:early[a]=max(early[a],early[a^(1<<j)])
                for T in subs(S):
                    if T==S or T==0:continue
                    best=max(early[a]+a.bit_count() for a,L in enumerate(live) if L&T==T)
                    independent=caps[S]+caps[T];assert best<=independent
                    key=(S.bit_count(),T.bit_count());joint[key]=max(joint.get(key,0),best)
                    counts['chains']+=1;counts['strict']+=best<independent
                    if best<independent and example is None:
                        example=(n,H,S,T,best,independent,side)
                        print('first strict',example,flush=True)
                    # all chains up to 4 vertices; deterministic sample of n=5, and all strict cases
                    if n<=4 or counts['chains']%101==0 or best<independent:
                        for weights in [(1,1),(2,3)]:
                            target=max(weights[0]*early[a]+weights[1]*a.bit_count() for a,L in enumerate(live) if L&T==T)
                            got=closure(n,E,H,[S,T],weights,side);assert got==target,(n,H,S,T,weights,got,target)
                            counts['flow_checks']+=1
            if nx.is_bipartite(nx.Graph([e for j,e in enumerate(E) if H>>j&1])):
                h=H.bit_count(); single=[0]+[max(v for S,v in caps.items() if S.bit_count()==k) for k in range(1,h+1)]
                # Partition horizons into singleton and adjacent pairs, minimizing upper sum.
                dp=[0]*(h+1)
                for k in range(1,h+1):
                    dp[k]=dp[k-1]+single[k]
                    if k>=2:dp[k]=min(dp[k],dp[k-2]+joint[k,k-1])
                raw=sum(single);opt=[0]*M
                for a in range(1,M):opt[a]=live[a].bit_count()+max(opt[a^(1<<j)] for j in range(len(m)) if a>>j&1)
                assert opt[-1]<=dp[h]<=raw
                counts['bipartite_prefixes']+=1;counts['global_pair_gain']+=dp[h]<raw;counts['pair_exact']+=dp[h]==opt[-1];counts['single_exact']+=raw==opt[-1]
                if dp[h]<raw:print('global strict',n,H,dp[h],raw,opt[-1],flush=True)
        cumulative.update(counts);print(n,dict(counts),flush=True)
    print('total',dict(cumulative),'example',example,flush=True)
if __name__=='__main__':test()
