"""Independent replay of the payer witness (payer_witness.txt): recomputes, from
scratch, every term of the exact identity
   Q - AFC = sum_int (T_A + E_B - S - |M cap IxI|) - sum_fills Dead - Reg
and shows sum_int(T_A+E_B-S-|M cap IxI|) - sum Dead > 0 while Q <= AFC:
path regret is a necessary payer."""
from common import kappa, Sstar
L=open('payer_witness.txt').read().split('\n')
a=list(map(int,L[0].split())); n,p,m=a[0],a[1],a[2]; M={(a[3+2*i],a[4+2*i]) for i in range(m)}
b=list(map(int,L[1].split())); order=[(b[1+2*i],b[2+2*i]) for i in range(b[0])]
q=n-p; A=set(range(p)); B=set(range(p,n))
H=[(u,v) for u in A for v in B if (u,v) not in M]
adj={v:set() for v in range(n)}
for u,v in H: adj[u].add(v); adj[v].add(u)
h=len(H); Q=h*(h+1)//2; alive=set(H); unf=set(M); eA=eB=0
resid=0; dead=0; mii=0; path=0
for (u,v) in order:
    adj[u].add(v); adj[v].add(u)
    alive={e for e in alive if not (adj[e[0]]&adj[e[1]])}; L_=len(alive); Q+=L_
    if (u in A)!=(v in A):
        unf.discard((min(u,v),max(u,v))); dead+=h-L_
    else:
        if u in A: eA+=1
        else: eB+=1
        kA,kB=kappa(eA),kappa(eB)
        actA={x for x in A if adj[x]&A}; actB={x for x in B if adj[x]&B}
        IA,IB=A-actA,B-actB
        gA,gB=len(actA)-kA,len(actB)-kB
        S=gA*len(IB)+gB*len(IA)+gA*gB
        TA=sum(1 for (x,y) in alive if x in actA); EB=sum(1 for (x,y) in alive if x in IA and y in actB)
        Mi=sum(1 for (x,y) in M if x in IA and y in IB)
        resid+=TA+EB-S; mii+=Mi; path+=(p-kA)*(q-kB)
Reg=Sstar(min(p,q),max(p,q))-path
AFC=p*q*(p*q+1)//2+Sstar(min(p,q),max(p,q))-m*(m+1)//2
assert Q-AFC == resid-mii-dead-Reg, "identity"
print(f"# payer witness n={n} p={p} m={m}: Q-AFC={Q-AFC}  late residual sum={resid}  |M cap IxI| sum={mii}  fill debits={dead}  Reg={Reg}")
print(f"#   residual - (isolated holes + fill debits) = {resid-mii-dead} > 0 : fills+slack+isolated holes cannot pay; regret {Reg} pays")
assert resid-mii-dead>0 and Q<=AFC
