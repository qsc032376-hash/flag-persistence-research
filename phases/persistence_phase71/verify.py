from fractions import Fraction as F
from math import comb,prod
from itertools import product,combinations
import csv,random,subprocess,collections
from pathlib import Path
HERE=Path(__file__).resolve().parent
rng=random.Random(71082)
threshold=F(437272,10**7)

def canonical(w):
    return min([w[i:]+w[:i] for i in range(5)]+[w[::-1][i:]+w[::-1][:i] for i in range(5)])
def reps(D, fine=False):
    for cuts in combinations(range(1,D),4):
        w=tuple(b-a for a,b in zip((0,)+cuts,cuts+(D,)))
        if w!=canonical(w) or 2000*sum(w[i]*w[(i+1)%5] for i in range(5))<389*D*D: continue
        if fine and max(w)-min(w)>3: continue
        yield w

def box(w, x,y):
    C=sum((min(x[i],y[i])+1)**2+2*(x[i]+1)*(y[(i+2)%5]+1) for i in range(5))
    L=sum((w[i]-x[i])*(w[(i+1)%5]-y[(i+1)%5]) for i in range(5))
    triples=[(max(0,y[i]-x[i]-1),max(0,x[(i+1)%5]-y[(i+1)%5]-1),max(0,x[(i+3)%5]+y[(i+3)%5]-w[(i+3)%5])) for i in range(5)]
    return C,L,triples

def loss_bound(triples,D2):
    return sum(max(0,p*q-(max(p,q)*D2+2*z-1)//(2*z)) for p,q,z in triples if z and p and q)

def naive(w):
    D=sum(w); h=sum(w[i]*w[(i+1)%5] for i in range(5)); M=D*D-2*h
    best=[0]*(M+1); plain=best[:]
    for x in product(*(range(i) for i in w)):
        for y in product(*(range(i) for i in w)):
            C,L,triples=box(w,x,y)
            for j in range(1,C+1):
                plain[j]=max(plain[j],L)
                best[j]=max(best[j],L-loss_bound(triples,C-j+1))
    return h*h+sum(best),h*h+sum(plain)

cases=[(1,1,1,1,1),(2,2,2,2,2),(2,3,2,3,2),(3,2,3,2,3),(3,3,3,3,3),(2,4,2,3,2)]
for _ in range(25): cases.append(tuple(rng.randrange(1,4) for _ in range(5)))
out=subprocess.check_output([str(HERE/'continuum_deficit')],input=''.join(' '.join(map(str,w))+'\n' for w in cases),text=True)
for w,r in zip(cases,csv.DictReader(out.splitlines())):
    n,p=naive(w)
    assert n==int(r['numerator']) and abs(p/int(r['denominator'])-float(r['plain_upper']))<1e-11,(w,n,r)
print('Independent exhaustive box/time envelope checks:',len(cases))

# Check continuum grid inequalities on actual graph states using exact integer scaling.
real=0
for _ in range(130):
    w=tuple(rng.randrange(1,4) for _ in range(5)); scale=rng.choice([1,2,3]); sizes=[i*scale for i in w]
    labels=[i for i,s in enumerate(sizes) for _ in range(s)]; n=len(labels)
    H=[]; S=[]; adj=[0]*n; X=[set() for _ in range(5)]; Y=[set() for _ in range(5)]
    for u,v in combinations(range(n),2):
        if (labels[u]-labels[v])%5 in (1,4):
            H.append((u,v));adj[u]|=1<<v;adj[v]|=1<<u
        else:S.append((u,v))
    rng.shuffle(S)
    for j,(u,v) in enumerate(S,1):
        a,b=labels[u],labels[v]; adj[u]|=1<<v;adj[v]|=1<<u
        if a==b:
            X[a].update((u,v));Y[a].update((u,v))
        elif (b-a)%5==2:X[a].add(u);Y[b].add(v)
        else:X[b].add(v);Y[a].add(u)
        x=[min(w[i]-1,len(X[i])//scale) for i in range(5)]
        y=[min(w[i]-1,len(Y[i])//scale) for i in range(5)]
        C,L,triples=box(w,x,y); binj=(2*j+scale*scale-1)//(scale*scale)
        assert C>=binj
        actual=sum(not(adj[u]&adj[v]) for u,v in H)
        assert actual<=(L-loss_bound(triples,C-binj+1))*scale*scale,(w,j,actual,L,triples)
        real+=1
print('Actual graph state inequalities:',real)

def k(j):
    if j==0:return 0
    x=2
    while comb(x,2)<j:x+=1
    return x

def g(n):
    f=[F(i*(n-i-1)) for i in range(1,n)]
    if not f:return f,0
    l=max(1,3*n//4-1)
    return [sum(f[:l],F(0))/l]*l+f[l:],l

def opt(p,q):
    a,b=comb(p,2),comb(q,2); D=[[0]*(b+1) for _ in range(a+1)]
    for i in range(a+1):
        for j in range(b+1):
            if i or j:D[i][j]=(p-k(i))*(q-k(j))+max(D[i-1][j] if i else -1,D[i][j-1] if j else -1)
    return D[-1][-1]

def clique_edges(n):return [(i,j) for j in range(1,n) for i in range(j)]
rigid=0; nontrivial=0
for case in range(360):
    p=rng.randrange(4,19);q=rng.randrange(p+1,25); n=p+q
    A=clique_edges(p);B=clique_edges(q);gp,lp=g(p);gq,lq=g(q)
    if case%3==0:
        # exact sorted smoothed block order, expanded to edges
        bl=sorted([(gp[i-1],0,i) for i in range(1,p)]+[(gq[j-1],1,j) for j in range(1,q)],key=lambda z:(-z[0],z[1],z[2])); order=[]
        for _,side,i in bl:order.extend([side]*i)
    else:
        order=[0]*len(A)+[1]*len(B);rng.shuffle(order)
        if case%3==1:rng.shuffle(A);rng.shuffle(B)
    seq=[A,B]; pos=[0,0]; touched=[set(),set()]; blockstarts=[[],[]]; orig=can=0; snapshots={0:(0,0)}
    for idx,s in enumerate(order):
        i=pos[s];e=seq[s][i];pos[s]+=1;touched[s].update(e)
        if k(i+1)>k(i):blockstarts[s].append(idx)
        orig+=(p-len(touched[0]))*(q-len(touched[1]));can+=(p-k(pos[0]))*(q-k(pos[1]))
        if s==1:snapshots[pos[1]]=(len(touched[0]),max(0,k(pos[0])-1))
    delta=opt(p,q)-orig; assert delta>=0 and can>=orig
    I=sum(max(F(0),gb-ga) if a<b else max(F(0),ga-gb) for a,ga in zip(blockstarts[0],gp) for b,gb in zip(blockstarts[1],gq))
    E=comb(p,3)+comb(q,3)
    assert I<=delta+E
    j2=max(1,q*q//8); j1=max(0,q*q//32); X=snapshots[j1][0]; ia=snapshots[j2][1]; kb=k(j2); rq=max(0,lq-max(0,kb-1)); gamma=gq[0]-max(gp)
    if gamma>0 and rq>0:
        assert ia*gamma*rq<=delta+E
        assert max(0,X-ia-1)*(j2-j1)*(q-kb)<=delta
        nontrivial+=1
    rigid+=1
print('Bipartite rigidity tests:',rigid,'positive-gap checkpoints:',nontrivial)

# Rational bracketing for alpha, assuming the uniqueness theorem/formula of Phase V.
def d_bounds(r,K=20):
    v=F(1,6)+r/2-r*r
    for j in range(1,K+1):
        a=F(comb(2*j,j),4**j*(2*j-1)); integral=F(0)
        for i in range(j+1):
            integral+=(-1)**i*comb(j,i)*((1-F(1,2)**(2*i+2))/F(2*i+2)+(1-F(1,2)**(2*i+3))/F(2*i+3))
        c=a*integral/8
        v+=c*r**(2*j+2)*((2*j+3)+(2*j-1)*r)
    z=F(3,4)*r*r; m=K+1
    tail=z**m*((4*m+2)/(1-z)+4*z/(1-z)**2)/8
    return v,v+tail
lo=d_bounds(F(54,71));hi=d_bounds(F(433,567));assert lo[0]>0 and hi[1]<0
print('Alpha rational bracket: 0.432 < alpha < 0.433; D signs:',tuple(map(float,lo)),tuple(map(float,hi)))

# All delivered sweep weights, exact scores, interval radii. Radius lambda is a rational in millionths.
rows=[]
for fname,expected in [('sweep.csv',list(reps(25))+list(reps(30))),('fine.csv',list(reps(35,True)))]:
    z=list(csv.DictReader(open(HERE/fname)));assert [tuple(int(r[k]) for k in 'abcde') for r in z]==expected
    rows+=z
regions={};count=collections.Counter(); states=collections.Counter()
for r in rows:
    D=int(r['D']); w=tuple(int(r[k]) for k in 'abcde'); N=int(r['numerator']);den=int(r['denominator']);U=F(N,den)
    assert sum(w)==D and den==2*D**4 and int(r['states'])==prod(w)**2
    states[D]+=int(r['states']);count[D,'tested']+=1
    if U>=threshold:continue
    count[D,'pass']+=1
    plain_scaled=F(r['plain_upper'])*den
    plain_num=round(plain_scaled)
    assert abs(plain_scaled-plain_num)<F(1,1000)
    if F(plain_num,den)>=threshold:count[D,'same_mesh_new']+=1
    lo=10**6;hi=2*10**6
    while hi-lo>1:
        m=(lo+hi)//2
        if F(m,10**6)**4*U<threshold:lo=m
        else:hi=m
    assert lo>=10**6 and F(lo,10**6)**4*U<threshold
    key=tuple(F(x,D) for x in w)
    rec=[*w,D,N,den,lo,10**6,str(float(F(lo,10**6)**4*U))]
    if key not in regions or lo>regions[key][8]:regions[key]=rec
with open(HERE/'regions.csv','w',newline='') as f:
    wr=csv.writer(f);wr.writerow(['a','b','c','d','e','D','upper_num','upper_den','lambda_num','lambda_den','region_upper']);wr.writerows(regions.values())
# Recheck actual stored radii (dedup only affects strength, not validity).
for r in csv.DictReader(open(HERE/'regions.csv')):
    assert F(int(r['lambda_num']),int(r['lambda_den']))**4*F(int(r['upper_num']),int(r['upper_den']))<threshold
print('Sweep counts:',dict(count),'box visits:',dict(states),'unique certified centers:',len(regions))
