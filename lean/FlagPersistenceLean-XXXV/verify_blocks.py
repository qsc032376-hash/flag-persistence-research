from itertools import combinations
from bisect import bisect_left

def rankprefix(pairs,weights):
    out=[0]
    for w in sorted((weights(u,v) for u,v in pairs),reverse=True):out.append(out[-1]+w)
    return out

def lower(n,H,k,cut,C):
    a=len(cut); b=n-a; parts=[int(v not in cut) for v in range(n)]
    d=[[0]*n for _ in range(3)]; h=[0]*3; missing=[[] for _ in range(3)]
    for u,v in combinations(range(n),2):
        typ=parts[u] if parts[u]==parts[v] else 2
        if (u,v) in H:
            h[typ]+=1;d[typ][u]+=1;d[typ][v]+=1
        else:missing[typ].append((u,v))
    def internal_cut(side):
        E=[(u,v) for u,v in H if parts[u]==parts[v]==side]
        return max(sum(((m>>u)^(m>>v))&1 for u,v in E) for m in range(1<<n))
    CA,CB=internal_cut(0),internal_cut(1)
    best=n*n
    for x in range(min(h[0],k)+1):
      for y in range(min(h[1],k-x)+1):
        z=k-x-y
        if z>h[2]:continue
        w=[[min(t,d[i][v]) for v in range(n)] for i,t in enumerate((x,y,z))]
        # each row is target, prefix weights in A,B,X blocks; empty means zero.
        def row(target,types,side):
            vweights=[min(k,sum(w[i][v] for i in types)) for v in range(n)]
            return (target,rankprefix(missing[side],lambda u,v:vweights[u]+vweights[v]),rankprefix(missing[2],lambda u,v:vweights[u if parts[u]!=side else v]))
        ra=[row((a-2)*x+a*max(0,x-CA),(0,),0),row((a-1)*z,(2,),0),row(a*(k+max(0,k-C))-2*x-z,(0,1,2),0)]
        rb=[row((b-2)*y+b*max(0,y-CB),(1,),1),row((b-1)*z,(2,),1),row(b*(k+max(0,k-C))-2*y-z,(0,1,2),1)]
        # internal protected edges and opposite witnesses force cross omissions.
        xa=rankprefix(missing[2],lambda u,v:w[0][u if parts[u]==0 else v])
        xb=rankprefix(missing[2],lambda u,v:w[1][u if parts[u]==1 else v])
        for m in range(len(missing[2])+1):
            if m>=best or xa[m]<b*(x+max(0,x-CA)) or xb[m]<a*(y+max(0,y-CB)):continue
            cost=m
            for rows in (ra,rb):
                need=max(bisect_left(P,max(0,T-X[m])) for T,P,X in rows)
                if need>=len(rows[0][1]):break
                cost+=need
            else:best=min(best,cost)
    assert best<n*n
    return best

def old(n,H,k,C):
    d=[sum(v in e for e in H) for v in range(n)]
    q=next(r for r in range(n+1) if sum(sorted(d,reverse=True)[:r])>=max(k,2*k-C))
    dp={(0,0):0}
    for v in range(n):
        ds=sorted(d[u if w==v else w] for u,w in H if v in (u,w))
        costs=[max(0,q-1)]+[max(0,t-1,q-1) for t in ds]
        nd={}
        for (r,s),cost in dp.items():
            for j,c in enumerate(costs):
                if r+j>2*k or c>n-1-d[v]:continue
                key=(r+j,s+(j>0));nd[key]=min(nd.get(key,10**9),cost+c)
        dp=nd
    h=len(H)
    l=(min(max(cost,(2*n-s)*q-s) for (r,s),cost in dp.items() if r==2*k and s*s>=4*k and s*s*(2*C-h+k)>=8*k*k)+1)//2
    W=rankprefix([e for e in combinations(range(n),2) if e not in H],lambda u,v:min(k,d[u])+min(k,d[v]))
    return max(l,bisect_left(W,(n-2)*k+n*max(0,k-C)))

def test():
    graphs=cases=better=exact=joint=improved_graphs=0;largest=None;largest_total=0
    for n in (3,4,5,6):
      E=list(combinations(range(n),2));N=len(E); allmask=(1<<N)-1
      tris=[sum(1<<E.index(e) for e in combinations(t,2)) for t in combinations(range(n),3)]
      for mask in range(1,1<<N):
        if any(mask&t==t for t in tris):continue
        if n==6 and mask.bit_count()<6:continue
        H={e for i,e in enumerate(E) if mask>>i&1};h=len(H)
        C,cm=max((sum(((c>>u)^(c>>v))&1 for u,v in H),c) for c in range(1,1<<(n-1)))
        cut={v for v in range(n) if cm>>v&1}
        actual=[N+1]*(h+1);m=allmask^mask;s=m
        while True:
            J=mask|s;live=mask
            for t in tris:
                if J&t==t:live&=~t
            k=live.bit_count();actual[k]=min(actual[k],N-J.bit_count())
            if s==0:break
            s=(s-1)&m
        for k in range(h-1,-1,-1):actual[k]=min(actual[k],actual[k+1])
        gain=0
        for k in range(1,h+1):
            new=lower(n,H,k,cut,C); prev=old(n,H,k,C)
            assert new<=actual[k] and prev<=actual[k],(n,H,k,new,prev,actual[k])
            gain+=max(0,new-prev)
            cases+=1;better+=new>prev;exact+=new==actual[k];joint+=max(new,prev)==actual[k]
            if new>prev and (largest is None or new-prev>largest[0]):largest=(new-prev,n,sorted(H),k,new,prev,actual[k])
        graphs+=1; improved_graphs+=gain>0; largest_total=max(largest_total,gain)
      print(n,graphs,cases,better,exact,joint,improved_graphs,largest_total,largest,flush=True)
if __name__=='__main__':test()
