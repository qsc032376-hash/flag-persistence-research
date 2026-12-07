import numpy as np
from itertools import combinations

def template(parts):
    s=len(parts); E=[(i,(i+1)%s) for i in range(s)]; E=[tuple(sorted(e)) for e in E]; adj=[{j for j in range(s) if tuple(sorted((i,j))) in E and i!=j} for i in range(s)]
    weights=[parts[i]*parts[j] for i,j in E]; types=[]
    for i in range(s):
        for j in range(i,s):
            if (i,j) in E:continue
            common=adj[i]&adj[j];req={tuple(sorted((k,z))) for z in common for k in (i,j)}
            types.append((parts[i]*parts[j] if i!=j else parts[i]**2/2, sum(parts[z] for z in common),sum(1<<E.index(e) for e in req)))
    return weights,types

def composition(n,k):
    if k==1:yield (n,);return
    for i in range(1,n-k+2):
        for rest in composition(n-i,k-1):yield (i,)+rest

def hull(weights,types):
    points={}
    for mask in range(1<<len(weights)):
        q=sum(w for i,w in enumerate(weights) if mask>>i&1);j=sum(w for w,c,req in types if req&mask==req)
        points[q]=max(points.get(q,0),j)
    H=[]
    for q,j in sorted(points.items()):
        while len(H)>=2 and (H[-1][1]-H[-2][1])*(q-H[-1][0]) <= (j-H[-1][1])*(H[-1][0]-H[-2][0]):H.pop()
        H.append((q,j))
    return H

if __name__=='__main__':
    V=np.linspace(1,30,1400);xt=(V**4-V**2+2*V)/(2*(1+V**2)**2);et=V/(1+V**2)**2
    best=[];cnt=0
    for p in composition(20,5):
        if p!=min(tuple(p[i:]+p[:i]) for i in range(5)):continue
        weights,types=template(np.array(p,dtype=float)/20);h=sum(weights)
        if h<.19:continue
        gs=sorted({round(c,10) for w,c,r in types if c>0});ws=[sum(w for w,c,r in types if c<g-1e-8) for g in gs]
        x=np.r_[np.linspace(h,.25,300,endpoint=False),xt];u=x-h;env=np.r_[np.ones(300)*h,et]
        z=np.sqrt(2*np.maximum(0,u[:,None]-np.array(ws)))
        inc=np.diff([0]+gs);candidates=np.concatenate([z,np.broadcast_to(np.array([0,1]+[2*g for g in gs]),(len(u),len(gs)+2))],axis=1)
        death=np.maximum(z@inc/2,np.max(np.minimum(candidates[:,:,None],z[:,None,:])@inc-candidates**2/4,axis=1))
        H=hull(weights,types);q=np.array([q for q,j in H]);j=np.array([j for q,j in H]);d2=np.interp(u,j,q)
        old=h*h/2+np.trapz(np.minimum(env,np.maximum(0,h-death)),x);new=h*h/2+np.trapz(np.minimum(env,np.maximum(0,h-np.maximum(death,d2))),x)
        cnt+=1
        if old>.04374 and new<.04371:best.append((new,old,p,h,H))
    print('scanned',cnt,'separations',len(best));print(*sorted(best)[:10],sep='\n')
