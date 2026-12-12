"""Exact certificates for the second assignment. Run with Python 3.10+."""
from itertools import combinations
from math import comb
from pathlib import Path
from verify import graph6, matrix, unit_smith, bipartite, beta, elementary4, prefix_closed
from fractions import Fraction
from math import isqrt
from random import Random
from functools import cache

def U(m):
    if not m:
        return 0
    return m-next(s for s in range(2, 14) if s*s//4 >= m)+1

def core(n, edges):
    E=set(edges)
    adj=[set() for i in range(n)]
    for a,b in E:
        adj[a].add(b)
        adj[b].add(a)
    dim,cols=matrix(n,edges)
    units,rest=unit_smith(dim,cols)
    assert all(x%2==0 for row in rest for x in row)
    b=dim-units
    costs=sorted((max(0,len(adj[a]&adj[c])-1) for a,c in E),reverse=True)
    t=len(E)
    # Greedy edge-disjoint triangle packing, several deterministic orderings.
    triangles=[{(a,c),(a,d),(c,d)} for a,c,d in combinations(range(n),3)
               if {(a,c),(a,d),(c,d)}<=E]
    pack=0
    for _ in range(2):
        left=triangles[:]
        count=0
        while left:
            tri=min(left,key=lambda x: sum(bool(x&y) for y in left))
            left=[x for x in left if not x&tri]
            count+=1
        pack=max(pack,count)
        triangles.reverse()
    cap=t-pack
    bound=[min(U(min(i,n*n//4,cap)), b+sum(costs[:t-i])) for i in range(t+1)]
    return b,bound,adj

def fields():
    graphs=Path(__file__).with_name('torsion.g6').read_text().splitlines()
    assert len(graphs)==367
    results=[]
    larger=[]
    for code in graphs:
        n,E=graph6(code)
        b,profile,adj=core(n,E)
        need=[min(sum(v in adj[u] for u,v in combinations(S,2))
                  for S in combinations(range(n),j)) for j in range(n+1)]
        extra=13-n
        if extra==2:
            # Any split into c link components has at most C(j-c+1,2) edges.
            @cache
            def gain1(j,r):
                return max([0]+[c-1 for c in range(1,j+1)
                              if need[j]-comb(j-c+1,2)<=r and need[c]<=r])
            def gain2(j,r):
                return max(gain1(j,r),gain1(j-1,r)+1 if j else 0)
        caps=[]
        for i in range(len(E)+9*extra+1):
            best=0
            for j in range(max(0,i-len(E)),min(i,9*extra)+1):
                alpha=max(s for s in range(n+1) if need[s]<=len(E)-i+j)
                gain=max(0,min(j,alpha)-1) if extra==1 else max(
                    gain1(a,len(E)-i+j)+gain2(j-a,len(E)-i+j)
                    for a in range(max(0,j-9),min(9,j)+1))
                best=max(best,profile[i-j]+gain)
            caps.append(min(U(min(i,42)),best))
        for d in range(9*extra+1):
            t=len(E)+d
            a=need.count(0)-1
            end=b+max(0,min(d,a)-1) if extra==1 else b+max(
                gain1(x,0)+gain2(d-x,0)
                for x in range(max(0,d-9),min(9,d)+1))
            larger.append((sum(caps[:t])+(67-t)*end+min(1,end),code,d,end))
        if n==12:
            results.append((sum(profile)+(66-len(E))*b,code,0,b))
            continue
        assert n==11 and b==1
        def link(j,missing):
            return max(0,max(s for s in range(j+1) if need[s]<=missing)-1)
        for d in range(11):  # degree 11 is a cone
            t=len(E)+d
            def layer(i):
                return min(U(min(i,36)),max(profile[i-j]+link(j,len(E)-i+j)
                    for j in range(max(0,i-len(E)),min(i,d)+1)))
            results.append((sum(layer(i) for i in range(t+1))+(66-t)*layer(t),code,d,layer(t)))
    print('12-vertex irreducible / extension ceilings',max(r for r in results if r[1][0]=='K'),max(r for r in results if r[1][0]=='J'))
    assert len(results)==407 and max(results)[0]<bipartite(5,7)==520
    print('All 407 cases below 520. Largest ceilings:',sorted(results,reverse=True)[:4])
    assert len(larger)==3706 and max(larger)[0]<bipartite(6,7)==756
    print('13-vertex extensions',len(larger),'largest ceilings',sorted(larger,reverse=True)[:6])

def factors(n,k):
    q,r=divmod(n,k)
    rho=Fraction(elementary4([q+1]*r+[q]*(k-r)),comb(n,4))
    lam=Fraction(comb(n-k+2,2),comb(n-2,2))
    return lam,rho

def transfer():
    for n in (12,50,100,1000,10000,1000000):
        N=comb(n,2)
        k=max(4,isqrt(3*n))
        lam,rho=factors(n,k)
        error=(1-lam)*comb(N+1,2)+lam*(N+n*comb(n-1,2))
        error+=max(0,lam/rho-1)*comb(N+1,2)
        print('n,k,upper error floor',n,k,int(error))
    rng=Random(1208)
    trials=0
    for n in range(5,10):
        for k in range(4,n+1):
            lam,rho=factors(n,k)
            for _ in range(5):
                edges=list(combinations(range(n),2))
                rng.shuffle(edges)
                A=[set() for _ in range(n)]
                H=[]; suffix=[]
                for u,v in edges:
                    (suffix if A[u]&A[v] else H).append((u,v))
                    A[u].add(v)
                    A[v].add(u)
                order=H+suffix
                A=[set() for _ in range(n)]
                expected=0
                for i,(u,v) in enumerate(order,1):
                    A[u].add(v)
                    A[v].add(u)
                    d=sum(u in e or v in e for e in order[:i])
                    W=0
                    for a,b in H[:i]:
                        if len({a,b,u,v})<4 or (A[a]&A[b])&{u,v}:
                            continue
                        W+=Fraction(comb(n-4-len(A[a]&A[b]),k-4),comb(n-4,k-4))
                    expected+=W
                    assert beta(n,order[:i],2)<=(1-lam)*i+lam*(d+W)
                # Independent enumeration of all samples and all disjoint successes.
                total=0
                for S in combinations(range(n),k):
                    A=[set() for _ in range(n)]
                    for u,v in order:
                        if u in S and v in S:
                            A[u].add(v)
                            A[v].add(u)
                            total+=sum(b in A[a] and len({u,v,a,b})==4 and
                                       not A[a]&A[b] for a,b in H)
                assert Fraction(total,comb(n-4,k-4))==expected
                trials+=1
    print('Conditioned rank and subset counts passed on',trials,'normal orders')

def restricted(p,q):
    # For positive internal edge counts, maximize isolates by concentrating edges.
    dp=[[0]*q for _ in range(p)]
    for i in range(p):
        for j in range(q):
            if i+j:
                w=(p-i-int(i>0))*(q-j-int(j>0))
                dp[i][j]=max(([dp[i-1][j]+i*w] if i else [])+
                             ([dp[i][j-1]+j*w] if j else []))
    return comb(p*q+1,2)+dp[-1][-1]

def corrections():
    for n in range(4,61):
        values=[]
        for p in range(1,n//2+1):
            q=n-p
            B=bipartite(p,q)
            Q=restricted(p,q)
            R=comb(p*q+1,2)-prefix_closed(p,q)
            assert R<=Q-B<=R+max(comb(p,3),comb(q,3))
            values.append((B,Q,p))
        b=max(v[0] for v in values)
        z=max(v[1] for v in values)
        if n in (11,12,13,20,40,60):
            print('restricted n,B,Q,gap,B splits,Q splits',n,b,z,z-b,
                  [p for x,y,p in values if x==b],[p for x,y,p in values if y==z])

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    fields()
    transfer()
    corrections()
    print('PASS')
