from itertools import combinations

def run():
    graphs=states=checks=gains=actualgains=0;maxgain=0;example=None
    for n in (3,4,5,6):
        E=list(combinations(range(n),2));N=len(E);full=(1<<N)-1
        ix={e:i for i,e in enumerate(E)}
        tris=[sum(1<<ix[e] for e in combinations(T,2)) for T in combinations(range(n),3)]
        size=[next(s for s in range(n+1) if s*(s-1)//2>=r) for r in range(N+1)]
        for H in range(1,1<<N):
            h=H.bit_count()
            if (n==6 and h<6) or any(H&t==t for t in tris):continue
            graphs+=1;rem=full^H
            adj=[0]*n
            for i,(u,v) in enumerate(E):
                if H>>i&1:adj[u]|=1<<v;adj[v]|=1<<u
            strong=[sum(1<<i for i,(u,v) in enumerate(E) if rem>>i&1 and (adj[u]&adj[v]).bit_count()>=t) for t in range(1,n-1)]
            weak=[(rem^v).bit_count() for v in strong]
            def bounds(rs):
                z=[size[r] for r in rs]
                old=max([0]+[max((t*s+1)//2,(4*t*s-s*s+3)//4) for t,s in enumerate(z,1)])
                new=max((sum(z)+1)//2,max((4*sum(min(s,v) for v in z)-s*s+3)//4 for s in range(n+1)))
                return old,new
            cache=[bounds([max(0,j-w) for w in weak]) for j in range(rem.bit_count()+1)]
            for S in submasks(rem):
                J=H|S;L=H
                for t in tris:
                    if J&t==t:L&=~t
                dead=h-L.bit_count()
                o,b=cache[S.bit_count()]
                oa,ba=bounds([(S&t).bit_count() for t in strong])
                assert o<=b<=ba<=dead and oa<=ba,(n,H,S,o,b,oa,ba,dead)
                states+=1;checks+=2
                gains+=b>o;actualgains+=ba>oa
                if b-o>maxgain:maxgain=b-o;example=(n,H,S,o,b,dead)
        print(n,graphs,states,checks,gains,actualgains,maxgain,example,flush=True)

def submasks(m):
    s=m
    while True:
        yield s
        if s==0:return
        s=(s-1)&m
if __name__=='__main__':run()
