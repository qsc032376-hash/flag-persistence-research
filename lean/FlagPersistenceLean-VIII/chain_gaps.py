from itertools import combinations, permutations, product
import csv
import networkx as nx

def submasks(a):
    full=a
    while True:
        yield a
        if a==0:return
        a=(a-1)&full

class Model:
    def __init__(self,n,H,w):
        self.H=sorted(H); self.R=sorted(set(combinations(range(n),2))-set(H)); self.h=len(H); self.m=len(self.R)
        H=set(H); idx={e:i for i,e in enumerate(self.R)}
        witnesses=[[sum(1<<idx[f] for f in [tuple(sorted((u,z))),tuple(sorted((v,z)))] if f in idx) for z in range(n) if z not in (u,v)] for u,v in self.H]
        self.feasible=[[] for _ in range(1<<self.h)]; self.weight=[]
        for s in range(1<<self.m):
            self.weight.append(sum(w[u]*w[v] for i,(u,v) in enumerate(self.R) if s>>i&1))
            L=sum(1<<i for i,ws in enumerate(witnesses) if all(s&t!=t for t in ws))
            for a in submasks(L):self.feasible[a].append(s)
        self.C=[max(self.weight[s] for s in states) for states in self.feasible]
        self.opt=[[s for s in states if self.weight[s]==c] for states,c in zip(self.feasible,self.C)]
    def joint(self,chain,lam):
        dp={0:0}
        for a,l in zip(chain,lam):
            dp={t:l*self.weight[t]+max(v for s,v in dp.items() if s&t==s) for t in self.feasible[a] if any(s&t==s for s in dp)}
        return max(dp.values())
    def compatible(self,chain):
        states=[0]
        for a in chain:
            states=[t for t in self.opt[a] if any(s&t==s for s in states)]
            if not states:return False
        return True

def cycle_test():
    H={tuple(sorted((i,(i+1)%5))) for i in range(5)}
    pairs=chains=weights=0;rows=[]
    for w in product(range(1,5),repeat=5):
        M=Model(5,H,w);bad=0
        for a in range(32):
            for b in submasks(a):
                if a==b:continue
                compatible=M.compatible([a,b]);bad+=not compatible;pairs+=1
                if b.bit_count()!=1 or a.bit_count()<2:assert compatible
        assert (bad==0)==(len(set(w))==1)
        for i in range(5):
            e=lambda j: M.H.index(tuple(sorted((j%5,(j+1)%5))))
            b=1<<e(i)
            for j,light,other in [(i+1,w[i]*w[(i+3)%5],w[(i+1)%5]*w[(i+3)%5]),(i-1,w[(i+1)%5]*w[(i+3)%5],w[i]*w[(i+3)%5])]:
                a=b|(1<<e(j));l=2;m=3
                gap=l*M.C[a]+m*M.C[b]-M.joint([a,b],[l,m]);assert gap==min(l*light,m*max(0,other-light)),(w,i,j,gap,light,other)
        if len(set(w))==1:
            for p in permutations(range(5)):
                a=31;chain=[a]
                for i in p:a^=1<<i;chain.append(a)
                assert M.compatible(chain);chains+=1
        rows.append([*w,bad]);weights+=1
    with open('cycle_weights.csv','w') as f:
        out=csv.writer(f);out.writerow(['w0','w1','w2','w3','w4','incompatible_strict_pairs']);out.writerows(rows)
    print('cycle weights',weights,'strict nested pairs',pairs,'balanced complete chains',chains,'weighted neighbor formula checks',weights*10,flush=True)

def find_triple():
    checked=0;graphs=0
    for g in nx.graph_atlas_g():
        n=len(g)
        if n<3 or n>6 or not nx.is_connected(g) or any(nx.triangles(g).values()):continue
        M=Model(n,{tuple(sorted(e)) for e in g.edges()},[1]*n);graphs+=1
        good={a:[b for b in submasks(a) if a!=b and M.compatible([a,b])] for a in range(1<<M.h)}
        for a in good:
            for b in good[a]:
                for c in good[b]:
                    if c not in good[a]:continue
                    checked+=1
                    if not M.compatible([a,b,c]):
                        print('triple obstruction',n,M.H,'targets',[[M.H[i] for i in range(M.h) if t>>i&1] for t in [a,b,c]],'capacities',[M.C[t] for t in [a,b,c]],'joint',M.joint([a,b,c],[1,1,1]),'graphs',graphs,'triples checked',checked,flush=True)
                        return
    print('no triple obstruction; graphs',graphs,'pair-compatible triples',checked,flush=True)

def random_chains():
    from random import Random
    rng=Random(817); H={tuple(sorted((i,(i+1)%5))) for i in range(5)}
    for k in range(2000):
        w=[rng.randint(1,10) for _ in range(5)]; M=Model(5,H,w); p=list(range(5));rng.shuffle(p);a=31;chain=[a]
        for i in p:a^=1<<i;chain.append(a)
        lam=[rng.randint(0,10) for _ in chain]; u,v=M.H[p[-1]]
        z=next(x for x in range(5) if x not in (u,v) and all(tuple(sorted((x,y))) not in H for y in (u,v)))
        outer=[M.R.index(tuple(sorted((x,z)))) for x in (u,v)]
        early=[sum(l for a,l in zip(chain,lam) if a.bit_count()>=2 and M.opt[a][0]>>i&1) for i in outer]
        late=sum(l for a,l in zip(chain,lam) if a.bit_count()==1)
        p,q=[M.weight[1<<i] for i in outer]
        assert not (early[0] and early[1])
        loss=min(early[1]*q+late*max(0,q-p),early[0]*p+late*max(0,p-q))
        actual=sum(l*M.C[a] for a,l in zip(chain,lam))-M.joint(chain,lam)
        assert loss==actual,(w,chain,lam,early,p,q,loss,actual)
    print('weighted complete chain formula checks 2000')

if __name__=='__main__':cycle_test();find_triple();random_chains()
