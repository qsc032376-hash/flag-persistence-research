"""H42. Exact profile upper, signed incident-face grid, two implementations."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("assertions required")
HERE = Path(__file__).resolve().parent
P = HERE.parent / "round-7"
sys.path[:0] = [str(P), str(HERE.parent / "round-4")]
from focus7 import grid, profile, UNIT, BLO
from attachment5 import up
from five_class_certificate import trim, strip, debit, extra, G, S, INF

DOMAINS = [(400,100,k,l,a,5000,d,D)
           for a,d,D,K in [(4996,394,398,221), (4970,360,415,224)]
           for k,l in [(K,18),(18,K)]]


def audit(args):
    """Unbounded integers. Maximize cell increments on parallel edges."""
    n,F,k,l,a,A,d,D = args
    span = G*F*F
    cost = (S*n*n*D+G-1)//G

    def rates(i,j):
        u,v = n-i-1,n-j-1
        c,e = trim(i,l,n),trim(j,k,n)
        r,s = min(S*(i+1),l*c),min(S*(j+1),k*e)
        g,h = strip(j,l,k,u),strip(i,k,l,v)
        f = min(c+e,c+g,e+h,strip(i,k,l,v,2)+strip(j,l,k,u,2))
        # Minimize UV plus each affine dead lower at its cheaper endpoint.
        lines = [(i,v,n-2*k,0),(j,u,n-2*l,0),(i,v,n-k,k*r),
                 (j,u,n-l,l*s),(i,v,n,k*r+cost),(j,u,n,l*s+cost)]
        dead = max([0]+[S*t*m-o for t,_,m,o in lines])
        joint = max(min(S*(m*(t+b)+v0*(1-b))-o for b in (0,1)) for t,v0,m,o in lines)
        p,q = min(v+1,k)*r,min(u+1,l)*s
        H = min(S*(n*n-u*v)-S*n*n*d//G-joint,
                p+l*s+max(l-u,0)*S*(v+1),q+k*r+max(k-v,0)*S*(u+1),
                (u+1)*s+(v+1)*r+(r*s+S-1)//S)
        low = S*((G-D)*n*n-G*(u+1)*(v+1))
        low = (abs(low)//G)*(1 if low>=0 else -1)-1
        px = debit(i,j,A,G-A,n)+extra(i,j,A,G-A,n)
        py = debit(j,i,G-a,a,n)+extra(j,i,G-a,a,n)
        cap = [(m,b) for m,b in [(f,0),(g,p),(h,q)] if m<INF]
        X,Y,Z = [],[],[]
        for w in range(F,0,-1):
            M = w*w*D*n*n
            E = H
            for price,opening in cap:
                E = min(E, opening+(price*M+span-1)//span)
            X.append((48*(A*A*(i+1) if E>=0 else a*a*i)*E-px)*span)
            Y.append((48*((G-a)**2*(j+1) if E>=0 else (G-A)**2*j)*E-py)*span)
            Z.append(-48*n*n*a*(G-a)*d*(2*w-1)*max(dead,low-E))
        return X,Y,Z

    # Attach the four transverse slopes to incoming edges.
    for i in range(n+1):
        if i<n:
            cur = [rates(i,j) for j in range(n)]
        if not i:
            prev = cur
        layer = []
        for j in range(n+1):
            l0,r0 = max(0,j-1),min(n-1,j)
            X = list(map(max,prev[l0][0],prev[r0][0]))
            Y = list(map(max,prev[l0][1],cur[l0][1]))
            Z = list(map(max,prev[l0][2],prev[r0][2],cur[l0][2],cur[r0][2]))
            row = []
            for t in range(F+1):
                lo,hi = max(0,t-1),min(F-1,t)
                scores = []
                if i:
                    scores.append(old[j][t]+max(X[lo],X[hi]))
                if j:
                    scores.append(layer[-1][t]+max(Y[lo],Y[hi]))
                if t:
                    scores.append(row[-1]+Z[t-1])
                row.append(max(scores, default=0))
            layer.append(row)
        old,prev = layer,cur
    return Q(old[n][F],48*n**4*G**3*S*F*F)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--full",action="store_true",help="repeat the four large grids in Python too")
    full = ap.parse_args().full
    guard = "0<k && k<n/2 && 0<l && l<n/2"
    src = (P/"focus7_grid.cpp").read_text()
    assert src.count(guard)==1
    # Caller supplies a proper graph after demotion.
    src = src.replace(guard,"0<k && 25*k<=14*n && 0<l && 25*l<=14*n")
    checks = [(n,5,k,l,4970,5000,360,415) for n in [32,48,80]
              for k,l in [(n//2+1,n//8),(n//8,n//2+1)]]
    with TemporaryDirectory() as folder:
        cpp = Path(folder)/"proper.cpp"
        cpp.write_text(src)
        exe = cpp.with_suffix("")
        subprocess.run(["g++","-std=c++17","-O3",str(cpp),"-o",str(exe)],check=True)
        with subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as sp:
            try:
                for args in checks:
                    assert audit(args)==grid(sp,args)
                values = [grid(sp,args) for args in DOMAINS]
            finally:
                sp.stdin.close()
            assert sp.wait()==0
    print("Both orientations, signed small-grid equality",len(checks),flush=True)
    if full:
        with ProcessPoolExecutor(max_workers=2) as pool:
            assert list(pool.map(audit,DOMAINS)) == values
        print("Independent arbitrary-integer propagation matches every large grid", flush=True)
    for args,psi in zip(DOMAINS,values):
        n,F,k,l,i,j,d,D=args
        a=Q(i,G)
        z=a*(1-a)
        m=Q("0.0394") if i==4996 else Q(".038")
        assert m>=Q(d,G)
        U=Q(ceil(UNIT*(profile(i)-(z*m)**2/2+max(z*psi,psi/4))),UNIT)
        print("clock",*args,"profile",up(profile(i)),"psi",psi,"U",up(U),"gap >=", BLO-U)
        if i==4996:
            assert U<Q(".043221058408698")
        else:
            assert U<Q(".043474")
            K=Q(".56")
            I=((1-a)*Q(D,G))**2/(4*K*(1-K))
            s=Q(".5")-z*(1-Q(D,G))
            assert I<s
            V=U+I*(s-I/2)
            assert V<Q(".043585")<BLO
            print("weighted Mantel",I,"general",up(V),"gap >",BLO-Q(up(V)),
                  "remaining coefficient >=",z*(m-Q(d,G)))
    print("PASS four closed parameter rectangles, all chronological orders")


if __name__=="__main__":
    main()
