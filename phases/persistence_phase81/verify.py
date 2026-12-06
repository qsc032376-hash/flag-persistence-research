from fractions import Fraction as F
from itertools import product,combinations
from random import Random
import csv,math
rng=Random(81)
T=10000; S=10**8; C=10000
ceil=lambda a,b:-(-a//b)
# Independent graph test using exact activation counts, including union and polynomial bound.
count=0
for _ in range(180):
    w=[rng.randint(1,7) for i in range(5)]; labels=[i for i,v in enumerate(w) for j in range(v)]
    n=len(labels); old={(u,v) for u,v in combinations(range(n),2) if (labels[u]-labels[v])%5 in (1,4)}
    missing=list(set(combinations(range(n),2))-old);rng.shuffle(missing)
    G=set(old);x=[set() for i in range(5)];y=[set() for i in range(5)];adj=[set() for i in range(n)]
    for u,v in G:adj[u].add(v);adj[v].add(u)
    for j,(u,v) in enumerate(missing):
        i,k=labels[u],labels[v];adj[u].add(v);adj[v].add(u)
        if i==k:x[i].update((u,v));y[i].update((u,v))
        elif (k-i)%5==2:x[i].add(u);y[k].add(v)
        else:x[k].add(v);y[i].add(u)
        D=[0]*5
        for a,b in old:
            if adj[a]&adj[b]:
                l,m=labels[a],labels[b];D[l if (m-l)%5==1 else m]+=1
        Gnorm=[]
        for i in range(5):
            cap=w[i]*w[(i+1)%5];A=len(x[i])*w[(i+1)%5];B=len(y[(i+1)%5])*w[i]
            assert A+B-F(A*B,cap)<=D[i]
            g=D[i]+F(21,10)*max(0,D[i]-F(4,5)*cap)
            assert A*A+B*B<=g*g
            Gnorm.append(g)
        cap=sum(max(F(1,w[i]**2),F(1,2*w[i-1]*w[(i+1)%5]))*Gnorm[i-1]*Gnorm[i] for i in range(5))
        assert j+1<=cap
        count+=1
print('Actual graph states checked:',count)
# Reconstruct old envelope exactly, and use an independent exact piecewise maximizer.
E=[];u=1000;v=1000
for j in range(2500,5000):
    while True:
        z=u+1
        if (z**4-z*z*v*v+2*z*v**3)*T>j*2*(z*z+v*v)**2:break
        u+=1
    E.append(ceil(S*u*v**3,(u*u+v*v)**2))
inv=[2500]*2501
for j,v in enumerate(E):
    for y in range(min(2500,v//(S//T))+1):inv[y]=j+2501

def opt(L,caps,k,ts=None):
    best=0
    def g(i,x):return x if ts is None else 10*x+21*max(0,x-ts[i])
    for i in range(5):
        j=(i+1)%5
        for bits in product((0,1),repeat=3):
            d=[0]*5
            for l,bit in zip([l for l in range(5) if l not in (i,j)],bits):d[l]=caps[l]*bit
            r=L-sum(d);lo=max(0,r-caps[j]);hi=min(caps[i],r)
            if lo>hi:continue
            def f(x):
                d[i]=x;d[j]=r-x
                return sum(k[l]*g(l,d[l])*g(l-1,d[l-1]) for l in range(5))
            # Explicit piece cuts; reconstruct polynomial by values at 0, 1/2, 1 in each local interval.
            cuts=[lo,hi] if ts is None else sorted([lo,hi,min(hi,max(lo,ts[i])),min(hi,max(lo,r-ts[j]))])
            for a,b in zip(cuts,cuts[1:]):
                f0=f(a);f1=f(b);fm=f(F(a+b,2));A=2*(f0+f1-2*fm);B=f1-f0-A
                best=max(best,f0,f1)
                if A<0 and 0<B<-2*A:best=max(best,f0-B*B/(4*A))
    return math.ceil(best)
# verify two certificate integrals
for row in csv.DictReader(open('extra.csv')):
    b=[int(row['b'+str(i)]) for i in range(5)];D=50;H=int(row['H']);step=int(row['step'])
    caps=[4*(b[i]+1)*(b[(i+1)%5]+1) for i in range(5)];ts=[16*b[i]*b[(i+1)%5]//5 for i in range(5)]
    kn=[max(ceil(C*D*D,b[i]**2),ceil(C*D*D,2*b[i-1]*b[(i+1)%5])) for i in range(5)]
    k=[ceil(C*D*D*(2*b[i-1]*b[(i+1)%5]+b[i]**2),2*b[i-1]*b[(i+1)%5]*b[i]**2) for i in range(5)]
    score=H*H*(S//T)
    for l in range(0,H,step):
        z=min(H,l+step)
        dur=min(ceil(opt(z,caps,k),C),ceil(opt(z,caps,kn,ts),100*C),(5000-H)*(S//T),max(0,inv[H-z]-H)*(S//T))
        score+=2*(z-l)*dur
    assert score==int(row['upper_num']) and score<87454400000,(score,row)
    print('Independent exact cell integral:',b,score)
new=sum(int(r['weighted_new_at_200']) for r in csv.DictReader(open('fine_union.csv')))
assert F(63145399,80000000)+F(new,200**4)==F(126290821,160000000)
print('Coverage union verified:',F(126290821,160000000))
# Finite witness for the obstruction: compare a core bipartite order to C5 with AD missing.
def score(order,old,extra=()):
    adj=[set() for _ in range(1+max(v for edge in list(order)+list(extra) for v in edge))]
    for u,v in extra:adj[u].add(v);adj[v].add(u)
    val=0;live=set()
    for u,v in order:
        adj[u].add(v);adj[v].add(u)
        if (u,v) in old:live.add((u,v))
        live={e for e in live if not(adj[e[0]]&adj[e[1]])}
        val+=len(live)
    return val
for _ in range(200):
    a,b,c,d,e=[rng.randint(1,4) for i in range(5)];w=[a,b,c,d,e];parts=[];start=0
    for z in w:parts.append(list(range(start,start+z)));start+=z
    A,Bb,Cc,D,Ee=parts;cross=lambda X,Y:[tuple(sorted((u,v))) for u in X for v in Y]
    old=cross(A,Bb)+cross(Bb,Cc)+cross(Cc,D);AD=cross(A,D);prefix=old+AD
    head=[];cl=[Bb[0]]
    for v in D:head+=cross([v],cl);cl.append(v)
    tail=list(set(combinations(A+Cc,2))|set(combinations(Bb+D,2)));tail=[t for t in tail if t not in head];rng.shuffle(tail)
    extra=cross(A,Ee)+cross(D,Ee)
    k=score(prefix+head+tail,set(prefix));q=score(old+AD+head+tail,set(old),extra)
    m=a*d;assert k-q<=m*(m+1)//2+m*d*(d+1)//2
print('Finite obstruction constructions checked: 200')
