from itertools import combinations

def lower(n, H, k, C):
    deg=[0]*n
    for u,v in H: deg[u]+=1;deg[v]+=1
    h=len(H); top=sorted(deg,reverse=True)
    q=next(r for r in range(n+1) if sum(top[:r])>=max(k,2*k-C))
    dp={(0,0):0}
    for v in range(n):
        ds=sorted(deg[u if w==v else w] for u,w in H if u==v or w==v)
        costs=[max(0,q-1)]+[max(0,q-1,d-1) for d in ds]
        nxt={}
        for (r,s),cost in dp.items():
            for j,c in enumerate(costs):
                if r+j>2*k or c>n-1-deg[v]: continue
                key=(r+j,s+(j>0))
                nxt[key]=min(nxt.get(key,10**9),cost+c)
        dp=nxt
    vals=[max(cost,(2*n-s)*q-s) for (r,s),cost in dp.items() if r==2*k and s*s>=4*k and s*s*(2*C-h+k)>=8*k*k]
    assert vals
    new=(min(vals)+1)//2
    oldweights=sorted((min(k,deg[u])+min(k,deg[v]) for u,v in combinations(range(n),2) if (u,v) not in H),reverse=True)
    target=(n-2)*k+n*max(0,k-C)
    acc=old=0
    while acc<target:
        acc+=oldweights[old];old+=1
    return new,old

def test():
    states=cases=strict=joint=irreg=irreg_strict=high=high_strict=0; ex=None; high_ex=None
    for n in [3,4,5,6]:
        es=list(combinations(range(n),2)); N=len(es); allmask=(1<<N)-1
        tris=[sum(1<<es.index(e) for e in combinations(t,2)) for t in combinations(range(n),3)]
        for hmask in range(1,1<<N):
            if any(hmask&t==t for t in tris):continue
            if n==6 and hmask.bit_count()<6:continue
            H={e for i,e in enumerate(es) if hmask>>i&1}; h=len(H)
            C=max(sum(((mask>>u)^(mask>>v))&1 for u,v in H) for mask in range(1<<n))
            d=[sum(v in e for e in H) for v in range(n)]
            irregular=min(d)!=max(d)
            # normalized standard deviation >= 0.05, via integer comparison
            hv=400*(n*sum(x*x for x in d)-4*h*h)>=n**4
            actual=[N+1]*(h+1); missing=allmask^hmask
            s=missing
            while True:
                j=hmask|s;live=hmask
                for tri in tris:
                    if j&tri==tri:live&=~tri
                k=live.bit_count();actual[k]=min(actual[k],N-j.bit_count())
                if not s:break
                s=(s-1)&missing
            for k in range(h-1,-1,-1):actual[k]=min(actual[k],actual[k+1])
            for k in range(1,h+1):
                new,old=lower(n,H,k,C)
                assert new<=actual[k] and old<=actual[k],(n,H,k,new,old,actual[k])
                cases+=1
                irreg+=irregular; irreg_strict+=irregular and new>old
                high+=hv; high_strict+=hv and new>old
                if hv and new>old and (high_ex is None or new-old>high_ex["gain"]):
                    high_ex={"n":n,"H":sorted(H),"k":k,"new":new,"old":old,"actual":actual[k],"gain":new-old,"degrees":d}
                if new>old:
                    strict+=1
                    if ex is None or new-old>ex['gain']:ex={'n':n,'H':sorted(H),'k':k,'new':new,'old':old,'actual':actual[k],'gain':new-old}
                if max(new,old)==actual[k]:joint+=1
            states+=1
        print(n,states,cases,strict,joint,irreg,irreg_strict,high,high_strict,ex,high_ex,flush=True)
if __name__=='__main__':test()
