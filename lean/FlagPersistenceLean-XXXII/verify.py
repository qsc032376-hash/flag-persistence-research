"""Independent exact finite checks of the XXXII block-omission inequalities."""
from itertools import combinations

def ceildiv(a,b): return -(-a//b)

def test():
    graphs=states=checks=0
    for n in (3,4,5):
        E=list(combinations(range(n),2)); N=len(E); allmask=(1<<N)-1
        triangles=[sum(1<<E.index(e) for e in combinations(T,2)) for T in combinations(range(n),3)]
        for H in range(1,1<<N):
            if any(H&t==t for t in triangles): continue
            graphs+=1
            cuts=[]
            for A in range(1,(1<<n)-1):
                P=A.bit_count(); B=n-P
                am=bm=cm=0
                for i,(u,v) in enumerate(E):
                    z=(A>>u&1)+(A>>v&1)
                    if z==2: am|=1<<i
                    elif z==0: bm|=1<<i
                    else: cm|=1<<i
                if H&am: continue
                D=P*B-(H&cm).bit_count(); I=(H&bm).bit_count()
                assert P*I<=B*D
                deg=[sum(bool(H>>i&1) and v in e for i,e in enumerate(E)) for v in range(n)]
                a=min(deg[v] for v in range(n) if A>>v&1)
                cuts.append((A,P,B,am,bm,cm,D,a))
            missing=allmask^H; T=missing
            while True:
                J=H|T; live=H
                for tri in triangles:
                    if J&tri==tri: live&=~tri
                states+=1
                for A,P,B,am,bm,cm,D,a in cuts:
                    S=live&cm
                    if not S: continue
                    MA=(am&~J).bit_count(); MB=(bm&~J).bit_count()
                    # n<=4: every subset. n=5: one nested subset per cardinality.
                    W=S
                    while W:
                        k=W.bit_count(); sup=0
                        for i,(u,v) in enumerate(E):
                            if W>>i&1: sup|=1<<(v if A>>u&1 else u)
                        s=sup.bit_count(); r=ceildiv(k,s)
                        V=(P-1)*k-P*D
                        lowA=max(0,ceildiv(V,2*s),ceildiv(V,s)-r*(r-1)//2)
                        z=(a-1)*s
                        lowB=max(0,ceildiv(z,2),z-s*(s-1)//2)
                        assert MA>=lowA and MB>=lowB,(n,H,J,A,W,MA,MB,lowA,lowB)
                        checks+=1
                        W=(W-1)&S if n<=4 else W&(W-1)
                if not T: break
                T=(T-1)&missing
        print(n,graphs,states,checks,flush=True)
if __name__=='__main__': test()
