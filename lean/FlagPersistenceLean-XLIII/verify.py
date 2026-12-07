from itertools import combinations
from fractions import Fraction as F
import networkx as nx

def subs(m):
    s=m
    while True:
        yield s
        if s==0:return
        s=(s-1)&m

def flow_value(req,h,lam):
    # integer-scaled maximum closure
    a,b=lam.numerator,lam.denominator;inf=len(req)*b+h*a+1
    G=nx.DiGraph();G.add_nodes_from(['s','t'])
    for i,r in enumerate(req):
        G.add_edge('s',('p',i),capacity=b)
        for j in range(h):
            if r>>j&1:G.add_edge(('p',i),('e',j),capacity=inf)
    for j in range(h):G.add_edge(('e',j),'t',capacity=a)
    cut=nx.minimum_cut_value(G,'s','t');return F(len(req)*b-cut,b)

def test():
    graphs=states=gains=flows=0;maxgain=0;example=None
    for n in (3,4,5,6):
        E=list(combinations(range(n),2));N=len(E);full=(1<<N)-1;ix={e:i for i,e in enumerate(E)}
        tris=[sum(1<<ix[e] for e in combinations(T,2)) for T in combinations(range(n),3)]
        for H in range(1,1<<N):
            h=H.bit_count()
            if (n==6 and h<6) or any(H&t==t for t in tris):continue
            graphs+=1;hs=[i for i in range(N) if H>>i&1];ms=[i for i in range(N) if not H>>i&1];hid={e:i for i,e in enumerate(hs)}
            req=[];cd=[]
            for i in ms:
                edges={j for t in tris if t>>i&1 and (t&H).bit_count()==2 for j in hs if t>>j&1}
                req.append(sum(1<<hid[j] for j in edges));cd.append(len(edges)//2)
            caps=[0]*(h+1)
            for P in range(1<<h):
                q=P.bit_count();j=sum(r&P==r for r in req);caps[q]=max(caps[q],j)
            hull=[]
            for q,j in enumerate(caps):
                while len(hull)>=2 and (hull[-1][1]-hull[-2][1])*(q-hull[-1][0]) <= (j-hull[-1][1])*(hull[-1][0]-hull[-2][0]):hull.pop()
                hull.append((q,j))
            dual=[]
            for (q,j),(r,k) in zip(hull,hull[1:]):
                lam=F(k-j,r-q)
                if lam>0:
                    c=j-lam*q;assert all(u-lam*v<=c for v,u in enumerate(caps));dual.append((lam,c))
            if n<=4 or graphs%31==0:
                for lam in [F(1,2),F(1),F(2),F(3)]+[l for l,c in dual]:
                    assert flow_value(req,h,lam)==max(j-lam*q for q,j in enumerate(caps));flows+=1
            size=[next(s for s in range(n+1) if s*(s-1)//2>=r) for r in range(N+1)]
            weak=[sum(c<t for c in cd) for t in range(1,n-1)]
            lower=[]
            for j in range(len(ms)+1):
                z=[size[max(0,j-w)] for w in weak]
                old=max((sum(z)+1)//2,max((4*sum(min(s,v) for v in z)-s*s+3)//4 for s in range(n+1)))
                b=max([0]+[-((c-j)//l) for l,c in dual]);lower.append((old,b))
            for S in subs(full^H):
                J=H|S;P=0
                for t in tris:
                    if J&t==t:P|=t&H
                q=P.bit_count();j=S.bit_count();a,b=lower[j]
                mask=sum(1<<hid[i] for i in hs if P>>i&1)
                assert j<=caps[q] and all(req[k]&mask==req[k] for k,i in enumerate(ms) if S>>i&1)
                assert max(a,b)<=q,(n,H,S,a,b,q)
                states+=1;gains+=b>a
                if b-a>maxgain:maxgain=b-a;example=(n,H,S,a,b,q)
        print(n,graphs,states,gains,flows,maxgain,example,flush=True)
if __name__=='__main__':test()
