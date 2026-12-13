"""Replay the canonical structural certificate on predetermined closed intervals."""
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parent
S = 10**9
U = S*S
FLOOR = 194594679839980000
GATE = Q(U, 10**3704)
HASH = {"global":"651126e158cfe998f75b89461a34b84821d36d7338e1816c77fb6fb884bb0248",
        "focused":"06f6d7119adcae414e174fa8fd36a351c464b0948144c754c8f2d512cb9c87dd"}
def chart(name):
    file = BASE.parent / (name+".chart.txt")
    assert sha256(file.read_bytes()).hexdigest() == HASH[name]
    return [list(map(int, r.split())) for r in file.read_text().splitlines()[1:]]

def ceildiv(x,y):
    return -(-x//y)

def interval(a, A, h, upper, low, high, s, t):
    # p in [a,A], scale S. All edge and triple fractions have scale U.
    if A*S < 2*h or upper < h:
        return "degree"
    b, B = S-A, S-a
    m = min(a*B, A*b)
    j = max(a, min(A, S//2))
    M = j*(S-j)
    d = max(low, m-A*A)
    D = min(high, M, 2*(M-h), ceildiv((M-h)*S,a), M-h+ceildiv(t*S,a))
    H = min(upper, M, A*S//2)
    rad = m*m-4*(max(A,B)+B)*t*S
    if rad>0 and 2*D<=m:
        D=min(D,ceildiv(m-isqrt(rad),2))
    for _ in range(3):
        H = min(H, M-d//2, M-a*d//S, M-d+ceildiv(B*B,4))
        if H<h or D<d:
            return "capacity"
        d = max(d, m-H, isqrt(max(0, m*(m-H)-max(A,B)*t*S)))
        if D<d:
            return "mixed"
        i = max(0, h+d-M)
        if 4*i>B*B:
            return "Mantel"
        g = min(A, (B+isqrt(B*B-4*i)+2)//2)
        if (a-b)*i>g*(2*(M-h)-d):
            return "residual"
        if a>b:
            H=min(H, M-d+ceildiv(g*d,2*g+a-b))
    if H<h:
        return "degree"
    gap = max(0, m*S-2*A*H-D*S, d*S+2*a*h-M*S, (2*a-S)*h)
    V = (h-s)*U-4*h*h
    if V*M<gap*gap:
        return "variance"
    # Upper bounds for the degrees on A and B, summed with their actual masses.
    if min((S-2*A)*h, (S-2*A)*H)+(A-g)*max(0, m-D)>t*S:
        return "degree-squares"
    return None

def slices(row,threshold,steps):
    x,y,k,s,d,P,K = row
    assert x+y==15 and P==K==0
    for orientation in (x,y):
        for j in range(steps):
            a = S*(orientation*steps+j)//(16*steps)
            A = (S*(orientation*steps+j+1)+16*steps-1)//(16*steps)
            yield interval(a,A,max(k*U//32,FLOOR,threshold*S),(k+1)*U//32,
                           d*U//32,(d+1)*U//32,max(GATE,s*U//128),(s+1)*U//128)

def rational_witnesses():
    data = {}
    for line in (BASE/"witnesses.txt").read_text().splitlines()[1:]:
        key, *values = map(int,line.split())
        assert key not in data and min(values)>=0
        p,z,u,v,a1,a2,r,t = [Q(w,10000) for w in values]
        assert z>0 and p+z+u+v+t==1 and r<=1 and a1+a2<=p
        a0 = p-a1-a2
        d0 = z+t*r
        degree_table = [(a0,d0),(a1,d0+u),(a2,d0+v),(z,p),
                        (u,a1+v),(v,a2+u),(t,r*p)]
        assert max(f for mass,f in degree_table if mass>0)==p
        c = p*d0+a1*u+a2*v
        h = c+u*v
        assert sum(mass*f for mass,f in degree_table)==2*h
        sigma = h-sum(mass*f*f for mass,f in degree_table)
        data[key] = (p,h,sigma,p*(1-p)-c)
    assert len(data)==64
    # K_8,8 minus one perfect matching.
    p = Q(7,16)
    data[44] = (p,p/2,p/2-p*p,p*(1-p)-p*p)
    return data


def replay():
    raw = json.loads((BASE/"bounds.json").read_text())
    rows = chart("global")
    assert len(rows)==len(raw["global"])==76
    assert len(raw["focused"])==3
    for row,item in zip(chart("focused"),raw["focused"],strict=True):
        assert item=={"row":row,"status":"OPEN","h_upper":"24013/100000"}
    print("Focused rows copied only, all OPEN.")
    witnesses = rational_witnesses()
    # The limiting four-class path has p=1/2, r+s=1/2 and r*s=1/32.
    p, i = Q(1,2),Q(1,32)
    assert p*p>4*i
    for key in (71,74):
        h = p*p-i
        sigma = h-p**3-(p**3-3*p*i)
        witnesses[key] = (p,h,sigma,2*i)
    excluded = []
    improved = 0
    for j,(row,item) in enumerate(zip(rows,raw["global"],strict=True),1):
        assert item["row"]==row
        x,y,k,s,d,_,_ = row
        upper = Q(item["h_upper"])
        if item["status"]=="IMPOSSIBLE":
            assert upper==0 and j not in witnesses
            assert all(slices(row,0,512)),j
            excluded.append(j)
            continue
        assert item["status"]=="OPEN" and j in witnesses
        p,h,sigma,D = witnesses[j]
        assert h>Q("0.19459467983998") and sigma>Q(1,10**3704)
        assert x<=16*min(p,1-p)<=x+1 and y<=16*max(p,1-p)<=y+1
        assert k<=32*h<=k+1 and s<=128*sigma<=s+1 and d<=32*D<=d+1
        assert h<=upper<=Q(k+1,32),(j,h,upper)
        improved+=int(upper<Q(k+1,32))
        if j==44:
            assert upper==Q(7,32)
            # Exclude the orientation p>=9/16. For p<=7/16 use 2h<=p.
            assert all(list(slices(row,0,512))[512:])
            continue
        r = Q(x+1,16)
        if upper >= min(Q(k+1,32), r*(1-r)-Q(d,64)):
            continue
        assert (upper*S).denominator==1
        assert all(slices(row,int(upper*S),512)), j
    assert len(witnesses)+len(excluded)==76
    print("Global closed rows excluded above the exact density floor:",excluded)
    print("Graph witnesses:",len(witnesses)-2,"finite and 2 limiting.")
    print("Strictly improved h bounds relative to the input h bin:",improved)
    print("All structural comparisons passed.")


if __name__=="__main__":
    if not __debug__ or len(sys.argv)!=1:
        raise SystemExit("Run python3 -BS verify.py with assertions enabled")
    replay()
