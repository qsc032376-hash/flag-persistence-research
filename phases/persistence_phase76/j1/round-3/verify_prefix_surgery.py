from itertools import combinations
from functools import lru_cache
from fractions import Fraction as F

def tests(n):
    es=list(combinations(range(n),2))
    ix={e:i for i,e in enumerate(es)}
    tri=[sum(1<<ix[e] for e in combinations(t,2)) for t in combinations(range(n),3)]
    E=(1<<len(es))-1
    disj=[sum(1<<j for j,e2 in enumerate(es) if not set(e)&set(e2)) for e in es]
    def live(H,G):
        dead=0
        for t in tri:
            if t&G==t:dead|=t
        return H&~dead
    def opt(H,filter):
        def reward(l,i):
            return (l&disj[i]).bit_count() if filter else l.bit_count()
        @lru_cache(None)
        def dp(s):
            if not s:return 0
            l=live(H,H|s)
            return max(dp(s^b)+reward(l,i) for b,i in bits(s))
        start=0;S=0
        for b,i in bits(H):
            S|=b
            start+=reward(S,i)
        return start+dp(E^H)
    allowed=[H for H in range(E+1) if not any(H&t==t for t in tri)]
    qglobal=max(opt(H,False) for H in allowed)
    num=max(opt(H,True) for H in allowed)
    p=F(num,sum(d.bit_count() for d in disj))
    cuts=[sum(1<<k for k,(v,w) in enumerate(es) if (a>>v&1)!=(a>>w&1)) for a in range(1<<n)]
    checks=0
    for H in allowed:
        oo=[(b,i) for b,i in bits(E^H)]
        for order in (oo,oo[::-1],sorted(oo,key=lambda v:(es[v[1]][1],es[v[1]][0]))):
            h=H.bit_count();score=h*(h+1)//2;G=H
            log=[]; prefix_tests=[]
            for j,(b,i) in enumerate(order,1):
                G|=b;l=live(H,G);w=(H^l).bit_count()
                score+=h-w
                U=G^l
                ndis=sum((U&disj[k]).bit_count() for _,k in bits(U))
                dead_sum=w+sum(v for _,v in log)
                log.append((p*ndis-F(w*(w+1),2)-j*w+dead_sum,w))
                tail_nontri=live(G^H,G).bit_count()
                protected=live(G,G)
                U_all=G^protected
                ndis_all=sum((U_all&disj[k]).bit_count() for _,k in bits(U_all))
                m=(w+j-tail_nontri)
                v=h-w+tail_nontri
                protected_score=v*(v+1)//2+v*m
                mx=max((U_all&c).bit_count() for c in cuts)
                prefix_tests.append(max(p*ndis_all,mx*(mx+1)//2)+protected_score-score)
            assert all(qglobal-score>=gain for gain in prefix_tests)
            for gain,w in log:
                assert qglobal-score>=gain
                checks+=1
    print(n,"exact maximum",qglobal,"template probability",p,"verified cuts",checks)

def bits(x):
    while x:
        b=x&-x;x^=b
        yield b,b.bit_length()-1
for n in [4,5]:
    tests(n)
