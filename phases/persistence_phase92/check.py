"""Independent real-graph simulation, uniform lift identity, and rounding bound."""
from transfer import *
from random import Random

def finite_lift(n,H,bs,w,paths):
    groups=[];N=0
    for a in w:groups.append(list(range(N,N+a)));N+=a
    HH=[(a,b) for i,j in H for a in groups[i] for b in groups[j]]
    adj=[0]*N
    def insert(a,b):adj[a]|=1<<b;adj[b]|=1<<a
    for a,b in HH:insert(a,b)
    alive=set(HH);q=len(HH)*(len(HH)+1)//2;events=0
    for k,(i,j,L,X,Y) in enumerate(bs):
        a,b=w[i],w[j]; c,d=paths[k]
        if not a*b:continue
        # path slope determined by c,d: if c<=1/3 use t=r*s, then column tail;
        # otherwise d<=1/3 and use reflected path. Detect with integrals, not costs.
        r=3*c if c<=F(1,3) else 3*d
        # Generate the ceil-rounding path by sorting the activation threshold times.
        # First segment x/a and y/b vary along a ray. Tail has the other fixed at one.
        # use thresholds 0,...,a-1 divided by a, and 0,...,b-1 divided by b.
        if c<=F(1,3):
            left=[(F(s,a),0,s) for s in range(a)]
            right=[((F(t,b)/r if r and F(t,b)<r else 1+F(t,b)-r),1,t) for t in range(b)]
            # for r=0, first ray activates left side before any right, except ties handled safely.
        else:
            right=[(F(t,b),1,t) for t in range(b)]
            left=[((F(s,a)/r if r and F(s,a)<r else 1+F(s,a)-r),0,s) for s in range(a)]
        x=y=0
        for t,side,z in sorted(left+right):
            if side==0:es=[(groups[i][x],groups[j][j0]) for j0 in range(y)];x+=1
            else:es=[(groups[i][i0],groups[j][y]) for i0 in range(x)];y+=1
            for u,v in es:
                insert(u,v);alive={e for e in alive if not adj[e[0]]&adj[e[1]]};q+=len(alive);events+=1
    # Base size >=3 and positive weights guarantees no surviving original edges at this point.
    assert not alive
    return q,events

def main():
    rng=Random(921);tests=events=0;worst=F(0);rows=[]
    for it in range(180):
        n=rng.randrange(3,7);E=list(combinations(range(n),2));rng.shuffle(E);H=set();G=[set() for _ in range(n)]
        for i,j in E:
            if rng.random()<.8 and not G[i]&G[j]:H.add((i,j));G[i].add(j);G[j].add(i)
        O=[e for e in E if e not in H];bs=blocks(n,H,O)
        base=[F(1)]*n;paths=fixed_paths(bs,base)
        # Uniform lift score: Q - sum min/2 - min^2/(6 max).
        Q=len(H)*(len(H)+1)//2+sum(len(L) for i,j,L,X,Y in bs)
        correction=F(0)
        for i,j,L,X,Y in bs:
            m,M=sorted([len(X),len(Y)])
            if M:correction+=F(m,2)-F(m*m,6*M)
        assert score(H,bs,base,paths)==Q-correction
        assert 0<=correction<=F(len(H),6)
        for scale in [1,2,4]:
            w=[scale*rng.randrange(1,4) for _ in range(n)];N=sum(w)
            h=sum(w[i]*w[j] for i,j in H);val=score(H,bs,[F(x) for x in w],paths)
            q,ev=finite_lift(n,H,bs,w,paths)
            # Exact rounding bound (one row and one column of each block at most).
            err=sum(w[i]*w[j]*(sum(w[z] for z in X)+sum(w[z] for z in Y)) for i,j,L,X,Y in bs)
            assert q>=val+F(h,2)-err,(n,H,w,q,val,err)
            worst=max(worst,(val+F(h,2)-q)/N**3);tests+=1;events+=ev
            rows.append([it,N,h,str(val),q,err])
    with open(P/'rounding.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['trial','n','prefix_edges','continuous_score','finite_score','error_bound']);wr.writerows(rows)
    print('uniform exact identities',180,'finite rounded lifts',tests,'real suffix events',events,'worst normalized shortfall',float(worst),'all assertions passed')
if __name__=='__main__':main()
