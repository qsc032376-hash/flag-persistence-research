from fractions import Fraction as F
from itertools import combinations
from transfer import blocks,score
from hessian import jets
class IV:
    def __init__(self,a,b=None):self.a=F(a);self.b=F(a if b is None else b);assert self.a<=self.b
    def __add__(self,o):
        o=iv(o);return IV(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return IV(-self.b,-self.a)
    def __sub__(self,o):return self+-iv(o)
    def __rsub__(self,o):return iv(o)+-self
    def __mul__(self,o):
        o=iv(o);v=[a*b for a in (self.a,self.b) for b in (o.a,o.b)];return IV(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=iv(o);assert o.a>0 or o.b<0;return self*IV(1/o.b,1/o.a)
    def __pow__(self,k):
        assert k>=0
        v=IV(1)
        for _ in range(k):v=v*self
        return v
    def union(self,o):return IV(min(self.a,o.a),max(self.b,o.b))
def iv(x):return x if isinstance(x,IV) else IV(x)
def zero(n):return [[IV(0) for _ in range(n)] for _ in range(n)]
def mon(M,w,inds,c):
    for i in set(inds):
        for j in set(inds):
            m=inds.count(i)*(inds.count(j)-(i==j))
            if not m:continue
            q=list(inds);q.remove(i);q.remove(j);v=iv(c)*m
            for k in q:v=v*w[k]
            M[i][j]=M[i][j]+v

def interval_hessian(H,bs,w):
    n=len(w);M=zero(n)
    for e in H:
        for f in H:mon(M,w,e+f,F(1,2))
    for i,j,L,X,Y in bs:
        for s,t in L:mon(M,w,(i,j,s,t),1)
        A=sum((w[z] for z in X),IV(0));B=sum((w[z] for z in Y),IV(0));p=A*w[i];q=B*w[j];opts=[]
        if p.a<=q.b:opts.append((i,j,X,Y,A,B))
        if q.a<=p.b:opts.append((j,i,Y,X,B,A))
        mats=[]
        for u,v,Z,W,A,B in opts:
            N=zero(n);a,b=w[u],w[v]
            if B.b==0:continue # both empty -> zero
            r=A*a/(B*b);c=r/3;d=IV(F(1,2))-r*r/6
            for z in Z:mon(N,w,(u,u,v,z),c)
            for z in W:mon(N,w,(u,v,v,z),d)
            if A.a>0:
                dr=[IV(0) for _ in w];dr[u]=dr[u]+r/a;dr[v]=dr[v]-r/b
                for z in Z:dr[z]=dr[z]+r/A
                for z in W:dr[z]=dr[z]-r/B
                for x in range(n):
                    for y in range(n):N[x][y]=N[x][y]+B*a*b*b*dr[x]*dr[y]/3
            mats.append(N)
        if mats:
            for x in range(n):
                for y in range(n):
                    z=mats[0][x][y]
                    for N in mats[1:]:z=z.union(N[x][y])
                    M[x][y]=M[x][y]+z
    return [[M[i][j]-M[i][-1]-M[-1][j]+M[-1][-1] for j in range(n-1)]for i in range(n-1)]
def ldl(M):
    n=len(M);D=[];L=[[F(int(i==j))for j in range(n)]for i in range(n)]
    for i in range(n):
        d=M[i][i]-sum(L[i][k]**2*D[k] for k in range(i));assert d>0;D.append(d)
        for j in range(i+1,n):L[j][i]=(M[j][i]-sum(L[j][k]*L[i][k]*D[k] for k in range(i)))/d
    return D
# Fixed rational certificate: numerical discovery is not needed to verify it.
n=6;H={(0,1),(0,4),(0,5),(1,2),(2,3),(3,4),(3,5)}
O=[(0,2),(1,3),(1,4),(2,4),(0,3),(1,5),(2,5),(4,5)]
assert H|set(O)==set(combinations(range(n),2)) and not H&set(O)
assert {(0,1),(1,2),(2,3),(3,4),(0,4)}<=H
assert all(not ({(i,j),(i,k),(j,k)}<=H) for i,j,k in combinations(range(n),3))
bs=blocks(n,H,O)
w=[F(x,10**12) for x in [216973297556,44153571221,66059748108,283695064151,125069550740,264048768224]]
assert sum(w)==1
v,g,J,R=jets(H,bs,w);M=[[J[i][j]+R[i][j]for j in range(n)]for i in range(n)];T=[[M[i][j]-M[i][-1]-M[-1][j]+M[-1][-1]for j in range(n-1)]for i in range(n-1)]
rad=F(1,10**6);mu=F(1,200);margin=F(1,100)
D=ldl([[-T[i][j]-margin*(i==j)for j in range(n-1)]for i in range(n-1)])
wi=[IV(x-rad,x+rad)for x in w[:-1]]+[IV(w[-1]-(n-1)*rad,w[-1]+(n-1)*rad)];assert all(x.a>0 for x in wi)
I=interval_hessian(H,bs,wi)
error=max(sum(max(abs(I[i][j].a-T[i][j]),abs(I[i][j].b-T[i][j]))for j in range(n-1))for i in range(n-1));assert error<margin-mu
res=sum(abs(g[i]-g[-1])for i in range(n-1));assert res<mu*rad/2
print('H',sorted(H),'suffix',O);print('center',','.join(map(str,w)));print('value',float(v),'radius',rad,'mu',mu,'LDL pivots decimal',list(map(float,D)));print('error bound decimal',float(error),'gradient l1 decimal',float(res));print('exact checks: margin=1/100, error<1/200, gradient residual<1/400000000; all pass')
