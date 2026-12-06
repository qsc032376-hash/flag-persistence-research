from fractions import Fraction as F
from pathlib import Path
import csv
P=Path(__file__).parent

def evaluate(w,path):
    k=len(w); graph=set(); score=F(0); visited_biclique=False
    def alive(g):
        return {(i,j) for i,j in g if i!=j and (i,i) not in g and (j,j) not in g and not any(tuple(sorted((i,z))) in g and tuple(sorted((j,z))) in g for z in range(k) if z!=i and z!=j)}
    def mass(es):return sum((w[i]*w[j] for i,j in es),F(0))
    def biclique(g):
        return any(g=={(i,j) for i in range(k) for j in range(i+1,k) if ((s>>i)^(s>>j))&1} for s in range(1,(1<<k)-1))
    for u,v in path:
        old=alive(graph);graph.add((u,v));new=alive(graph);kill=old-new;keep=mass(old&new)
        a=mass({e for e in kill if u in e});b=mass({e for e in kill if u not in e})
        if u==v:
            assert not b; c=w[u]**2/2; bonus=a/3
        else:
            c=w[u]*w[v]
            if (u,v) in new:
                assert not kill;bonus=c/2
            else:
                a,b=max(a,b),min(a,b);bonus=a/2+b*b/(6*a) if a else F(0)
        score+=c*(keep+bonus)
        visited_biclique|=biclique(graph)
    assert len(graph)==k*(k+1)//2
    return score,visited_biclique

rows=[]
for mode in ['k','avoid']:
    for k in [3,4,5]:
        lines=(P/f'{mode}{k}.txt').read_text().splitlines();info=lines[0].split(',');w=[F(x) for x in info[3:]];w=[x/sum(w) for x in w]
        path=[tuple(map(int,l.split(','))) for l in lines[1:]]
        val,biclique=evaluate(w,path)
        # Rationalize to integer weights at denominator 10^6, preserving total.
        ints=[round(x*10**6) for x in w];ints[-1]+=10**6-sum(ints);w=[F(x,10**6) for x in ints]
        exact,biclique2=evaluate(w,path)
        assert biclique==biclique2
        assert abs(float(val)-float(info[2]))<1e-12
        assert abs(float(exact)-float(info[2]))<1e-7
        assert exact<F(437272,10**7)
        if mode=='avoid':assert not biclique
        rows.append([mode,k,int(info[1]),';'.join(map(str,ints)),str(exact),f'{float(exact):.12f}',biclique])
        print(mode,k,info[1],f'{float(exact):.12f}',biclique,ints)
# Algebra: A/2+B^2/(6A) -(A+B)/3 = (A-B)^2/(6A).
for A in range(1,30):
    for B in range(A+1):
        assert F(A,2)+F(B*B,6*A)-F(A+B,3)==F((A-B)**2,6*A)
print('n=9 improved finite lower:', F(254,9**4)-F(20,6*9**4),float((F(254)-F(20,6))/9**4))
with (P/'results.csv').open('w') as f:
    wr=csv.writer(f);wr.writerow(['mode','k','evaluations','integer_weights_denominator_1e6','exact_score','decimal_score','visits_spanning_biclique']);wr.writerows(rows)
