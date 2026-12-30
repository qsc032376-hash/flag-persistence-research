"""Degree-probe certificates. Every mesh entry bounds a full closed interval."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import csv
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

half=F(1,2)
H=F('.1997')
M=F('.725')
amin,amax=F('.432584'),F('.432585')
bmin,bmax=1-amax,1-amin
zmax=amax*bmin
assert M>half and M*(1-M)<H
theta=F('.485')
B=F('.04372729422144104836')
low=F('.043725083654649687')
assert low < B


def upper(lines,end):
    """Maximum of a lower envelope of affine edit bounds on [0,end]."""
    points=[F(0),end]
    if min(j for _,j in lines)>=0:
        points=points[1:]
    elif max(j for _,j in lines)<=0:
        points=points[:1]
    else:
        for (i,j),(k,t) in combinations(lines,2):
            if j==t:
                continue
            x=(k-i)/(j-t)
            if points[0]<x<points[1]:
                points.append(x)
    return max((min(i+j*x for i,j in lines),x) for x in points)


def cell(l,r,d,k,gamma,kind):
    # T >= I + J Delta for each line, from a single common pivot.
    u=l*(l-k*max(0,l-theta))-d*(r-2*H)
    bounds=[(u,2*d)]
    if k:
        bounds.append(((u-k*theta*r)/(1-k),2*d/(1-k)))
    if max(i for i,_ in bounds)>min(H,M*r,r*(1-l)):
        return None
    # Unordered crossing lower bounds c*T+b*h.
    choices=[]
    if kind>0:
        choices.append(((amin if kind==1 else bmin)/r,0))
    if kind<2:
        w=(bmin if kind==0 else amin)/(1-l)
        W=min(1,(bmax if kind==0 else amax)/(1-r))
        assert half<w<=W
        b=2*W*(1-W)
        choices.append((w-b,b))
    assert min(c for c,b in choices)>0
    lines=[(H+zmax-2*(c*i+b*H),1+gamma-2*(c*j+b))
           for i,j in bounds for c,b in choices]
    end=min([F(1,4)-H]+[min((H-i)/(j-1),(M*r-i)/j,(r*(1-l)-i)/j) for i,j in bounds])
    assert end>=0
    return upper(lines,end)


def estimate(d,k,gamma,mesh):
    best=(-1,)
    count=0
    assert F('.8')<=d<=F('.88') and 0<=k<1 and 2*d>1
    assert mesh[0][0]==0 and mesh[-1][1]==M
    prev=F(0)
    for x,y,n in mesh:
        assert x==prev<y and n>0
        prev=y
        for i in range(n):
            l=x+(y-x)*i/n
            r=x+(y-x)*(i+1)/n
            for kind,(lo,hi) in enumerate([(0,amax),(amin,bmax),(bmin,M)]):
                if l>hi or r<lo:
                    continue
                ans=cell(max(l,lo),min(r,hi),d,k,gamma,kind)
                if ans is None:
                    continue
                count+=1
                best=max(best,(*ans,kind,max(l,lo),min(r,hi)))
    assert count>0
    return (best[0],d,k,gamma,count,*best[1:])


def main():
    gamma=F('1.6')
    small=[(F(0),M,1450)]
    # Independent exact tables of trial d's. Trial rankings concern certificate
    # uppers on this specific mesh and family, not optimality among all probes.
    out=[]
    for k,g in [(0,F(1)),(F('.2'),gamma)]:
        rows=[estimate(F(i,200),k,g,small) for i in range(160,177)]
        print("coarse k,g",k,g,"best",*min(rows),flush=True)
        out.extend(('coarse',*result) for result in rows)
    fine=[(F(0),M,14500)]
    fine2=[(F(0),F('.25'),250),(F('.25'),F('.35'),10000),
           (F('.35'),F('.47'),1200),(F('.47'),F('.51'),4000),
           (F('.51'),M,2150)]
    for k,g,grid in [(0,F(1),fine),(F('.2'),gamma,fine2)]:
        d=min(row[1:] for row in out if row[0]=='coarse' and row[3]==k)[1]
        ans=estimate(d,k,g,grid)
        out.append(('fine',*ans))
        print("fine",*ans,"ceiling 1e-9",-(-ans[0]*10**9//1),flush=True)
    assert out[-1][1]<F(".147588")
    print("low-density margin",B-low)
    from io import StringIO
    fp=StringIO()
    writer=csv.writer(fp,lineterminator="\n")
    writer.writerow(("mesh","upper","d","k","gamma","kept","Delta","orientation","left","right","ceiling_1e9"))
    for row in out:
        writer.writerow((*row,-(-row[1]*10**9//1)))
    target=Path(__file__).with_name('pivot_optimization.csv')
    if sys.argv[1:]==['--write']:
        target.write_text(fp.getvalue())
    else:
        assert not sys.argv[1:] and target.read_text()==fp.getvalue()
    print("PASS",len(out),"rational pivot rows")


if __name__=='__main__':
    main()
