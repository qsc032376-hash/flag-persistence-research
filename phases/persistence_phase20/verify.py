import itertools as it, random, csv, math
from fractions import Fraction
from pathlib import Path
out=Path(__file__).parent

def k(i):
    if not i:return 0
    x=(1+math.isqrt(1+8*i))//2
    return x+(x*(x-1)//2<i)

def test(a,b,c,e,rng,mode):
    p=a+c;q=b+e;n=p+q
    A=set(range(a));C=set(range(a,p));B=set(range(p,p+b));E=set(range(p+b,n));L=A|C;R=B|E
    pairs=set(it.combinations(range(n),2)); H={(u,v) for u in L for v in R if u in A or v in B};missing={(u,v) for u in C for v in E}; ell=len(missing);h=len(H)
    adj=[0]*n
    for u,v in H:adj[u]|=1<<v;adj[v]|=1<<u
    todo=pairs-H; Q=h*(h+1)//2; K=p*q*(p*q+1)//2; i=j=z=M=0; ra=set();rb=set();rL=rR=0; surplus=0; extra=0; capok=Fraction(e,q)+Fraction(c,p)<=Fraction(1,4); early=capok; lam=min(Fraction(a,c),Fraction(b,e)); complete=False
    while todo:
        legal=sorted((u,v) for u,v in todo if adj[u]&adj[v]); assert legal
        cross=[f for f in legal if f in missing]
        
        if mode=='anchor' and not complete:
            anchors=[f for f in legal if f[0]==p and f[1] in E]
            f=rng.choice(cross if cross else anchors)
        else:f=rng.choice(cross if cross and mode=='fast' else legal)
        u,v=f;todo.remove(f);adj[u]|=1<<v;adj[v]|=1<<u
        live=sum(not(adj[x]&adj[y]) for x,y in H);Q+=live
        if f in missing:
            z+=1; assert live<=h-lam*z; assert z<=e*len(ra&C)+c*len(rb&E)
            if z==ell:complete=True;rL=len(ra);rR=len(rb)
        else:
            if v<p:i+=1;ra.update(f)
            else:j+=1;rb.update(f)
            full=(p-len(ra))*(q-len(rb)); canon=(p-k(i))*(q-k(j));K+=canon
            if not complete:
                M+=1; assert live-full<=e*len(ra)+c*len(rb); surplus+=e*len(ra)+c*len(rb)
                if capok and 2*k(i)<=p and 2*k(j)<=q:
                    assert live-canon<=e*k(i)+c*k(j);extra+=e*k(i)+c*k(j)
                else:early=False
            else:assert live<=canon
    base=(1+lam)*ell*(ell+1)/2
    assert K-Q>=base-surplus
    assert K-Q>=base-M*(e*rL+c*rR)
    if early:assert K-Q>=base-extra
    return [a,b,c,e,mode,M,rL,rR,Q,K,K-Q,str(base-surplus),int(early),str(base-extra) if early else '']

def main():
    rng=random.Random(20261205); rows=[]
    for n in range(4,15):
        for a in range(1,n-2):
            for b in range(1,n-a-1):
                for c in range(1,n-a-b):
                    e=n-a-b-c
                    for mode in ['fast','random']:rows.append(test(a,b,c,e,rng,mode))
    for a,b,c,e in [(15,21,1,1),(20,26,2,2),(25,33,2,2),(28,36,3,3)]:
        for mode in ['fast','random','anchor']:
            for _ in range(2):rows.append(test(a,b,c,e,rng,mode))
    with (out/'results.csv').open('w') as f:
        w=csv.writer(f);w.writerow('a b c e mode early_internal_edges active_left active_right Q K gap general_bound refined_applies refined_bound'.split());w.writerows(rows)
    print('Cases:',len(rows));print('All exact checks passed.');print('Refined bound applicable:',sum(r[12] for r in rows));print('Min gap to comparison sequence:',min(r[10] for r in rows));print('Positive refined lower bound:',sum(bool(r[12]) and Fraction(r[13])>0 for r in rows))
if __name__=='__main__':main()
