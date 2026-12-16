"""Directed integer replay of supporting planes on a triangular array."""
from fractions import Fraction as F
from math import isqrt
from bisect import bisect_left
from itertools import accumulate

if not __debug__:
    raise RuntimeError("enable assertions")
S = 10**13
U = 10**6
DEN = 10**18
BASE = F(".04372729422144104836")
# Threshold for the 5/8 coefficient. Nodes at .72,.74,...,1 in rank units.
CURVE = (0,13,61,143,261,416,609,842,1115,1430,1789,2194,2650,3162,3740)


def thresholds(n, h):
    if h < 236000:
        return [0]*n
    factor = min(10000, 10000-((250000-h)*2)//10)
    b = [0]*n
    for i in range(n):
        j, r = divmod(50*i,n)
        if j>=36:
            m = j-36
            b[i] = ((n-r)*CURVE[m]+r*CURVE[m+1])*factor//10**8
    assert b==sorted(b) and all(0<=v<=i for i,v in enumerate(b))
    return b


def floors(n, lo, sigma):
    # Universal vertex cover and optional variance lower bounds, rounded down.
    assert lo>=190000
    v = F(lo,U)-4*F(lo,U)**2-sigma
    assert v>=0
    err = isqrt(int(v*S*S//1))+1
    bounds = [0]
    for i in range(1,n):
        inv = (S-isqrt((S*S*(n*U-4*i*lo))//(n*U))-1)//2
        var = i*S//(2*n)-(err*U+4*lo-1)//(4*lo)
        bounds.append(max(0,inv,var))
    return bounds


def moments(n, lo, hi, b):
    cost, half = [0]*n, [0]*n
    # Fixed D=2/5, gamma=1 on the last .05 of surviving mass.
    for i in range(1,n):
        if 20*i*hi <= n*U:
            assert not b[i]
            cost[i] = 2*S//25-(S*i*lo//(n*U))
            half[i] = (S*i*hi+2*n*U-1)//(2*n*U)
            assert half[i]<=S//40 and half[i]*100*n*U <= 51*S*i*lo
    assert all(cost[i]>=cost[i+1] for i in range(1,n-1))
    return cost, half


def references(n, h, b, lower, cost, half):
    # Fixed rational construction of Z. Only the final monotonicity and
    # range matter to the proof. The loop does not test a target score.
    a = [0]+[45*S//100]*(n-1)
    nu = n*U
    starts = [bisect_left(b,j) for j in range(n)]
    for _ in range(7):
        totals = list(accumulate(a))
        z = [0]
        B = 0
        for i in range(1,n):
            B += S*S//a[i]
            num = h*(8*totals[i]-3*totals[b[i]]-8*i*half[i])
            den = 8*(nu*S-h*B-(h*i*S if cost[i] else 0))
            assert den>0
            arg = isqrt(num*S*S//den)
            z.append(max(lower[i],min(S//2,arg),z[-1]))
        # Suffix sums of c/Z and 1-Z, preserving all columns.
        inv = [0]*(n+1)
        mass = 0
        for j in range(n-1,0,-1):
            mass += S-z[j]-cost[j]
            inv[j] = inv[j+1]+S*S//z[j]
            k = starts[j]
            assert k>=j
            q = 8*inv[j]-3*inv[k]
            a[j] = isqrt(8*mass*S*S//(q+8*(n-j)))
            assert (a[j]+2)**2*q>=8*mass*S*S
    assert z[0]==0<z[1] and z==sorted(z) and z[-1]<=S//2
    assert 49*min(a[1:])**2*(5 if b[-1] else 8)>=32*S*S
    assert 3*min(a[1:]) >= S
    for i in range(1,n):
        if cost[i]:
            assert 2*half[i] <= z[i] <= 18*S//100
    return a,z


def bound(n,lo,hi,sigma=F(0)):
    assert 190000<=lo<hi<=250000
    b = thresholds(n,hi)
    low = floors(n,lo,sigma)
    cost,half = moments(n,lo,hi,b)
    a,z = references(n,(lo+hi)//2,b,low,cost,half)
    totals = list(accumulate(a))
    B = 0
    sums = [0,0]
    nu=8*n*U
    for i in range(1,n):
        Z = z[i]
        B += S*S//(a[i]+2)
        A = 8*totals[i]-3*totals[b[i]]-8*i*half[i]
        intercept = 2*A*S//Z + 8*B-(16*i-3*b[i])*S
        neg = (A+16*i)*S*S//(Z*Z)+1+8*B
        if cost[i]:
            intercept += 16*i*S//5-(8*B*cost[i]+S-1)//S
            neg += 8*i*S
        for j,h in enumerate((lo,hi)):
            grad = S*nu-h*neg
            at = low[i] if grad>=0 else S//2
            value = grad*at//S
            # Quadratic remainder >= (1/16)*(z-Z)^2/Z per unit of mass.
            value = max(value, (grad*Z//S) - (4*grad**2*Z//(S*S*8*i*h)+1))
            sums[j] += h*intercept+value
    d,e = (F(x,n*S*nu) for x in sums)
    left,right = F(lo,U),F(hi,U)
    slope = (e-d)/(right-left)
    c = 1-d+left*slope
    def score(x):
        return x*(c-(1+slope)*x)/2
    values = [score(left), score(right)]
    if 1+slope>0:
        mid = c/(2*(1+slope))
        if left<mid<right:
            values.append(score(mid))
    top = -(-max(values)*DEN//1)
    print(lo,hi,sigma,n,min(a[1:]),z[-1],*sums,top,flush=True)
    return F(top,DEN)


def replay():
    # All intervals closed. The density slack below .19 is handled statically.
    print('GLOBAL')
    pts = [190000,193000,195000,197000,198500,199000,199300,199390,199500,199600,199700,200000,
           201000,201547,202000,203000,204500,206200,208000,210300,212200,
           213400,214850,216800,218750,220000,222000,224000,226000,228000,
           230000,232000,234000,235000,236000,237000,238000,239000,240000]
    pts += list(range(240500,250001,500))
    results = []
    for l,r in zip(pts,pts[1:]):
        n = 24000 if r>=240000 or 198500<=r<=199700 else 12000
        results.append(bound(n,l,r))
    print('BAND')
    band = [bound(20000,k,k+150,F(31,800)) for k in range(199700,202050,150)]
    assert F(202100,U)-4*F(202100,U)**2<F(31,800)
    print('HIGH')
    high = [bound(16000,k,k+200,F(5,128)) for k in range(199300,201600,200)]
    assert F(201700,U)-4*F(201700,U)**2<F(5,128)
    print('FOCUS')
    focus = bound(32000,240070,240130,F('.007576368'))
    print('unrestricted',max(results))
    low = max(results[:pts.index(199700)])
    print('low',low)
    print('band',max(band))
    print('high',max(high))
    print('focus',focus)
    assert max(low,max(band),max(high))<BASE
    assert max(results)<F('.044978') and focus<F('.044947')


if __name__=='__main__':
    replay()
