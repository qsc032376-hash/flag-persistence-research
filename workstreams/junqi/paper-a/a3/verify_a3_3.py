"""Independent exact A3.3 controls; arithmetic and actual finite incidences only."""
from fractions import Fraction as F
from itertools import product, permutations


def constants():
    a0,a1,b0,b1=F(".432"),F(".433"),F(".567"),F(".568")
    e,s=F(1,10**52),F(1,8)
    u,v=a0-F(".005"),b0-F(".49")
    assert F(".01")*v>e
    assert F(".88")*u>F("1.5")*s
    assert F(".98")-F(".8")>F(".1")
    ratio=1+s/(F(".8")*u-s)
    assert 2*ratio<F("3.3")
    assert 2*e/(b0-F(".52")-e)<F(".001")
    assert F(".49")**2-2*b1*e>F(".4899")**2
    assert 2*(b1-F(".4899"))/(F(".49")+F(".4899"))<F(".161")
    # Middle A trim: q>=x/2 and x+g<=1.001x.
    assert 2*(F("1.001")-F(".5"))/(1+F(".5"))<F(".67")
    assert F("1.001")/F(".999")<F("1.01")
    assert F(".161")+F("1.01")<F("1.18")
    assert F(".31")**2>a1*F(".136")+s*(a1-F(".136"))
    assert 2*(a1-F(".136"))/(F(".31")+F(".136"))<F("1.34")
    assert F(".52")**2-2*b1*e>F(".5199")**2
    assert 2*(b1-F(".5199"))/(F(".52")+F(".5199"))<F(".094")
    assert F("1.34")+F(".094")<F("1.44")
    gap=F(".491")*(b0-F(".491"))-3*a1*a1/16
    assert gap>F(".002")
    assert F(".256")*e<F(".000001")
    # A direct squared lower margin for later fill debit > .20.
    assert a0*a0*(F(".49")**2-2*b1*e)>(F(".20")+a1*e)**2
    early_coeff=F("1.65")*(F(".005")+6*e)
    assert min(a0-2*s,b0-2*e)-early_coeff>F(".008")
    bill0=F("1.65")*(F(".005")**2+(6*e)**2)
    bill1=bill0+F("1.18")*(a1*a1+F(".52")**2-F(".49")**2)/2
    bill2=bill0+F("1.18")*(F(".31")**2+F(".52")**2-F(".49")**2)/2+F("1.44")*(a1*a1-F(".31")**2+b1*b1-F(".52")**2)/2
    assert bill1<F(".14") and bill2<F(".19")
    assert F(".20")-max(bill1,bill2)>F(".004")
    print("PASS rational branch, inversion, fill reserve envelopes",float(bill1),float(bill2))


def snapshots():
    A={0,1};B={2,3};verts=A|B;z=4
    cross=list(product(sorted(A),sorted(B)))
    intra=[(0,1),(2,3)]
    checks=0
    for labels in product(range(3),repeat=4):
        orig={e for e,t in zip(cross,labels) if t==2}
        current={e for e,t in zip(cross,labels) if t>0}
        for edges in product((0,1),repeat=2):
            ordinary=current|{e for e,i in zip(intra,edges) if i}
            for root in product(range(3),repeat=4):
                # 0 absent, 1 current new contact, 2 original contact.
                contacts={i for i,t in enumerate(root) if t}
                originals={i for i,t in enumerate(root) if t==2}
                if any(i in originals and j in originals for i,j in orig):
                    continue # invalid original triangle
                G=ordinary|{(i,z) for i in contacts}
                adj={i:set() for i in verts|{z}}
                for i,j in G:
                    adj[i].add(j);adj[j].add(i)
                live={e for e in orig if not adj[e[0]]&adj[e[1]]}
                lA={i for i in originals&A if not adj[i]&adj[z]}
                lB={i for i in originals&B if not adj[i]&adj[z]}
                M=len(cross)-len(current)
                assert len(lA)*len(contacts&B)<=M
                assert len(lB)*len(contacts&A)<=M
                # Direct unavailable rectangle check in every ordinary subrectangle.
                for mask in range(16):
                    U={i for i in A if mask>>i&1}
                    V={i for i in B if mask>>i&1}
                    rect={(i,j) for i in U for j in V}
                    assert len(live&rect)+len(contacts&U)*len(contacts&V)<=len(rect)
                checks+=1
    print("PASS",checks,"actual finite rooted snapshots, all 16 rectangle masks each")


def timing():
    # A1/B1 are abstract radial increments; F1/F2 actual hole fills;
    # CB is a B contact, CA1/CA2 are A contacts. Distinct reference
    # ordering even where the projected internal clock is exactly equal.
    names=("A","B","F1","F2","CB","CA1","CA2")
    a,b=F(".432"),F(".568")
    fmass={"F1":F(".01"),"F2":F(".02")}
    cmass={"CA1":a/3,"CA2":2*a/3}
    cbmass=F(".1")
    ties=0;checks=0
    for seq in permutations(names):
        M=sum(fmass.values());x=y=F(0);L=a*b
        ca=cb=F(0);fee=F(0);contact=F(0);loss=F(0)
        fee_rhs=F(0);contact_rhs=F(0);delay_rhs=F(0)
        accrued=F(0);sig=F(0);coord={}
        for tag in seq:
            coord[tag]=sig
            if tag in ("A","B"):
                x0,y0=x,y
                if tag=="A": x=F(".1")
                else: y=F(".5")
                dsg=(x*x-x0*x0+y*y-y0*y0)/2
                ff=F("3.3")*dsg if tag=="A" else F("1.18")*dsg
                fee+=ff*M;accrued+=ff;sig+=dsg
                new=(a-x)*(b-y)
                # Integrate the actual early part of the continuous radial
                # increment, including only the portion up to y=.48 when
                # the B step crosses that cutoff.
                if y0<=F(".48"):
                    early_end=(a-x)*(b-min(y,F(".48")))
                    delay_rhs+=(a-ca)*(L-early_end)
                L=new
            elif tag in fmass:
                fee_rhs+=fmass[tag]*accrued
                contact_rhs+=fmass[tag]*cb
                M-=fmass[tag]
            elif tag=="CB":
                contact+=M*cbmass;cb+=cbmass
            else:
                if y<=F(".48"):
                    loss+=(a*b-L)*cmass[tag]
                ca+=cmass[tag]
        assert fee==fee_rhs and contact==contact_rhs
        assert loss<=delay_rhs
        if coord["F1"]==coord["CB"] and seq.index("F1")!=seq.index("CB"):
            ties+=1
        checks+=1
    assert ties>0
    print("PASS",checks,"actual-reference ledger permutations;",ties,"projected ties")


def tail():
    # Exact fixed margins valid uniformly across the certified aspect interval.
    a0,a1,b0=F(".432"),F(".433"),F(".567")
    c=F(6,5);beta=F(".54");v0=F(".02")
    assert 1<c<b0/a1
    assert c*a1<beta<b0-v0
    for a in (a0,(a0+a1)/2,a1):
        lam=(beta-c*a)/(2*a);theta=(beta-c*a)/(2*beta)
        assert 0<theta<1 and (c+lam)*v0<a
        assert beta*(1-theta)-c*a==(beta-c*a)/2
        assert beta-a*(c+lam)==(beta-c*a)/2
    print("PASS terminal two-wrong-priority rectangle margins")


if __name__=="__main__":
    constants()
    snapshots()
    timing()
    tail()
