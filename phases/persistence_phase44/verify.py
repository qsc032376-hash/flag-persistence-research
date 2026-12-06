from itertools import combinations
from fractions import Fraction as F
from random import Random
from pathlib import Path
from math import comb
import csv
OUT=Path(__file__).parent
rng=Random(4401)
def cross(X,Y):return [(min(x,y),max(x,y)) for x in X for y in Y]
def instance(sizes):
    g=[];n=0
    for k in sizes:g.append(list(range(n,n+k)));n+=k
    A,B,C,D,E=g;L=A+C;S=D+E
    H=set(e for i in range(5) for e in cross(g[i],g[(i+1)%5]))
    M1=set(cross(A,D));M2=set(cross(C,E));J=M1|M2|set(combinations(D,2))|set(combinations(E,2))
    I=set(combinations(sorted(L),2))|set(combinations(B,2));U=set(cross(B,S))
    K=set(cross(L,B+S));clique=list(combinations(S,2))
    assert len(H)+len(J)+len(I)+len(U)==comb(n,2)
    return n,g,H,J,I,U,M1,M2,K,clique

def trace(n,H,order,naive=False):
    adj=[0]*n;live=[0]*n
    for u,v in H:adj[u]|=1<<v;adj[v]|=1<<u
    live[:]=adj;T=len(H);score=T*(T+1)//2
    for u,v in order:
        common=adj[u]&adj[v];assert common and not(adj[u]>>v&1)
        for x in (u,v):
            dead=live[x]&common;live[x]^=dead;T-=dead.bit_count()
            while dead:
                low=dead&-dead;w=low.bit_length()-1;dead^=low;live[w]^=1<<x
        adj[u]|=1<<v;adj[v]|=1<<u
        if naive:assert T==sum(not(adj[x]&adj[y]) for x,y in H)
        score+=T
    return score

def bvertex(edge,Bset):return edge[0] if edge[0] in Bset else edge[1]
def clean_order(order,J,I,U,Bset):
    last=max(i for i,e in enumerate(order) if e in J);active=set();bad=[];clean=[]
    for e in order[:last+1]:
        if e in I and e[0] in Bset:active.update(e)
        if e in U and bvertex(e,Bset) not in active:bad.append(e)
        else:clean.append(e)
    return clean+bad+order[last+1:],len(bad)

def check(sizes,order,cutoff=None,naive=False):
    n,g,H,J,I,U,M1,M2,K,clique=instance(sizes);A,B,C,D,E=g;a,b,c,d,e=sizes;p=a+c
    Bset=set(B);Dset=set(D);Eset=set(E)
    cleaned,bad=clean_order(order,J,I,U,Bset)
    last=max(i for i,f in enumerate(cleaned) if f in J);pre=cleaned[:last+1];tail=cleaned[last+1:]
    packed=[f for f in pre if f in J]+[f for f in pre if f not in J]+tail
    retained=[f for f in cleaned if f not in J];Npre=sum(f not in J for f in pre)
    cutoff=Npre//2 if cutoff is None else cutoff;assert 0<=cutoff<=Npre
    Q=trace(n,H,order,naive);Q0=trace(n,H,cleaned,naive);Q1=trace(n,H,packed,naive)
    assert Q<=Q0+len(H)*bad
    K1=trace(n,K,clique+retained,naive)
    actL=set();actB=set();touchD=set();touchE=set();N=0;sumD=0;numA=0;numC=0;charge=F(0)
    if cutoff==0:Zset=set(D+E)
    for f in pre:
        if f in J:
            sumD+=p*b-(p-len(actL))*(b-len(actB))
            if f in M1:charge+=F(numA,d)+F(e*N,a)
            if f in M2:charge+=F(numC,e)
        else:
            N+=1
            if f in I:(actB if f[0] in Bset else actL).update(f)
            else:
                v=bvertex(f,Bset);assert v in actB
                z=f[1] if f[0]==v else f[0];(touchD if z in Dset else touchE).add(z)
            numA+=e-len(touchE);numC+=d-len(touchD)
            if N==cutoff:Zset=(Dset-touchD)|(Eset-touchE)
    assert Q0-Q1<=charge-sumD,(sizes,Q0-Q1,charge-sumD)
    actL=set();actB=set();activation={};C_L=C_B=0;Lcut=p*b
    for k,f in enumerate(retained,1):
        if f in I:
            if f[0] in Bset:
                fresh=set(f)-actB;actB.update(f);T=(p-len(actL))*(b-len(actB));C_B+=T
                for v in fresh:activation[v]=(k,T)
            else:
                actL.update(f);T=(p-len(actL))*(b-len(actB));C_L+=T
        if k==cutoff:Lcut=(p-len(actL))*(b-len(actB))
    UB=sum(t for k,t in activation.values());assert 2*C_B<=(b-1)*UB
    earlyB={v for v,(k,T) in activation.items() if k<=cutoff}
    moved=set(cross(earlyB,Zset));new=[];bucket={}
    for f in sorted(moved):bucket.setdefault(activation[bvertex(f,Bset)][0],[]).append(f)
    for k,f in enumerate(retained,1):
        if f not in moved:new.append(f)
        new.extend(bucket.get(k,[]))
    K2=trace(n,K,clique+new,naive)
    lower=len(Zset)*sum(activation[v][1]-Lcut for v in earlyB)
    assert K2-K1>=lower>=0,(sizes,K2-K1,lower)
    assert lower>=len(Zset)*(UB-b*Lcut)
    return [*sizes,n,bad,Npre,cutoff,len(Zset),Q,Q0,Q1,K1,K2,str(charge-sumD),lower,UB,C_L+C_B]

def constants():
    p0,p1,b0,b1,t=map(F,['.432','.433','.563','.568','.002']);s=2*t;r=1+t/(p0-t);theta=F('.9');T0=F('.237');T1=F('.239');delta=F('.0007')
    N=(p1*p1+b1*b1)/2+s*b1;L=p1*b1-T0;P=p0*b0
    tests={'axis_L':b0-r*p1/2,'axis_R':p0-r*(b1/2+s),'rectangle_L':P-r*((theta*p1)**2/2+b1*b1/2+s*b1),'rectangle_R':P-r*(p1*p1/2+(theta*b1)**2/2+s*theta*b1),'late_threshold':F('.99')*P-r*T1,'charge_slack':r*(T1-T0)-(r-1)*N,'low_core_margin':delta-s*b1*p1*b1-p1*(N-T0)*s,'high_core_margin':2*(p0*b0**3/6-b1*p1**3/6-delta)/b1-b1*L-p1*(N-T0),'early_block_radius':p0/4-t}
    for k,v in tests.items():assert v>0,(k,v)
    for k,v in tests.items():print(k,str(v),float(v))
    print('Residual per untouched mass upper:',float(p1*(N-T0)))
    print('Repair per untouched mass lower:',float(2*(p0*b0**3/6-b1*p1**3/6-delta)/b1-b1*L))

def main():
    constants();rows=[]
    for k in range(240):
        sizes=(rng.randint(2,10),rng.randint(2,12),rng.randint(1,4),rng.randint(1,4),rng.randint(1,4))
        n,g,H,J,I,U,M1,M2,K,clique=instance(sizes);order=sorted(J|I|U);rng.shuffle(order)
        rows.append(check(sizes,order,naive=k<30));cleaned,_=clean_order(order,J,I,U,set(g[1]));rows.append(check(sizes,cleaned))
    for n,p,t in [(500,216,1),(1000,433,2)]:
        sizes=(p-t,n-p-2*t,t,t,t);n,g,H,J,I,U,M1,M2,K,clique=instance(sizes);A,B,C,D,E=g
        Bcore=[];done=set()
        for k in range(1,len(B)):
            Bcore.extend((B[i],B[k]) for i in range(k))
            for v in ([B[0],B[1]] if k==1 else [B[k]]):Bcore.extend(cross([v],D));done.update(cross([v],D))
        order=Bcore+list(combinations(sorted(A+C),2))+sorted(J)+sorted(U-done)
        assert len(order)==len(J|I|U) and set(order)==J|I|U
        row=check(sizes,order,cutoff=int(F('.237')*n*n));rows.append(row);assert row[6]==0 and row[14]>row[13];print('Large case:',row)
    with (OUT/'results.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['a','b','c','d','e','n','unsafe_early','retained_before_completion','cutoff','untouched','original','cleaned','packed','K1','K2','weighted_exchange_upper','repair_lower','B_activation_sum','core_score']);w.writerows(rows)
    print('Random sequences checked:',len(rows)-2);print('Structured large cases:',2);print('All exact exchange and schedule repair assertions passed.')
if __name__=='__main__':main()
