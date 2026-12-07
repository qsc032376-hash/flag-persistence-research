from verify import closure,subs
from itertools import combinations
import random

def test():
    rng=random.Random(20261206); checked=0
    for n in (5,6,7):
        E=list(combinations(range(n),2));N=len(E)
        tris=[sum(1<<E.index(e) for e in combinations(t,2)) for t in combinations(range(n),3)]
        for _ in range(60):
            # Dense bipartite prefix so exhaustive subset reference remains practical.
            side=(1<<(n//2))-1
            cross=[j for j,(u,v) in enumerate(E) if ((side>>u)^(side>>v))&1]
            rng.shuffle(cross);h=rng.randint(max(4,len(cross)-2),len(cross));H=sum(1<<j for j in cross[:h]);m=[j for j in range(N) if not H>>j&1];M=1<<len(m)
            live=[]
            for a in range(M):
                J=H|sum(1<<j for i,j in enumerate(m) if a>>i&1);L=H
                for t in tris:
                    if J&t==t:L&=~t
                live.append(L)
            chain=[H];curr=H
            for _ in range(2 if checked%2 else 3):
                bits=[j for j in range(N) if curr>>j&1];curr^=1<<rng.choice(bits);chain.append(curr)
            weights=[rng.randrange(1,6) for _ in chain];dp=[0]*M
            for S,w in zip(chain,weights):
                for j in range(len(m)):
                    for a in range(M):
                        if a>>j&1:dp[a]=max(dp[a],dp[a^(1<<j)])
                dp=[v+w*a.bit_count() if L&S==S else -10**9 for a,(v,L) in enumerate(zip(dp,live))]
            expected=max(dp);actual=closure(n,E,H,chain,weights,side)
            assert actual==expected,(n,H,chain,weights,actual,expected)
            checked+=1
        print(n,checked,flush=True)
if __name__=='__main__':test()
