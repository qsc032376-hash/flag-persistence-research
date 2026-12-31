"""H46. Exact mixed-color charges, dynamic hole stock and crossing reserve."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import ceil
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("assertions required")
P = Path(__file__).resolve().parent.parent / "round-7"
sys.path.insert(0, str(P))
from focus7 import grid, profile, UNIT, BLO, BHI, G

# tag, k, l, aspect lower, relative omission lower, method, strict upper
BOXES = [
    ("A", 240, 20, 4970, 380, "stock", ".043690"),
    ("B", 260, 18, 4970, 380, "stock", ".043705"),
    ("C", 280, 18, 4996, 394, "stock", ".043709"),
    ("P", 272, 18, 4996, 394, "reserve", ".043682"),
]


def exact(value):
    return "0."+str(ceil(value*UNIT)).zfill(15)


def replace(s, old, new):
    assert s.count(old) == 1
    return s.replace(old, new)


def source():
    src = (P/"focus7_grid.cpp").read_text()
    src = replace(src, "k<n/2 && 0<l && l<n/2", "10*k<=7*n && 0<l && 10*l<=7*n")
    src = replace(src, "ll n,F,k,l,a,A,d,D;", "ll n,F,k,l,a,A,d,D,mode;")
    src = replace(src, ">>d.d>>d.D)", ">>d.d>>d.D>>d.mode)")
    src = replace(src, "wide(n)*n*a*B*d;", "wide(n)*n*a*B*(mode==2 ? d*19/20 : d);")
    src = replace(src, "r0[j*F+t]={", """
            const ll originalE=E;
            if(mode==1) E+=up(wide(12)*M*S*D*(F-t)*(F-t),10*span*span);
            r0[j*F+t]={""")
    return replace(src, "max(W,low-E)", "max(W,low-originalE)")


def boxes(sp):
    for tag, k, l, i, d, method, top in BOXES:
        K, L = Q(k,400), Q(l,400)
        a, low, high = Q(i,G), Q(d,G), Q(415,G)
        z = a*(1-a)
        R = (1-a)/(4*a*K*(1-K))
        I = ((1-a)*high)**2/(4*K*(1-K))
        assert Q(1,2) < K <= Q(".7") and high <= L < Q(1,2)
        H = z*(1-high)
        assert I < Q(".5")-2*H
        if method == "stock":
            assert R <= Q(6,5)
            add = Q(6,5)*high**3/48
            mode = 1
        else:
            assert L*(1-a)/a <= Q(1,20)
            add = I*(Q(".5")-2*H-I/2)
            mode = 2
        print(tag, method, "profile", exact(profile(i)), "I cap", I, "add", add)
        for k1,l1 in [(k,l),(l,k)]:
            args = 400,100,k1,l1,i,5000,d,415
            def whole(psi):
                return profile(i)-(z*low)**2/2+max(z*psi,psi/4)
            psi = grid(sp, (*args,mode))
            U = Q(exact(whole(psi)+add))
            assert U < Q(top) < BLO
            print("grid", *args, mode, "psi", psi, "U", exact(U), "margin >", BLO-U, flush=True)
            if tag=="C" and k1==k:
                base = grid(sp, (*args,0))
                static = whole(base)+I*(Q(".5")-H-I/2)
                assert static > BHI and base < psi
                print("constant-stock comparison upper",exact(static),"above benchmark")


def examples():
    h,x,y,d = map(Q,(".2401",".016",".020",".161"))
    for p in (Q(".4999"),Q(".5001")):
        a,b=1-p,p
        u=b-d
        H=h-x*y
        g=H/b
        m=a-x-y
        M=b*m-H+x*d+y*u
        s0=h-x*(d+y)**2-y*(u+x)**2-b*g**2-m*b*b+2*b*M
        r=M*M/(s0-Q(".00761"))
        j=b-M/r
        assert 0<r<m and M==d*(a-y-g)+u*(a-x-g)
        assert 0<a-y-g<r and 0<a-x-g<r
        rows=[(x,d+y),(y,u+x),(r,j),(m-r,b),(b,g)]
        assert sum(q for q,f in rows)==1 and sum(q*f for q,f in rows)==2*h
        assert h-sum(q*f*f for q,f in rows)==Q(".00761")
        assert max(f for q,f in rows)==b and min(g,j)>Q(".44")
        assert Q(".4996")<=a<=Q(".5004")
        D=a*b-H
        assert Q(".0394")<D/(a*b)<Q(".0415") and D<Q(1,64)
        assert max(1-d/b,1-u/b,1-j/b)<Q(".68") and 1-g/a<Q(".045")
        assert x*y<min(D/2,a*D,a*a/4)
        assert Q(".10")<d+y<u+x<Q(".416") and x+y>Q(".035")
        assert d+y<min(Q(".44")*Q(".497"),Q(".94")*Q(".220"))
        print("Focus", "L1L" if p<Q(".5") else "H1L", "p",p,"sigma",Q(".00761"),
              "I",x*y,"r",r,"ordinary degree",j,"kappa",D/(a*b))


def controls():
    # A pentagon and a pentagon with a duplicate endpoint.
    # Integer time units. First death after inserting the t-th edge.
    for m in (3,4):
        A,B=range(m),range(m,m+2)
        M={(0,i) for i in range(1,m-1)}
        G0={(0,m),(m-1,m),(m-1,m+1)} | {(i,m+1) for i in range(1,m-1)}
        W=M|G0
        V=range(m+2)
        holes=set(combinations(V,2))-W
        runs=shared=0
        for order in permutations(holes):
            time={(i,j):t for t,e in enumerate(order,1) for i,j in (e,e[::-1])}
            def b(x,y):
                return time.get((x,y),0)
            D={(x,y):min(max(b(x,z),b(y,z)) for z in V if z!=x and z!=y) for x,y in W}
            load={}
            for x,y in M:
                for z in B:
                    i=max((x,y),key=lambda w:b(w,z))
                    assert b(i,z)>=D[x,y]>0
                    load[i,z]=load.get((i,z),0)+1
            assert sum(load.values())==2*len(M)
            assert max(load.values())<=m-2
            shared+=max(load.values())>1
            for t in range(len(order)+1):
                live=sum(D[g]>t for g in M)
                # Here k=1/2. The stock bound is live <= (remaining/2)^2.
                remaining=sum(b(i,j)>t for i in A for j in B)
                assert 4*live<=remaining**2
            runs+=1
        assert (m==4)==(shared==runs)
        print("labelled histories",runs,"shared receipts",shared)


if __name__=="__main__":
    examples()
    controls()
    with TemporaryDirectory() as folder:
        cpp=Path(folder)/"odd.cpp"
        cpp.write_text(source())
        exe=cpp.with_suffix("")
        subprocess.run(["g++","-O3","-std=c++17",str(cpp),"-o",str(exe)],check=True)
        with subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as sp:
            try:
                boxes(sp)
            finally:
                sp.stdin.close()
            assert sp.wait()==0
    print("PASS H46 stock, reserve, both orientations and shared witnesses")
