"""Exact rational two-class mass transfers, with fixed fractional paths outside uv."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import csv, ctypes, math
import networkx as nx
P=Path(__file__).parent

def live(H,G):return {e for e in H if not G[e[0]] & G[e[1]]}
def blocks(n,H,O):
    G=[set() for _ in range(n)]
    for i,j in H:G[i].add(j);G[j].add(i)
    out=[]
    for i,j in O:
        before=live(H,G);G[i].add(j);G[j].add(i);after=live(H,G);dead=before-after
        X=tuple(e[0] if e[1]==i else e[1] for e in dead if i in e)
        Y=tuple(e[0] if e[1]==j else e[1] for e in dead if j in e)
        assert len(X)+len(Y)==len(dead)
        out.append((i,j,tuple(after),X,Y))
    return out

def path_coeff(a,b,A,B):
    p=A*a;q=B*b
    if p<=q:
        r=F(p,q) if q else F(0)
        return r/3,F(1,2)-r*r/6
    r=F(q,p)
    return F(1,2)-r*r/6,r/3

def opt_extra(a,b,A,B):
    c,d=path_coeff(a,b,A,B)
    return c*A*a*a*b+d*B*a*b*b

def fixed_paths(bs,w):
    return [path_coeff(w[i],w[j],sum(w[z] for z in X),sum(w[z] for z in Y)) for i,j,L,X,Y in bs]

def score(H,bs,w,paths=None,omit=None):
    h=sum(w[i]*w[j] for i,j in H);res=h*h/2
    for k,(i,j,L,X,Y) in enumerate(bs):
        a,b=w[i],w[j];A=sum(w[z] for z in X);B=sum(w[z] for z in Y)
        res+=a*b*sum(w[s]*w[t] for s,t in L)
        if (i,j)==omit:continue
        if paths is None:res+=opt_extra(a,b,A,B)
        else:
            c,d=paths[k];res+=c*A*a*a*b+d*B*a*b*b
    return res

def coefficients(vals):
    a,b,c,d=vals;d1=b-a;d2=c-2*b+a;d3=d-3*c+3*b-a
    return [a,d1-d2/2+d3/3,d2/2-d3/2,d3/6]
def polyeval(p,x):
    y=0
    for a in p[::-1]:y=y*x+a
    return y

def plus(a,b):return [x+y for x,y in zip(a,b)]
def pieces(p,A,B,M):
    if not (A or B):return [(F(0),M,p)]
    z=F(B*M,A+B);out=[]
    if B:out.append((F(0),z,plus(p,[0,B*M*M/2,-B*M,B/2+F(A*A,6*B)])))
    if A:
        k=F(B*B,6*A)
        out.append((z,M,plus(p,[k*M**3,-3*k*M*M,A*M/2+3*k*M,-A/2-k])))
    return out

def roots(p):
    c,b,a=map(float,p[1:]);a*=3;b*=2
    if abs(a)<1e-12:return [-c/b] if abs(b)>1e-12 else []
    d=b*b-4*a*c
    if d<0:return []
    return [(-b+math.sqrt(d))/(2*a),(-b-math.sqrt(d))/(2*a)]

def transfer(H,bs,w,paths,u,v):
    assert (u,v) not in H
    M=w[u]+w[v]
    def ww(x):
        q=w.copy();q[u]=x;q[v]=M-x;return q
    p=coefficients([score(H,bs,ww(F(x)),paths,(u,v)) for x in range(4)])
    assert polyeval(p,F(4))==score(H,bs,ww(F(4)),paths,(u,v))
    block=next(b for b in bs if b[:2]==(u,v));A=sum(w[z] for z in block[3]);B=sum(w[z] for z in block[4]);pcs=pieces(p,A,B,M)
    old=score(H,bs,w,paths)
    assert old==polyeval(p,w[u])+opt_extra(w[u],w[v],A,B)
    cand={F(0),M,w[u]}
    for lo,hi,q in pcs:
        cand|={lo,hi}
        for x in roots(q):
            if float(lo)<=x<=float(hi):
                a=F(x).limit_denominator(10000)
                if lo<=a<=hi:cand.add(a)
                for k in [math.floor(x*1000),math.ceil(x*1000)]:
                    a=F(k,1000)
                    if lo<=a<=hi:cand.add(a)
    def val(x):return polyeval(p,x)+opt_extra(x,M-x,A,B)
    for x in cand:
        assert val(x)==score(H,bs,ww(x),paths,(u,v))+opt_extra(x,M-x,A,B)
        for lo,hi,q in pcs:
            if lo<=x<=hi:assert val(x)==polyeval(q,x)
    x=max(cand,key=lambda x:(val(x),-abs(x-w[u])))
    return x,val(x)-old,max(val(F(0)),val(M))-old,len(cand),p,A,B

def main():
    lib=ctypes.CDLL(str(P/'exact.so'));lib.order.argtypes=[ctypes.c_int,ctypes.c_uint64,ctypes.POINTER(ctypes.c_int)];lib.order.restype=ctypes.c_int
    graphs=[g for g in nx.graph_atlas_g() if 3<=len(g)<=7 and nx.is_connected(g) and not any(nx.triangles(g).values())]
    graphs += [g for g in (nx.from_graph6_bytes(x.strip()) for x in open(P/'graphs8.g6','rb')) if nx.is_connected(g)]
    rows=[];pairs=[]
    for g in graphs:
        n=len(g);H={tuple(sorted(e)) for e in g.edges()};E=list(combinations(range(n),2));mask=sum(1<<i for i,e in enumerate(E) if e in H);buf=(ctypes.c_int*(len(E)-len(H)))();q=lib.order(n,mask,buf);assert q>=0;O=[E[i] for i in buf];bs=blocks(n,H,O);w=[F(1)]*n;paths=fixed_paths(bs,w);base=score(H,bs,w,paths);label=nx.to_graph6_bytes(g,header=False).decode().strip();vals=[]
        for u,v in E:
            if (u,v) in H or set(g[u])==set(g[v]):continue
            x,d,end,cnt,p,A,B=transfer(H,bs,w,paths,u,v);vals.append((d,end,x,u,v));pairs.append([n,label,u,v,str(x),str(d),str(end),cnt,str(A),str(B)])
        if vals:
            d,end,x,u,v=max(vals);rows.append([n,label,q,str(base),len(vals),str(d),str(max(t[1] for t in vals)),u,v,str(x),sum(t[0]>0 and t[1]<=0 for t in vals)])
    for name,data,header in [('transfers.csv',pairs,['n','g6','u','v','mass_u','gain','endpoint_gain','rational_candidates','A','B']),('graphs.csv',rows,['n','g6','finite_Q','block_lift','pairs','best_gain','best_endpoint_gain','u','v','mass_u','interior_only_pairs'])]:
        with open(P/name,'w') as f:writer=csv.writer(f);writer.writerow(header);writer.writerows(data)
    print('graphs',len(rows),'pairs',len(pairs),'rational candidates',sum(x[7] for x in pairs))
    print('strict gain graphs',sum(F(x[5])>0 for x in rows),'strict endpoint graphs',sum(F(x[6])>0 for x in rows),'interior-only pairs',sum(x[-1] for x in rows))
    print('no strict gain',[(x[0],x[1],x[5]) for x in rows if F(x[5])<=0]);print('no endpoint gain',[(x[0],x[1],x[5]) for x in rows if F(x[6])<=0]);print('examples interior only',[x for x in pairs if F(x[5])>0 and F(x[6])<=0][:10])
if __name__=='__main__':main()
