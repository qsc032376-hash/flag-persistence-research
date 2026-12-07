from fractions import Fraction as F
from pathlib import Path
import sys, json
sys.path.insert(0,str(Path(__file__).with_name('prior')))
from joint import model,branch,t

def lifted(a,x,y,D,L,k,enhanced):
    r,s=a-x,1-a-y
    B=branch(model(a,x,y,D,L),k,k,True)
    base,m,forms,rows,rhs=B
    A=[list(v)+[F(0),F(0)] for v in rows];b=list(rhs)
    def add(v,rhs=0):A.append(list(map(F,v)));b.append(F(rhs))
    for i in range(4):add([int(j%4==i) for j in range(8)]+[0,0],m[i])
    add([0,-x/y,0,0,r/y,0,0,0,-1,0])
    add([-r/y,-x/y,0,-x/y,r/y,x/y,0,0,-1,0])
    add([-r/y,-x/y,-r/y,-x/y,r/y,x/y,0,x/y,-1,0])
    add([0,0,-y/x,0,s/x,0,0,0,0,-1])
    add([-s/x,0,-y/x,-y/x,s/x,0,y/x,0,0,-1])
    add([-s/x,-s/x,-y/x,-y/x,s/x,0,y/x,y/x,0,-1])
    HA,HB=r*x,s*y
    caps=[*m,*m,HA,HB]
    add([0]*8+[1,0],HA);add([0]*8+[0,1],HB)
    if enhanced:
        livehi=[m[0],min(m[1],D),min(m[2],D),min(m[3],D)]
        livelo=[max(F(0),L-2*D),F(0),F(0),F(0)]
        MA=[[x*x,HA],[HA,r*r*t(k[0])**2]];MB=[[y*y,HB],[HB,s*s*t(k[1])**2]]
        for i in range(2):
          for j in range(2):
           for v in range(2):
            for w in range(2):
             f,g=i+2*j,v+2*w;h,o=i+2*w,v+2*j
             if f>g or (i==v and j==w):continue
             if i!=v and j!=w: choices=[(HB,F(0)),(F(0),HA)]
             elif i!=v:choices=[(MB[j][w],F(0))]
             elif j!=w:choices=[(F(0),MA[i][v])]
             else:continue
             for cf,cg,constant in [(livehi[g],livehi[f],-livehi[f]*livehi[g]),(livelo[g],livelo[f],-livelo[f]*livelo[g]),(F(0),livelo[f],F(0)),(livelo[g],F(0),F(0))]:
              if cf==0 and cg==0:continue
              for ca,cb in choices:
               row=[F(0)]*10;row[f+4]+=cf;row[g+4]+=cg;row[h]-=D/4;row[o]-=D/4;row[8]-=ca;row[9]-=cb
               add(row,-constant)
    c=[F(-1)]*4+[F(0)]*4+[F(-1)]*2
    return base,A,b,c,caps

def propose(B):
    import numpy as np
    from scipy.optimize import linprog
    base,A,b,c,caps=B
    return linprog(-np.array(c,float),A_ub=np.array(A,float),b_ub=np.array(b,float),bounds=(0,None),method='highs')
def bound(B,z):
    base,A,b,c,caps=B
    assert len(z)==len(A) and min(z)>=0
    return base+sum(q*v for q,v in zip(z,b))+sum(cap*max(0,c[i]-sum(q*row[i] for q,row in zip(z,A))) for i,cap in enumerate(caps))
def primal(B,res):
    base,A,b,c,caps=B
    v=[F(float(x)).limit_denominator(10**9) for x in res.x]
    if min(v)<0 or any(sum(q*u for q,u in zip(row,v))>b0 for row,b0 in zip(A,b)):return None
    return base+sum(q*u for q,u in zip(c,v)),v
def run():
    import random
    rng=random.Random(20261207);ok=0;gains=0;best=None
    for j in range(700):
        a=F(rng.randint(43,57),100);x=F(rng.randint(10,int(a*100)-2),100);y=F(rng.randint(5,min(int((1-a)*100)-2,int(x*100))),100);D=F(rng.randint(4,30),1000);L=F(rng.randint(10,70),1000);k=(F(rng.randint(5,90),100),F(rng.randint(5,90),100))
        if x*y<L-2*D:continue
        pars=(a,x,y,D,L,k);old=lifted(*pars,False);new=lifted(*pars,True);p=propose(old);q=propose(new)
        if not p.success or not q.success:continue
        w=primal(old,p)
        if w is None:continue
        ok+=1;z=[F(max(0,round(-x*10**8)),10**8) for x in q.ineqlin.marginals];hi=bound(new,z);lo,v=w
        if lo>hi:
            gains+=1
            if best is None or lo-hi>best[0]:
                best=(lo-hi,pars,lo,hi,v,z);print('best',float(lo-hi),pars,float(lo),float(hi),flush=True)
    print('feasible exact',ok,'strict',gains,flush=True)
    if best:
        gap,pars,lo,hi,v,z=best;a,x,y,D,L,k=pars
        d=dict(params=list(map(str,[a,x,y,D,L,*k])),old=str(lo),new=str(hi),oldvec=list(map(str,v)),dual=list(map(str,z)))
        Path(__file__).with_name('separation.json').write_text(json.dumps(d,indent=2)+'\n')
if __name__=='__main__':run()
