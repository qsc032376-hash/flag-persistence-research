from itertools import combinations
from anytime import Instance,bits,verify
def exact(P):
    F=P.full
    f=[0]*(F+1)
    for s in range(F-1,-1,-1):
        f[s]=max(
            sum(all((z&(s|b))!=z for z in row) for row in P.W)+f[s|b]
            for b in bits(F^s)
        )
    return P.prefix+f[0]
for n in [3,4,5]:
    E=list(combinations(range(n),2)); count=0
    for code in range(1<<len(E)):
        H=[e for j,e in enumerate(E) if code>>j&1]
        try:P=Instance(n,H,-1)
        except ValueError:continue
        q=exact(P)
        stopped=P.solve(1,rollouts=2)
        finished=P.solve(100000,rollouts=2)
        assert verify(stopped)[0]<=q<=stopped['upper']
        assert verify(finished)==(q,q)
        count+=1
        # These cache entries are only for one independent instance at a time.
        for name in ('state','children','upper','rank_bound','match'):
            getattr(Instance,name).cache_clear()
    print(n,count,"all partial intervals certified, all full answers exact",flush=True)
