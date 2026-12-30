"""H17 four continuous aspect bands with two truncation heights.
The cell formulas are adapted from ../refinement/three_clock.py.
Use H19's strip prices, a quadratic fill partition, and the weaker H14 state bounds.
"""
import csv
from pathlib import Path
from fractions import Fraction as Q
from consistent_clocks import G, S, INF, strip, debit, trim, ceil

if not __debug__:
    raise RuntimeError("enable assertions")


def cells(i,j,n,F,k,l,a,A,d,D):
    # all coordinates lower left. k,l in units of 1/n, aspect & mean in 1/G.
    b,B=G-A,G-a
    U,V=n-i-1,n-j-1
    x,y=trim(i,l,n),trim(j,k,n)
    r,s=min((i+1)*S,l*x),min((j+1)*S,k*y)
    f=min(x+y,y+strip(i,k,l,V),x+strip(j,l,k,U),
          strip(i,k,l,V,2)+strip(j,l,k,U,2))
    g,h=strip(j,l,k,U),strip(i,k,l,V)
    W=max(S*(n-2*k)*i,S*(n-2*l)*j,S*(n-k)*i-k*r,S*(n-l)*j-l*s)
    low=S*((G-D)*n*n-G*(n-i)*(n-j))//G
    base=ceil(S*(G-d)*n*n,G)-S*U*V
    # Jointly maximize 1-kappa-P-W over the radius coordinate used for W.
    high=base-max(S*((n-2*k)*i+min(V,n-2*k)),S*((n-2*l)*j+min(U,n-2*l)),
                  S*((n-k)*i+min(V,n-k))-k*r,S*((n-l)*j+min(U,n-l))-l*s,
                  S*(n*i+V)-k*r-ceil(D*n*n*S,G),S*(n*j+U)-l*s-ceil(D*n*n*S,G))
    P,Q0=min(k,V+1)*r,min(l,U+1)*s
    fixed=min(high, P+l*s+S*max(0,l-U)*(V+1),Q0+k*r+S*max(0,k-V)*(U+1),
              (U+1)*s+(V+1)*r+ceil(r*s,S))
    dx,dy=debit(i,j,A,b,n),debit(j,i,B,a,n)
    X,Y,Z=[],[],[]
    xp,xm=48*A*A*(i+1),48*a*a*i
    yp,ym=48*B*B*(j+1),48*b*b*j
    span=G*F*F
    mul=48*n*n*a*B*d
    for t in range(F):
        M=(F-t)**2*D*n*n
        E=fixed
        if f<INF:
            E=min(E,(f*M+span-1)//span)
        if g<INF:
            E=min(E,P+(g*M+span-1)//span)
        if h<INF:
            E=min(E,Q0+(h*M+span-1)//span)
        X.append(((xp if E>=0 else xm)*E-dx)*span)
        Y.append(((yp if E>=0 else ym)*E-dy)*span)
        Z.append(-mul*(2*(F-t)-1)*max(W,low-E))
    return X,Y,Z


def envelope(n,F,k,l,a,A,d,D):
    assert 4*n*n*S<INF and n%4==0 and F>0 and 0<k<n//2 and 0<l<n//2
    assert 0<a<=A<=G//2 and 0<d<=D and n*D<=G*min(k,l)
    # At a node on each transverse axis take both adjoining closed cells.
    prev=dist=None
    for i in range(n+1):
        cur=[cells(i,j,n,F,k,l,a,A,d,D) for j in range(n)] if i<n else prev
        if i==0:
            prev=cur
        new=[]
        for j in range(n+1):
            u,v=max(0,j-1),min(j,n-1)
            if i:
                x0,x1=prev[u][0],prev[v][0]
            if j:
                y0,y1=prev[u][1],cur[u][1]
            z0,z1,z2,z3=prev[u][2],prev[v][2],cur[u][2],cur[v][2]
            row=[]
            for t in range(F+1):
                lo,hi=max(0,t-1),min(t,F-1)
                inc=[]
                if i:
                    inc.append(dist[j][t]+max(x0[lo],x0[hi],x1[lo],x1[hi]))
                if j:
                    inc.append(new[j-1][t]+max(y0[lo],y0[hi],y1[lo],y1[hi]))
                if t:
                    inc.append(row[-1]+max(z0[lo],z1[lo],z2[lo],z3[lo]))
                row.append(max(inc) if inc else 0)
            new.append(row)
        dist,prev=new,cur
    return Q(dist[-1][-1],48*n**4*G**3*S*F*F)


def run(n,F,k,l,a,A,d,D):
    val=envelope(n,F,k,l,a,A,d,D)
    z=Q(a*(G-a),G**2)
    shift=(z if val<=0 else Q(A*(G-A),G**2))*val
    loss=Q(".2116")*max(0,Q(a,G)-Q(".432585"))**2+(z*d/G)**2/2-shift
    print("n F k l a A d D",n,F,k,l,a,A,d,D,"potential",val,
          "loss floor in trillionths",loss*10**12//1,flush=True)
    return loss


GROUPS = [
    ('.439', '.00035', '.0000648', '.043719',
     [(160,55,32,7),(120,38,23,7),(120,36,22,10),(100,28,17,13)]),
    ('.4315', '.00010', '.0000174', '.043726',
     [(200,76,43,12),(160,58,33,12),(140,44,28,14),(120,36,22,17)]),
]
BANDS = [(4535,4585,303,332),(4585,4650,319,351),
         (4650,4770,332,378),(4770,5000,360,400)]
L, H, V = map(Q, ('.24007','.24013','.0019592124'))
A0,A1 = map(Q,('.432584','.432585'))
S0,S1 = map(Q,('.007576368','.007636368'))
B0,B1 = map(Q,('.04372729422144104836','.04372729422144104837'))
base=Path(__file__).resolve().parent


def faces():
    with (base/'../../e6-chain/ledger.csv').open() as fp:
        rows=list(csv.DictReader(fp))[:3]
    row=rows[1]
    assert (row['chart'],row['id'],row['indices'])==('focused','2','15 16 0 0 0 0 0')
    for key, bounds in dict(x=(Q(15,32),Q(1,2)),y=(Q(1,2),Q(17,32)),
                            h=(L,H),sigma=(S0,S1),D=(0,Q(1,64)),
                            P=(0,0),kappa=(0,0)).items():
        assert tuple(map(Q,row[key][1:-1].split(',')))==bounds
    assert rows[0]['x'].endswith(',15/32]') and rows[2]['D'].startswith('[1/64,')
    assert Q(row['total_upper'])==Q('.044946420793777187')
    assert L-4*L**2-S0==V
    assert (L-S1)/(2*L)>Q('.484095')>Q(15,32)
    assert (L-S1+Q('.000112'))/(2*L)>Q('.484328')
    assert BANDS[0][0]==4535 and BANDS[-1][1]==5000
    assert all(s[1]==t[0] for s,t in zip(BANDS,BANDS[1:]))
    for r,e,loss,goal,g in GROUPS:
        r,e,loss,goal=map(Q,(r,e,loss,goal))
        assert r-e>Q('.4') and L*(2-e)>r
        assert L-r*e-2*L*Q('.4535')>0
        assert (L-r*e-2*L*Q('.4535'))**2>V/4
        assert len(g)==len(BANDS)
        for (n,F,k,l),(i,j,d,D) in zip(g,BANDS):
            a,b=Q(i,G),Q(j,G)
            assert r-e>(1-a)*(1-Q(k,n)) and r-e>b*(1-Q(l,n))
            assert 1-H/(1-e)**2/a/(1-a)>Q(d,G)
            assert 1-L/b/(1-b)<Q(D,G)
        bound=(1-e)**4*(B1-loss)+(1-(1-e)**4)/12
        assert bound<goal<B0
        print('threshold',r,'e',e,'upper',bound,'<',goal)
    e=Q('.006')
    U=B1-Q('.2116')*(Q('.467')-A1)**2
    assert Q('.19246')>4*U and 3*Q('.19246')<1
    assert Q('.5')-L+Q('.0002')<Q('.28')
    bound=(1-e)**4*U+e*(1-e)**3*Q('.19246')+Q('.28')*Q('.0002')+e**2/2
    assert bound<Q('.043651')<B0
    print('very low contact upper',bound)
    print('L17 closed chart faces, orientation, joins, conditional cutoffs PASS')


def witness():
    # Core regular columns. Each row group uses a cyclic band to those columns.
    h=Q('.2401')
    for name, a, p, low, t, g in [
        ('new degree gate',Q('.458'),Q('.531'),Q('.44'),None,Q('1e-7')),
        ('low contact',Q('.47'),Q('.53'),Q('.02'),Q('.0044'),0),
        ('asymmetric gate',Q('.47'),Q('.53'),Q('.3544'),Q('.04'),0)]:
        b=1-a-5*g
        target=h-5*g*g
        if t is None:
            t=(a*p-target)/(p-low)
            m=a-t
            u=0
        else:
            m=Q('.01')
            u=(target-m*p-t*low)/(a-m-t)
        v=target/b
        law=[(m,p),(t,low),(a-m-t,u),(b,v),(5*g,2*g)]
        assert p<=b and 0<=u<p and low<p and v<p
        assert all(mass>=0 for mass,_ in law)
        assert sum(w*d for w,d in law)==2*h
        sigma=h-sum(w*d*d for w,d in law)
        D=p*(1-p-v)
        assert L<h<H and S0<sigma<S1 and Q('.5')<p<Q(17,32) and 0<D<Q(1,64)
        pi=(h-sigma)/(2*h)
        Af=sum(w*d*abs(d-pi) for w,d in law)/2
        # Upper on top prescribed mass of degrees, by the dual of sorting.
        cap=min(A1*d+sum(w*max(0,f-d) for w,f in law) for _,d in law)
        Rlo=h-4*h*h-sigma-max(0,cap-2*h*A0)**2/(A0*(1-A0))
        assert Af>Q('.000112') and Rlo>Q('2e-8')
        if name=='new degree gate':
            assert 5*g<Q('.00035') and min(p,low,v)>Q('.439')
        elif name=='low contact':
            assert t<Q('.006') and t*low<Q('.0002')
            assert (a-t)/(1-t)>Q('.467') and min(p,u)>Q('.9')*b
            assert (v-t*low/b)>Q('.9')*(a-t)
        else:
            assert low<Q('.4315') and t>Q('.006') and low<Q('.8')*b
            assert (1-a)==p and p*(1-p)-h==D
            assert low>Q('.10') and t*low>Q('.0002')
            assert low>=Q('.64')*b and v>=Q('.96')*a
        print(name,'h',h,'sigma',sigma,'p',p,'D',D,'Af',Af,'R lower',Rlo)


DIRECT=[(4687,4760,357,376),(4760,4850,367,390),(4850,5000,385,398)]


def concentrated():
    # A0 full, X and Y low labels on opposite sides, R and S the remainders.
    x,b,t,d,D=map(Q,('.47','.53','.022','.17','.009'))
    r,s=x-Q('.01')-t,b-t
    assert d<min(r,s) and 0<D-2*t*d<r*s
    law=[(Q('.01'),b),(t,b-d),(t,x-d),(r,b-(D-t*d)/r),(s,x-(D-t*d)/s)]
    h=x*b-D
    sigma=h-sum(w*f*f for w,f in law)
    assert sum(w*f for w,f in law)==2*h and sum(w for w,_ in law)==1
    assert L<h<H and S0<sigma<S1 and max(f for w,f in law)==b
    pi=(h-sigma)/(2*h)
    Af=sum(w*f*abs(f-pi) for w,f in law)/2
    cap=min(A1*j+sum(w*max(0,f-j) for w,f in law) for _,j in law)
    Rlo=h-4*h*h-sigma-max(0,cap-2*h*A0)**2/(A0*(1-A0))
    assert Af>Q('.000112') and Rlo>Q('2e-8')
    assert d/x>Q('.36') and d/b>Q('.32') and min(f for w,f in law)>Q('.10')
    assert 2*t>Q('.00035') and max(x-d,b-d)<Q('.4315')
    print('remaining h',h,'sigma',sigma,'p',b,'D',D,'Af',Af,'R lower',Rlo)
    assert DIRECT[0][0]<=G*Q(15,32) and DIRECT[-1][1]==G//2
    assert all(u[1]==v[0] for u,v in zip(DIRECT,DIRECT[1:]))
    for i,j,d0,d1 in DIRECT:
        lo,hi=max(Q(i,G),Q(15,32)),Q(j,G)
        assert 1-H/lo/(1-lo)>Q(d0,G) and 1-L/hi/(1-hi)<Q(d1,G)
    print('L17 whole aspect band and asymmetric joins PASS')


if __name__=='__main__':
    faces()
    witness()
    concentrated()
    for k,l in [(36,4),(4,36)]:
        assert min(run(100,46,k,l,*box) for box in DIRECT)>Q('.000045')
    for _,_,loss,_,records in GROUPS:
        assert min(run(*args,*box) for args,box in zip(records,BANDS))>Q(loss)
    print('PASS continuous potentials and lower-tail exclusions. Focus 2 OPEN')
