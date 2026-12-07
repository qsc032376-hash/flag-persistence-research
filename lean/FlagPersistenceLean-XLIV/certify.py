from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path
R=10**10; OUT=10**15; B0=F('0.0437272'); BHI=F('0.0437272942214411')

def model(n,edges):
    E=sorted(tuple(sorted(e)) for e in edges);M=[(i,j) for i in range(n) for j in range(i,n) if (i,j) not in E];ix={e:i for i,e in enumerate(M)};ey={e:i+len(M) for i,e in enumerate(E)};rows=[];rhs=[]
    for i in range(n):
      for j in range(i,n):
       for k in range(j,n):
        P=[(i,j),(i,k),(j,k)];old=[e for e in P if e in ey];new=[e for e in P if e in ix]
        if len(old)==2:
            for e in sorted(set(old)):
                r=[0]*(len(M)+len(E));r[ix[new[0]]]=1;r[ey[e]]=-1;rows.append(r);rhs.append(0)
        if len(old)==1:
            r=[0]*(len(M)+len(E))
            for f in new:r[ix[f]]+=1
            r[ey[old[0]]]-=1;rows.append(r);rhs.append(1)
    return E,M,rows,rhs

def data(parts,E,M):
    n=len(parts);adj=[{j for j in range(n) if tuple(sorted((i,j))) in E} for i in range(n)]
    e=[parts[i]*parts[j] for i,j in E];w=[parts[i]*parts[j] if i!=j else parts[i]**2/2 for i,j in M]
    cd=[sum(parts[z] for z in adj[i]&adj[j]) for i,j in M];gs=sorted({g for g in cd if g>0});ws=[sum(v for v,c in zip(w,cd) if c<g) for g in gs]
    req=[sum(1<<E.index(f) for f in {tuple(sorted((k,z))) for z in adj[i]&adj[j] for k in (i,j)}) for i,j in M];pts={}
    for mask in range(1<<len(E)):
        q=sum(v for i,v in enumerate(e) if mask>>i&1);u=sum(v for v,r in zip(w,req) if mask&r==r);pts[q]=max(pts.get(q,0),u)
    hull=[]
    for q,u in sorted(pts.items()):
        while len(hull)>=2 and (hull[-1][1]-hull[-2][1])*(q-hull[-1][0])<=(u-hull[-1][1])*(hull[-1][0]-hull[-2][0]):hull.pop()
        hull.append((q,u))
    dual=[]
    for (q,u),(r,v) in zip(hull,hull[1:]):
        l=(v-u)/(r-q)
        if l>0:
            c=u-l*q;assert all(b-l*a<=c for a,b in pts.items());dual.append((l,c))
    return sum(e),w,e,gs,ws,dual

def dual_upper(c,A,b,z):
    assert len(A)==len(b)==len(z) and all(v>=0 for v in z)
    return sum(v*k for v,k in zip(z,b))+sum(max(F(0),c[i]-sum(v*r[i] for v,r in zip(z,A))) for i in range(len(c)))

def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)
def root(x,up):
    z=x*R*R;a=isqrt(floor(z))
    if up and a*a<z:a+=1
    return min(F(1),F(a,R))
def death(u,gs,ws,up):
    z=[root(2*max(F(0),u-w),up) for w in ws];inc=[g-p for g,p in zip(gs,[F(0)]+gs[:-1])]
    def P(s):return sum(d*min(s,v) for d,v in zip(inc,z))
    return max(P(F(1))/2,max(P(s)-s*s/4 for s in [F(0),F(1)]+z+[min(F(1),2*g) for g in gs]))
def t(v):return (v**4-v*v+2*v)/(2*(1+v*v)**2)
def E(v):return v/(1+v*v)**2

def integral(h,gs,ws,dual,upper):
    def live(x):
        u=x-h;d=death(u,gs,ws,not upper);d=max([d]+[(u-c)/l for l,c in dual]);return max(F(0),h-d)
    rnd=ceil if upper else floor;res=rnd(h*h/2*OUT)
    for j in range(5000):
        a=h+(F(1,4)-h)*j/5000;b=h+(F(1,4)-h)*(j+1)/5000
        res+=rnd((b-a)*live(a if upper else b)*OUT)
    for j in range(19000):
        a=1+F(j,1000);b=a+F(1,1000);v=a if upper else b
        res+=rnd((t(b)-t(a))*min(E(v),live(t(v)))*OUT)
    if upper:res+=ceil((F(1,2)-t(F(20)))*E(F(20))*OUT)
    return res

def main():
  for case in json.loads(Path(__file__).with_name('multipliers.json').read_text()):
    p=case['p'];parts=[F(x,sum(p)) for x in p];E0,M,A,b=model(len(p),case['edges']);h,w,e,gs,ws,old=data(parts,E0,M);new=[]
    for item in case['prices']:
        l=F(item['lambda']);z=[F(0)]*len(A)
        for j,v in item['z']:z[j]=F(v)
        val=dual_upper(w+[-l*x for x in e],A,b,z);new.append((l,val))
    L=integral(h,gs,ws,old,False);U=integral(h,gs,ws,old+new,True)
    print(p,'edges',E0,'h',h,'old_lower',L,'new_upper',U,'separation',F(L,OUT)>BHI and F(U,OUT)<B0,flush=True)
    assert F(U,OUT)<B0
    assert F(L,OUT)>BHI
if __name__=='__main__':main()
