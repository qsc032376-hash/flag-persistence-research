from itertools import combinations
from collections import defaultdict

def check(n,minedges=1):
    E=list(combinations(range(n),2));N=len(E);full=(1<<N)-1
    triangles=[sum(1<<E.index(e) for e in combinations(t,2)) for t in combinations(range(n),3)]
    counts=defaultdict(int);ex=None
    for H in range(1,1<<N):
        h=H.bit_count()
        if h<minedges or any(H&t==t for t in triangles):continue
        cuts=[sum(1<<i for i,(u,v) in enumerate(E) if ((a>>u)^(a>>v))&1) for a in range(1,1<<(n-1))]
        A=max(range(1,1<<(n-1)),key=lambda a:((H&cuts[a-1]).bit_count(),a))
        blocks=[sum(1<<i for i,(u,v) in enumerate(E) if ((A>>u)&1)==((A>>v)&1)==s) for s in (1,0)]+[cuts[A-1]]
        rem=full^H;cap={};livecount={};layer=[0]*(N-h+1)
        s=rem
        while True:
            J=H|s;live=H
            for t in triangles:
                if J&t==t:live&=~t
            k=live.bit_count();r=tuple((s&b).bit_count() for b in blocks)
            cap[r]=max(cap.get(r,0),k);layer[s.bit_count()]=max(layer[s.bit_count()],k);livecount[s]=k
            if not s:break
            s=(s-1)&rem
        opt={0:0};blockdp={(0,0,0):0}
        for s in sorted(livecount,key=int.bit_count):
            if s:opt[s]=livecount[s]+max(opt[s^(1<<i)] for i in range(N) if s>>i&1)
        for r in sorted(cap,key=sum):
            if sum(r):blockdp[r]=cap[r]+max(blockdp[tuple(x-(j==i) for j,x in enumerate(r))] for i in range(3) if r[i])
        end=tuple((rem&b).bit_count() for b in blocks)
        v=blockdp[end];w=sum(layer[1:]);q=opt[rem]
        assert q<=v<=w
        counts['graphs']+=1;counts['states']+=len(livecount);counts['block_states']+=len(cap);counts['improved']+=v<w;counts['exact']+=v==q;counts['stage_exact']+=w==q
        if ex is None or w-v>ex[0]:ex=(w-v,n,[e for i,e in enumerate(E) if H>>i&1],A,q,v,w)
    print(n,dict(counts),ex,flush=True)
if __name__=='__main__':
    for n,k in [(3,1),(4,1),(5,1),(6,6)]:check(n,k)
