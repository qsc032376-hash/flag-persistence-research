"""Exact rational spot-checks of the new continuous regret certificate.
The assertions supplement the analytic proof; they are not a proof by sampling.
"""
from fractions import Fraction as F
from random import Random
from pathlib import Path
import csv
K=65536; L=1024
rng=Random(20261205)
C0=40*K*(K+12)+F(128,3)

def g(p,u):return 3*p*p/16 if u<=3*p/4 else u*(p-u)
def A(p,u):return u*(4*u-3*p)**2/48 if u<=3*p/4 else F(0)
def env(p,q,u,v,t):
    r,s=p-u,q-v
    early=t*u if u<4*t else F(0)
    late=4*t*r if s<12*t and r>=K*t else F(0)
    terminal=20*t*t*r if s<12*t and r<K*t else F(0)
    return early,late,terminal

def points(p,t):
    return sorted(set([F(0),t,2*t,4*t,8*t,p/4,p/2,3*p/4,p-L*t,p-K*t,p-12*t,p-6*t,p-t,p]))

def constant_checks():
    assert F(3,16)*F(2,5)>=F(1,16)
    assert F(3,16)*F(2,5)**2-4*F(3,5)/ (100*K)>=F(1,64)
    assert F(L-12,32)>=16 and K>=32*L and K>=1024*2
    assert K>=64*12 and F(K,128)>=16
    assert F(1,100*K)<F(1,64)
    print('PASS: exact rational constant inequalities; C0 =',C0)

def profiles():
    tests=0; improved=0
    for _ in range(5000):
        p=F(rng.randint(400,600),1000);q=1-p;t=F(1,rng.choice([10**7,10**8,10**9]))
        u=rng.choice(points(p,t));v=rng.choice(points(q,t));r=p-u;s=q-v
        d=r*F(rng.randrange(11),10);h=s*F(rng.randrange(11),10);x=u+d;y=v+h
        # Choose both ordinary and slightly larger-than-delta protected masses.
        P=min(x,d*F(rng.choice([0,1,2,4,8,10,11,20,40]),10));Q=min(y,h*F(rng.choice([0,1,2,4,8,10,11,20,40]),10))
        if u*u>(x-P)**2+2*P*t or v*v>(y-Q)**2+2*Q*t:continue
        assert P<=4*d+(u if u<4*t else 0)
        assert Q<=4*h+(v if v<4*t else 0)
        if u>=p/2: assert P<=(1+20*t)*d;improved+=1
        if v>=q/2: assert Q<=(1+20*t)*h;improved+=1
        X=p-x;Y=q-y
        DL=P*min(t,Y)-d*(Y+h/2);DR=Q*min(t,X)-h*(X+d/2)
        assert DL<=sum(env(p,q,u,v,t));assert DR<=sum(env(q,p,v,u,t));tests+=1
    print(f'PASS: {tests} feasible exact-rational profile pairs; {improved} large-activation checks.')

def integrate(fn,lo,hi,breaks):
    # Interior-node two-point Newton-Cotes of degree 3: exact, avoids
    # boundary discontinuities of indicator functions. Weights 1/2 at 1/2 +- sqrt(3)/6
    # would be irrational; instead use 1/6,1/2,5/6 with weights 3/8,1/4,3/8.
    # These rational weights integrate all cubics exactly.
    cut=sorted(set([lo,hi]+[b for b in breaks if lo<b<hi]));z=F(0)
    for a,b in zip(cut,cut[1:]):
        h=b-a
        z+=h*(F(3,8)*fn(a+h/6)+F(1,4)*fn(a+h/2)+F(3,8)*fn(a+5*h/6))
    return z

def check_path(p,q,t,moves):
    u=v=F(0);sm=F(0);own=F(0);cross=F(0);terminal=F(0);charges=[F(0)]*4;cert=[F(0)]*4
    for side,end in moves:
        if side==0:
            lo=u;hi=end;fixed=v;mass=p;opp=q
            def values(z):return z,fixed
        else:
            lo=v;hi=end;fixed=u;mass=q;opp=p
            def values(z):return fixed,z
        breaks=[4*t,mass-12*t,mass-K*t,3*mass/4]
        I=lambda fn:integrate(fn,lo,hi,breaks)
        sm+=I(lambda z:A(opp,fixed))
        own+=I(lambda z:t*z*z if z<4*t else F(0))
        cross+=I(lambda z:t*fixed*z if fixed<4*t else F(0))
        for which in [0,1]:
            def data(z):
                uu,vv=values(z)
                if which==0:return p-uu,q-vv
                return q-vv,p-uu
            ix=2*which+side
            def late(z):
                R,S=data(z);return 4*t*R*z if S<12*t and R>=K*t else F(0)
            def lower(z):
                R,S=data(z)
                if not(S<12*t and R>=K*t):return F(0)
                return (L-12)*t*R/32 if which==side else R*R/128
            charges[ix]+=I(late);cert[ix]+=I(lower)
            def term(z):
                R,S=data(z);return 20*t*t*R*z if S<12*t and R<K*t else F(0)
            terminal+=I(term)
        if side==0:u=end
        else:v=end
    assert u==p and v==q
    assert cross<=sm
    assert own<=F(128,3)*t**4
    assert terminal<=40*K*(K+12)*t**4
    assert all(4*c<=d for c,d in zip(charges,cert))
    # Each cert is individually a lower bound for the same sorting regret.
    assert sum(charges)<=max(cert)
    return any(charges), terminal>0, cross>0

def path_checks():
    rows=[]
    for z in range(450):
        p=F(rng.randint(400,600),1000);q=1-p;t=F(1,rng.choice([10**7,10**8,10**9]))
        up=points(p,t)[1:];vp=points(q,t)[1:];i=j=0;moves=[]
        while i<len(up) or j<len(vp):
            side=0 if j==len(vp) or (i<len(up) and rng.randrange(2)==0) else 1
            if side==0:moves.append((0,up[i]));i+=1
            else:moves.append((1,vp[j]));j+=1
        late,terminal,cross=check_path(p,q,t,moves);rows.append([z,str(p),str(t),int(late),int(terminal),int(cross)])
    # Extreme serial orders and explicitly alternating terminal rectangles.
    p=F(43,100);q=1-p;t=F(1,10**7)
    for moves in [[(0,p),(1,q)],[(1,q),(0,p)],[(0,p-2*t),(1,q-2*t),(0,p),(1,q)],[(1,q-2*t),(0,p-2*t),(1,q),(0,p)]]:
        late,terminal,cross=check_path(p,q,t,moves);rows.append([len(rows),str(p),str(t),int(late),int(terminal),int(cross)])
    with (Path(__file__).parent/'path_checks.csv').open('w') as f:
        w=csv.writer(f);w.writerow(['case','p','t','late_charge_nonzero','terminal_nonzero','early_cross_nonzero']);w.writerows(rows)
    print(f'PASS: {len(rows)} exact rational staircase integral checks; nonzero late/terminal/early-cross terms: {sum(r[3] for r in rows)}/{sum(r[4] for r in rows)}/{sum(r[5] for r in rows)}.')

def asymmetric_checks():
    count=0; paths=0
    C1=20*K*(K+12)+F(64,3)
    for _ in range(1800):
        p=F(rng.randint(400,600),1000);q=1-p
        c=F(1,rng.choice([10**7,10**8,10**9,10**11]));e=F(1,rng.choice([10**7,10**8,10**9,10**11]))
        u=rng.choice(points(p,c)+points(p,e));v=rng.choice(points(q,c)+points(q,e));r=p-u;s=q-v
        d=r*F(rng.randrange(11),10);h=s*F(rng.randrange(11),10);x=u+d;y=v+h
        P=min(x,d*F(rng.choice([0,1,4,8,10,11,20,40]),10));Q=min(y,h*F(rng.choice([0,1,4,8,10,11,20,40]),10))
        if u*u>(x-P)**2+2*P*c or v*v>(y-Q)**2+2*Q*e:continue
        X=p-x;Y=q-y
        DL=P*min(e,Y)-d*(Y+h/2);DR=Q*min(c,X)-h*(X+d/2)
        def E(u,R,S,c,e):
            return (e*u if u<4*c else 0)+(4*e*R if S<12*e and R>=K*e else 0)+(20*c*e*R if S<12*e and R<K*e else 0)
        assert DL<=E(u,r,s,c,e) and DR<=E(v,s,r,e,c);count+=1
    for _ in range(150):
        p=F(rng.randint(400,600),1000);q=1-p
        c=F(1,rng.choice([10**7,10**8,10**11]));e=F(1,rng.choice([10**7,10**8,10**11]))
        up=sorted(set(points(p,c)+points(p,e)))[1:];vp=sorted(set(points(q,c)+points(q,e)))[1:]
        i=j=0;u=v=F(0);own=cross=sm=terminal=F(0);charges=[F(0)]*4;cert=[F(0)]*4
        while i<len(up) or j<len(vp):
            side=0 if j==len(vp) or (i<len(up) and rng.randrange(2)==0) else 1
            if side==0:lo=u;hi=up[i];i+=1;fixed=v;mass=p;opp=q;ownc=c;oppe=e
            else:lo=v;hi=vp[j];j+=1;fixed=u;mass=q;opp=p;ownc=e;oppe=c
            breaks=[4*c,4*e,mass-12*c,mass-12*e,mass-K*c,mass-K*e,3*mass/4]
            I=lambda fn:integrate(fn,lo,hi,breaks)
            sm+=I(lambda z:A(opp,fixed))
            own+=I(lambda z:oppe*z*z if z<4*ownc else F(0))
            cross+=I(lambda z:ownc*fixed*z if fixed<4*oppe else F(0))
            for w in [0,1]:
                cc,ee=(c,e) if w==0 else (e,c)
                def rs(z):
                    uu,vv=(z,fixed) if side==0 else (fixed,z)
                    return (p-uu,q-vv) if w==0 else (q-vv,p-uu)
                ix=2*w+side
                def late(z):
                    R,S=rs(z);return 4*ee*R*z if S<12*ee and R>=K*ee else F(0)
                def lower(z):
                    R,S=rs(z)
                    if not(S<12*ee and R>=K*ee):return F(0)
                    return (L-12)*ee*R/32 if w==side else R*R/128
                def term(z):
                    R,S=rs(z);return 20*cc*ee*R*z if S<12*ee and R<K*ee else F(0)
                charges[ix]+=I(late);cert[ix]+=I(lower);terminal+=I(term)
            if side==0:u=hi
            else:v=hi
        assert cross<=sm and own+terminal<=C1*c*e*(c*c+e*e)
        assert all(4*a<=b for a,b in zip(charges,cert));paths+=1
    print(f'PASS: asymmetric envelope on {count} feasible profiles and factorized error on {paths} rational staircases.')

if __name__=='__main__':
    constant_checks();profiles();path_checks();asymmetric_checks()
