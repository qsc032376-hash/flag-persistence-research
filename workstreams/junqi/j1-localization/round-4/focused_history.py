"""Focused combination of M20 with the 3/4 supports of E6 Levels.
Adapted from e6-chain/levels/verify.py. Reuse its thresholds and cover floors.
"""
from pathlib import Path
import runpy
from fractions import Fraction as F
from math import isqrt
from bisect import bisect_left
from itertools import accumulate

levels=runpy.run_path(str(Path(__file__).resolve().parents[2]/'e6-chain/levels/verify.py'))
S,U,DEN,thresholds,floors=(levels[k] for k in ('S','U','DEN','thresholds','floors'))
if not __debug__:
    raise RuntimeError('assertions required')


def moments(n, lo, hi, b):
    cost, half = [0]*n, [0]*n
    # M20 tangent on the last .03 of surviving mass.
    for i in range(1,n):
        if 100*i*hi <= 3*n*U:
            assert not b[i]
            cost[i] = 2592*S//10000-(4*S*i*lo//(n*U))
            half[i] = (2*S*i*hi+n*U-1)//(n*U)
            assert 100*half[i]<=6*S and half[i]*1000*n*U<=2002*S*i*lo
            assert 1392*S <= 10000*cost[i] <= 2592*S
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
            num = h*(8*totals[i]-2*totals[b[i]]-8*i*half[i])
            den = 8*(nu*S-h*B-(4*h*i*S if cost[i] else 0))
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
            q = 8*inv[j]-2*inv[k]
            a[j] = isqrt(8*mass*S*S//(q+8*(n-j)))
            assert (a[j]+2)**2*q>=8*mass*S*S
    assert z[0]==0<z[1] and z==sorted(z) and z[-1]<=S//2
    assert 49*min(a[1:])**2*(6 if b[-1] else 8)>=32*S*S
    assert 3*min(a[1:]) >= S
    for i in range(1,n):
        if cost[i]:
            assert half[i] <= z[i] <= 15*S//100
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
        A = 8*totals[i]-2*totals[b[i]]-8*i*half[i]
        intercept = 2*A*S//Z + 8*B-(16*i-2*b[i])*S
        neg = (A+16*i)*S*S//(Z*Z)+1+8*B
        if cost[i]:
            intercept += 8*144*i*S//100-(8*B*cost[i]+S-1)//S
            neg += 32*i*S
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


def verify():
    return bound(100000,240070,240130,F('.007576368'))


if __name__=='__main__':
    verify()
