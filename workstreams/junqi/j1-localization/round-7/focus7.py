"""H37 selective deletion. Python 3.10+, GNU C++17, no numerical libraries."""
from pathlib import Path
from fractions import Fraction as Q
from math import ceil
from functools import lru_cache
from tempfile import TemporaryDirectory
import subprocess
import sys
import csv
import io
import hashlib

if not __debug__:
    raise RuntimeError("assertions required")

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'round-6'))
from focus6 import jets, BLO, BHI, L, H, vmin, vmax, G

UNIT = 10**15
v = Q(1001,1000)
GAP = Q(1,10**10)

@lru_cache(None)
def profile(a):
    assert 4326<=a<=5000
    return Q(ceil(UNIT*jets(Q(a,G))[0].hi), UNIT)


def grid(program, args):
    print(*args, file=program.stdin, flush=True)
    m,n = map(int,program.stdout.readline().split())
    assert n==48*args[0]**4*G**3*10**7*args[1]**2
    return Q(m,n)


class Case:
    def __init__(self,name,p,t,E):
        self.name=name
        self.p,self.t,self.E=p,t,E
        self.c=1-E
        assert Q('.4')<t<2*L and 0<E<=Q('.04') and p>=Q('.5')
        assert (t-E)/self.c>Q('.4') and L*(2-E)>t
        self.delta=max(Q(0),(vmin-(p-2*L)*(2*H-t))/p)
        assert L+self.delta<t
        assert 2*Q('.25')*(2*L)*v < 12*BLO and v> (1+(v-1)*E)**4
        self.amin=(L-E*t+self.delta)/(p*self.c)
        assert Q('.433')<self.amin<Q('.5')
        self.dom=int(G*self.amin),5000,0,ceil(G*(1-4*(L+self.delta)))

    def constraints(self,dom):
        i,j,m,n=dom
        a,A,d,D=(Q(x,G) for x in dom)
        z,Z=a*(1-a),A*(1-A)
        lam_min=max(L+self.delta,z*(1-D))
        lam_max=min(Z*(1-d),self.p*A/self.c)
        if lam_min>lam_max or (1-A)*(1-D)*self.c>self.p:
            return ("PIVOT",)
        t=self.c**2
        miss=max(0,t*(lam_min-H)-self.E**2*(Q('.25')-L))
        amount=max(self.c**2*lam_min,L-self.t*self.E+self.delta)
        shift=max(0,(1-A)*amount-A*H)
        if miss**2/(self.E*self.c)+shift**2/Z>vmax:
            return ("MOMENT",)
        return ("GRID",lam_max,z,Z)

    def rates(self,dom,N):
        i,j,m,n=dom
        r=(self.t-self.E)/self.c
        k=ceil(N*(1-r/(1-Q(i,G))))
        l=ceil(N*(1-r/Q(j,G)))
        l=max(l,ceil(Q(n*N,G)))
        assert n*N<=min(k,l)*G
        return N,N//4,k,l,i,j,m,n

    def verdict(self,dom,raw):
        _,lam_max,z,Z=self.constraints(dom)
        U=profile(dom[0])-(z*Q(dom[2],G))**2/2+max(z*raw,Z*raw)
        U=Q(ceil(UNIT*U),UNIT)
        P=max(0,L-self.c**2*lam_max)
        delta=((v-(1+(v-1)*self.E)**4)*BLO-(v-1)*self.c**4*U)/v+(v-1)*P**2/2
        return U,delta

    @staticmethod
    def split(dom,dir):
        i,j,m,n=dom
        if dir==0:
            r=(i+j)//2
            assert i<r<j
            return (i,r,m,n),(r,j,m,n)
        r=(m+n)//2
        assert m<r<n
        return (i,j,m,r),(i,j,r,n)


def check_tree(case, rows):
    """Consume the recorded leaves. Splitting is deterministic, no choice of rates."""
    leaves=[]

    def visit(box):
        assert rows
        row=rows[0]
        assert row[0]==case.name and len(row)==9
        if tuple(map(int,row[1:5]))==box:
            leaves.append((box,*row[5:]))
            rows.pop(0)
            return
        i,j,d,D=box
        for child in case.split(box,int(D-d>=2*(j-i))):
            visit(child)
    visit(case.dom)
    return leaves


def verify(case, rows, program):
    leaves=check_tree(case,rows)
    count={"PIVOT":0,"MOMENT":0,"GRID":0}
    gaps=[]
    uppers=[]
    for box,tag,psi,u,w in leaves:
        reason=case.constraints(box)[0]
        count[reason]+=1
        if reason!="GRID":
            assert tag==reason and psi==u==w==""
            continue
        N=int(tag)
        assert 4<=N<=512 and N%4==0
        raw=grid(program,case.rates(box,N))
        U,gap=case.verdict(box,raw)
        assert (raw,U,gap)==(Q(psi),Q(u),Q(w))
        assert U<BLO and gap>GAP
        gaps.append(gap)
        uppers.append(U)
    print(case.name,'domain',*case.dom,'bonus',case.delta,'counts',count)
    print('  maximum normalized core upper',max(uppers),'minimum C gap',min(gaps),flush=True)


def controls(program, sample, rows):
    from focus6 import envelope
    for N,F,k,l in [(12,3,1,2),(16,7,3,3),(28,12,7,4),(36,9,5,7)]:
        a=(N,F,k,l,4600,5000,20,350)
        assert grid(program,a)>=envelope(*a,k,l,1,1,l)
    try:
        check_tree(sample,rows[1:])
    except AssertionError:
        pass
    else:
        raise AssertionError("missed omitted leaf")
    # Explicit machine ranges, including the negative sentinel.
    n,F,S=512,160,10**7
    den=48*n**4*G**3*S*F**2
    assert 20*den<2**125 and 4*10**17<2**63
    assert 200*G**2*n**3 < 2**63
    assert 4*G*n*n*S < 2**63 and S**2*n**2 < 2**127
    assert (4*n*S)*n**2<10**17
    print("controls OK: 4 comparisons to R5, omitted-leaf rejection, machine bounds")


def sparse(program):
    e,d=Q('.010'),Q('.14')
    c=1-e
    psi=grid(program,(208,52,80,9,4950,5000,300,350))
    z=Q('.495')*Q('.505')
    U=profile(4950)+max(z*psi,psi/4)-(z*Q('.030'))**2/2
    U=Q(ceil(UNIT*U),UNIT)
    W=(1-Q('.495')/2)/4-z*Q('.03')/2+d*(Q('.5')-z*(1-Q('.035')))
    assert 4*U<W<Q(1,3)
    Y=c**4*U+e*c**3*W+(1-c**4-4*e*c**3)/12
    print('sparse potential',psi,'retained',U,'one-root',W,'upper x1e15',ceil(UNIT*Y))
    assert Y<Q('.043644')<BLO


def main():
    profiles=[(532,440,14),(510,440,25),(501,430,30),(501,416,24)]
    cases=[Case(f"{p}{t}{e}",Q(p,1000),Q(t,1000),Q(e,1000)) for p,t,e in profiles]
    raw=(HERE/"certificates/focus7_cells.csv").read_bytes()
    print("sha256",hashlib.sha256(raw).hexdigest())
    rows=list(csv.reader(io.StringIO(raw.decode("ascii"))))
    assert rows.pop(0)=="profile a A d D test potential core_upper gap".split()
    with TemporaryDirectory() as work:
        engine=Path(work)/'grid'
        subprocess.run(["g++","-std=c++17","-O3",str(HERE/"focus7_grid.cpp"),"-o",str(engine)],check=True)
        with subprocess.Popen([str(engine)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                              text=True) as program:
            try:
                controls(program,cases[0],rows)
                sparse(program)
                for case in cases:
                    verify(case,rows,program)
                assert not rows
            finally:
                program.stdin.close()
            assert program.wait()==0
    print('H37 four closed global subdomains, gaps >',GAP)


if __name__=='__main__':
    main()
