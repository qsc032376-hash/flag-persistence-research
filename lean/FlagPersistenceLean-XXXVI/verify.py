from itertools import combinations

def test():
    graphs=states=checks=0
    for n in (3,4,5):
        E=list(combinations(range(n),2));N=len(E);full=(1<<N)-1
        tri=[sum(1<<E.index(e) for e in combinations(T,2)) for T in combinations(range(n),3)]
        for H in range(1,1<<N):
            if any(H&t==t for t in tri):continue
            graphs+=1; cuts=[]
            for A in range(1,1<<(n-1)):
                a=A.bit_count();b=n-a; ma=mb=mx=0
                for i,(u,v) in enumerate(E):
                    z=(A>>u&1)+(A>>v&1)
                    if z==2:ma|=1<<i
                    elif z==0:mb|=1<<i
                    else:mx|=1<<i
                cuts.append((A,a,b,ma,mb,mx))
            rem=full^H;s=rem
            while True:
                J=H|s;live=H
                for t in tri:
                    if J&t==t:live&=~t
                states+=1
                for A,a,b,ma,mb,mx in cuts:
                    Mx=(mx&~J).bit_count(); MA=(ma&~J).bit_count();MB=(mb&~J).bit_count(); k=(live&mx).bit_count()
                    if k==0:continue
                    deg=[sum(bool(J>>i&1) and v in e and (((A>>e[0])^(A>>e[1]))&1)==0 for i,e in enumerate(E)) for v in range(n)]
                    for t in range(1,min(a,b)+1):
                        u=sum(deg[v]<=t for v in range(n) if A>>v&1);v=sum(deg[w]<=t for w in range(n) if not A>>w&1)
                        assert t*k<=t*u*v+(n-2*t)*Mx
                        assert 2*MA>=max(0,(a-1-t)*u) and MA>=max(0,(a-1-t)*u-u*(u-1)//2)
                        assert 2*MB>=max(0,(b-1-t)*v) and MB>=max(0,(b-1-t)*v-v*(v-1)//2)
                        checks+=1
                if s==0:break
                s=(s-1)&rem
        print(n,graphs,states,checks,flush=True)
if __name__=='__main__':test()
