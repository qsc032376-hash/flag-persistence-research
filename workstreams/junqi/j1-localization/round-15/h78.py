"""H78 exact reweight endpoints and fractional incidence controls."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("assertions required")

B=Q(".04372729422144104836")
ROWS=[
    ("S1",".043561226033382",".024","1.006","6.35e-9",".02415",".02416"),
    ("S2",".043501018802065",".0275","1.010","5.55e-8",".02800",".02801"),
    ("S3",".043468888574145",".0295","1.010","3.05e-8",".02983",".02984"),
    ("T1",".043420437386002",".032","1.010","3.72e-8",".03236",".03237"),
    ("T2",".043358674404704",".035","1.008","2.48e-8",".03529",".03530"),
    ("T3",".043320695610820",".0365","1.012","6.05e-8",".03696",".03697"),
]

def A(U,d): return (1-4*d)*B-(1-d)**4*U

def endpoints():
    for label,*data in ROWS:
        U,d,v,goal,lo,hi=map(Q,data)
        t=v-1
        assert 0<U<B and 0<d<lo<hi<Q(1,4)
        assert A(U,lo)>0>A(U,hi)
        assert v>(1+t*d)**4
        F=(v-(1+t*d)**4)*B-t*(1-d)**4*U
        assert F==t*A(U,d)-B*(6*d*d*t*t+4*d**3*t**3+d**4*t**4)
        assert F/v>goal
        # Constructive sufficiency and first-failure controls.
        t0=min(Q(1),A(U,d)/(2*B*(6*d*d+4*d**3+d**4)))
        F0=(1+t0-(1+t0*d)**4)*B-t0*(1-d)**4*U
        assert t0>0 and 1+t0>(1+t0*d)**4 and F0>=t0*A(U,d)/2>0
        for tt in (Q(1,1000),Q(1),Q(10)):
            bad=(1+tt-(1+tt*hi)**4)*B-tt*(1-hi)**4*U
            assert bad<=tt*A(U,hi)<0
        print("H78",label,"deletion",d,"multiplier",v,"gap",F/v,"critical enclosure",lo,hi)

def weighted_clone():
    # A finite binary bipartite support, with actual different hole
    # patterns across K/M groups. Full clone construction on uniform
    # tags independently checks the exact weighted hole expression.
    # Each base label has mass 1/4; 0,1 = K_A,M_A; 2,3 = K_B,M_B.
    edges={(0,2),(1,2),(0,3)}
    n=4
    nv=0
    for ai,bi in product(range(n+1),repeat=2):
        ta,tb=Q(ai,n),Q(bi,n)
        weights={0:Q(1),1:ta,2:Q(1),3:tb}
        tags={0:range(n),1:range(ai),2:range(n),3:range(bi)}
        mass=Q(1,4*n)
        AA,BB=(1+ta)/4,(1+tb)/4
        H=sum(mass**2 for i,j in edges for a in tags[i] for b in tags[j])
        O=sum(mass**2 for i in (0,1) for j in (2,3)
              if (i,j) not in edges for a in tags[i] for b in tags[j])
        direct=sum(weights[i]*weights[j]*Q(1,16)
                   for i in (0,1) for j in (2,3) if (i,j) not in edges)
        assert O==direct==ta*tb/16 and H+O==AA*BB
        H0=Q(3,16); rA=(1-ta)/4;rB=(1-tb)/4
        assert H==H0-rA/4-rB/4 # missing medium-to-medium edge
        # Verify degree formula for each retained base label.
        for i,opp in [(0,(2,3)),(1,(2,3)),(2,(0,1)),(3,(0,1))]:
            if not tags[i]: continue
            d=sum(mass for j in opp for t in tags[j]
                  if (min(i,j),max(i,j)) in edges)
            e=sum(weights[j]/4 for j in opp if (min(i,j),max(i,j)) in edges)
            assert d==e
        # Add the previous missing medium/medium edge independently.
        # This checks the required plus overlap correction for edge deletion.
        Hfull=sum(mass**2 for i in (0,1) for j in (2,3)
                  for a in tags[i] for b in tags[j])
        assert Hfull==Q(1,4)-rA/2-rB/2+rA*rB
        nv+=1
    print("fractional actual-tag incidence",nv,"binary clone controls")

def cap_response():
    n=0
    for k,m in product((Q(1,5),Q(2,5)),(Q(1,10),Q(1,5))):
        for ok,om in product((Q(0),k/2,k),(Q(0),m/2,m)):
            for theta,kappa in product((Q(0),Q(1,4),Q(1)),(Q(1,5),Q(1,2))):
                rel=(ok+theta*om)/(k+theta*m)
                assert (rel<=kappa)==(ok-kappa*k+theta*(om-kappa*m)<=0)
                delta=(ok+om)/(k+m)-ok/k
                assert (delta>0)==(k*om-m*ok>0)
                assert (delta<0)==(k*om-m*ok<0)
                n+=1
    # Explicit failure of monotonic improvement on deleting a well-connected block.
    k,m,ok,om=Q(2,5),Q(1,10),Q(1,20),Q(0)
    assert (ok+om)/(k+m)==Q(1,10) < ok/k==Q(1,8)
    print("pointwise fractional cap response",n,"exact controls")

endpoints()
weighted_clone()
cap_response()
print("PASS H78 exact endpoint/fractional-incidence controls")
