from itertools import combinations
from functools import lru_cache

def data(n):
    pairs=tuple(combinations(range(n),2))
    ix={e:i for i,e in enumerate(pairs)}
    T=[sum(1<<ix[e] for e in combinations(t,2)) for t in combinations(range(n),3)]
    return pairs, T
def answers(n,H):
    pairs,T=data(n)
    full=(1<<len(pairs))-1
    rem=full^H
    @lru_cache(None)
    def dp(s):
        if not s:return 0
        G=H|s; dead=0
        for t in T:
            if G&t==t:dead|=t
        l=(H&~dead).bit_count()
        v=s;c=0
        while v:
            b=v&-v;v^=b
            c=max(c,dp(s^b)+l)
        return c
    h=H.bit_count()
    return h*(h+1)//2+dp(rem)
checks=0
for core in range(1,5):
    cp,T=data(core)
    for H in range(1<<len(cp)):
        if any(H&t==t for t in T):continue
        n=core+2
        pairs,_=data(n)
        ix={e:i for i,e in enumerate(pairs)}
        I=sum(1<<ix[p] for i,p in enumerate(cp) if H>>i&1)
        q0=answers(n,I)
        q1=answers(n,I|(1<<ix[core,core+1]))
        assert q1>=q0+1 # standalone edge contributes one finite prefix credit
        checks+=1
print(checks,"exact isolate-insertion regressions passed")
