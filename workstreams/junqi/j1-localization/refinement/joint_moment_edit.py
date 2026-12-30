"""H15/L09. Generate or independently recompute the remaining outer boxes."""
import csv
import json
import sys
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
from math import isqrt
from tilt import BANDS

if not __debug__:
    raise RuntimeError("enable assertions")

here=Path(__file__).resolve().parent
root=here.parents[1]
a,A=Q(".43258404247009"),Q(".43258404247010")
g0,g1=a*(1-a),A*(1-A)
B=Q(".04372729422144104836")
H,H1=Q(".1997"),Q(".24925")
tiny=Q("1e-3412")
assert 0<Q("1e-3704")<tiny
outer=Q(".147588")
band=Q(31,800)
m=Q(4,11)
table=[tuple(map(Q,t.split()[:3])) for t in BANDS.strip().splitlines()]


def boundary():
    data=json.loads((root/"effective-local-radius/curvature_certificate.json").read_text())
    assert a<Q(data["alpha_star"][0])<Q(data["alpha_star"][1])<A
    assert B<Q(data["B_star"][0])<Q(data["B_star"][1])<Q(".04372729422144104837")
    old=(root/"e6-chain/levels/replay.log").read_text().splitlines()
    c={x.split()[0]:Q(x.split()[1]) for x in old[-5:]}
    assert c["band"]<c["low"]==Q(".043725083654649687")
    assert c["low"]+Q(".000035")/16<B
    assert Q(".2021")-4*Q(".2021")**2<band<Q(".040900")
    assert Q(".22")<Q(".25") and outer<Q(".15")<Q(".152176")
    with (here/"pivot_optimization.csv").open() as fp:
        fine=list(csv.DictReader(fp))[-1]
        assert fine["mesh"]=="fine" and Q(fine["upper"])<outer
    print("inherited low and band uppers",c["low"],c["band"])
    print("closed boundaries at s>0 pass. No strict inequality at the optimal biclique.")


def grid(*xs):
    t=[Q(x) for x in xs]
    assert t==sorted(set(t))
    return list(zip(t,t[1:]))


def var(h):
    return h-4*h*h


def gain(delta,cap):
    lam=min(max(0,delta)/(2*g1),cap)
    return lam*delta-lam*lam*g1


def floor_sqrt(x):
    return Q(isqrt(max(0,x*10**12//1)),10**6)


def contract(l,u,L,U):
    # Closed s,h input. All tests are necessary for positive edit at benchmark.
    if l+Q("1.6")*(L-H)>=outer:
        return "pivot"
    if u<max(g0-U,L-g1):
        return "density-edit"
    lower=max(tiny,l*l/4)
    if U<=Q(".2245"):
        z=U-Q(".1945")
        lower=max(lower,(Q(".704")-Q("1.8")*z)*(Q(".00344")-Q(".079")*z))
    delta=(1-4*A)*U+g0-u
    vmin=max([Q("5e-9")]+[E+gain(delta,cut) for h,cut,E in table if L>=h])
    upper=min(band,u,var(L)-vmin)
    if lower>=upper:
        return "strict-defect"
    # R_lambda >= 0 even outside the tilt bands, equality allowed.
    upper=min(upper,var(L)-max(0,delta)**2/(4*g1))
    if lower>=upper:
        return "edit-variance"
    if L>=Q(".24") and (1-lower/U)**2<=4*L and l>U+g1-a*(1-upper/L):
        return "low-S"
    return lower,upper,delta


def retention(L,lower,delta):
    vmax=var(L)-lower
    r0=max(Q(".55433"),floor_sqrt((L-m/2)/(Q(1,4)-m/2)))
    r=r0
    # For the staged peeling every preceding threshold is at most m.
    for t in map(Q,(".001",".0025",".005",".01",".02",".03",".04",".05",".075",".10",".15",".20",".25",".30",".35",".40")):
        if 1-t<=r:
            break
        for lam in map(Q,("0",".02",".04",".06",".08",".10",".12",".16",".20")):
            rem=vmax-lam*delta+lam**2*g1
            req=t/(1-t)*max(0,2*L-lam*A-m-(Q(1,4)-m/2)*t)**2
            if req>rem:
                r=1-t
                break
    return r0,r


def main():
    boundary()
    S=grid(0,*[Q(i,100) for i in range(1,15)],outer,".15",".152176")
    h=grid(H,".20",".205",".210",".215",".220",".2245",".230",".235",".240",
           ".24007",".24013",".245",".246",H1)
    assert S[0][0]==0 and S[-1][1]>=outer and h[0][0]==H and h[-1][1]==H1
    ledger=[["s_lo","s_hi","h_lo","h_hi","sigma_strict_lo","sigma_weak_hi",
             "staged_mass_floor","with_peel_test","status"]]
    skipped=Counter()
    slabs=improvements=0
    for l,u in S:
        for L,U in h:
            z=contract(l,u,L,U)
            if isinstance(z,str):
                skipped[z]+=1
                continue
            low,hi,delta=z
            slabs+=1
            endpoints=[low]+[var(L)-v for v in map(Q,(".01",".003",".001",".0003",".0001",
                        ".00003",".00001",".000003",".000001")) if low<var(L)-v<hi]+[hi]
            for bottom,top in grid(*endpoints):
                r0,r=retention(L,bottom,delta)
                assert 0<bottom<top<=band and Q(".55433")<=r0<=r<=1
                improvements+=r>r0
                ledger.append(["1e-3412" if x==tiny else str(x) for x in
                              [l,u,L,U,bottom,top,r0,r]]+["OPEN_OUTER"])
    dest=here/"remaining_boxes.csv"
    if sys.argv[1:]==["--write"]:
        with dest.open("w") as f:
            csv.writer(f,lineterminator="\n").writerows(ledger)
    with dest.open() as f:
        assert list(csv.reader(f))==ledger
    assert slabs+sum(skipped.values())==len(S)*len(h)
    print("s by h slabs",len(S),len(h),"total",len(S)*len(h))
    print("excluded whole slabs",sum(skipped.values()),sorted(skipped.items()))
    print("remaining slabs",slabs,"outer boxes",len(ledger)-1,"peeling raises floor",improvements)
    print("exact positive sigma entry 1e-3704, retained floor strictly above 1e-3412")
    print("PASS outer cover only. J1 OPEN.")


if __name__=="__main__":
    main()
