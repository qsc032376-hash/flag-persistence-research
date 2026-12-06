from fractions import Fraction as F
from pathlib import Path
import csv
from math import comb

def core_dp(p,b,s):
    # Exact core-only clique-block optimum, plus optimum with s extra edges per B vertex
    # inserted on B activation. 0 -> 2 is the first one-edge block.
    xs=[0]+list(range(2,p+1));ys=[0]+list(range(2,b+1));N=len(ys)
    dp=[0]*N;aug=[0]*N
    for ix,x in enumerate(xs):
        prev_x=xs[ix-1] if ix else 0
        for iy,y in enumerate(ys):
            if ix==iy==0:continue
            L=(p-x)*(b-y);d=-1;v=-1
            if ix:
                cost=comb(x,2)-comb(prev_x,2)
                d=dp[iy]+cost*L;v=aug[iy]+cost*L
            if iy:
                prev_y=ys[iy-1];cost=comb(y,2)-comb(prev_y,2)
                d=max(d,dp[iy-1]+cost*L)
                v=max(v,aug[iy-1]+(cost+s*(y-prev_y))*L)
            dp[iy]=d;aug[iy]=v
    return dp[-1],aug[-1]

p0,p1=F(432,1000),F(433,1000);b0,b1=F(557,1000),F(568,1000)
r=1+F(5,1000)/(p0-F(5,1000));theta=F(9,10)
residual_coefficient=p1*max(0,r*(p1*p1+b1*b1)/2-F(99,100)*p0*b0)
repair_coefficient=2*(F(15,32)-F(1,100))*p0*b0*b0
assert residual_coefficient<F(1,100)
assert repair_coefficient>F(12,100)
print('Uniform residual coefficient upper:',residual_coefficient,float(residual_coefficient))
print('Uniform repair coefficient lower:',repair_coefficient,float(repair_coefficient))
rows=[]
for n in [400,500,1000,1500,2000]:
    p=round(.4325840424700965*n);c=d=e=max(1,n//200);a=p-c;b=n-p-d-e;s=d+e
    # Skip any rounded composition outside the proven interval.
    if not (p0<=F(p,n)<=p1 and b0<=F(b,n)<=b1 and F(c,n)<=F(1,200)):continue
    ratio=F(1)+F(e,a);m=a*d+c*e
    residual=m*max(0,ratio*(comb(p,2)+comb(b,2))-F(99,100)*p*b)
    best,aug=core_dp(p,b,s)
    late_gain=aug-best-F(1,100)*p*b*s*b
    assert late_gain>residual
    rows.append([n,p,b,c,s,best,aug,str(residual),str(late_gain),float(late_gain/n**4),float(residual/n**4)])
with (Path(__file__).parent/'repair.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','p','b','t_count','s','core_opt','augmented_core_opt','residual_upper','repair_lower','repair_normalized','residual_normalized']);w.writerows(rows)
for row in rows:print(row)
print('Exact finite repair certificates:',len(rows))
print('All assertions passed.')
