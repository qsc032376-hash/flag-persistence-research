"""H47. Exact shared-strip clocks and a seven-rank global certificate."""
from fractions import Fraction as Q
from itertools import product
from math import ceil
from pathlib import Path
import inspect
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("assertions required")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round-8"))
import joint8
from joint8 import G, P, BLO, profile, grid, up
from attachment5 import prove_cells, root, retreat


def change(source, left, right):
    assert source.count(left) == 1
    return source.replace(left, right)


def checker_source():
    # Input is a proper cut. Extend the actual fill path back to budget D.
    src = (P/"focus7_grid.cpp").read_text()
    src = change(src, "0<k && k<n/2 && 0<l && l<n/2",
                 "0<k && 4*k<=3*n && 0<l && 4*l<=3*n")
    src = change(src, "n*a*B*d;", "n*a*B*D;")
    return change(src, "if(f<INF)", """if(U>2*l)E=min(E,P+up(wide(l)*S*M,(U-l)*span));
            if(V>2*k)E=min(E,Q+up(wide(k)*S*M,(V-k)*span));
            if(f<INF)""")


def python_checker():
    # R8's separate arbitrary-integer implementation has a different update order.
    src = change(inspect.getsource(joint8.audit), "*d*(2*w-1)", "*D*(2*w-1)")
    src = change(src, "E = H", """E = H
            if u>2*l:
                E = min(E, p+(l*S*M+(u-l)*span-1)//((u-l)*span))
            if v>2*k:
                E = min(E, q+(k*S*M+(v-k)*span-1)//((v-k)*span))""")
    env = vars(joint8).copy()
    exec(src, env)
    return env["audit"]


def main():
    slow = python_checker()
    with TemporaryDirectory() as folder:
        cpp = Path(folder)/"shared.cpp"
        cpp.write_text(checker_source())
        exe = cpp.with_suffix("")
        subprocess.run(["g++","-std=c++17","-O3",str(cpp),"-o",str(exe)],check=True)
        with subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as sp:
            try:
                for n in (24,40,60):
                    for k,l in ((3*n//4,n//10),(n//10,3*n//4)):
                        args = (n,7,k,l,4919,5000,0 if n==24 else 94,400)
                        assert grid(sp,args)==slow(args)
                print("Six signed cross-checks including both orientations and d=0.")
                def upper(args):
                    psi = grid(sp,args)
                    if "--full" in sys.argv:
                        assert slow(args)==psi
                    a,A,d,_ = (Q(t,G) for t in args[4:])
                    z,Z = a*(1-a), A*(1-A)
                    U = Q(up(profile(args[4])-(z*d)**2/2+max(z*psi,Z*psi)))
                    print("cell",*args,"psi",psi,"U",up(U),flush=True)
                    return U
                global_ranks(upper)
                all_orders(upper)
                witnesses()
            finally:
                sp.stdin.close()
            assert sp.wait()==0
    print("PASS H47. All-order and global exclusions kept separate.")


a0, a1, h0, h1, cap = map(Q, (".4996",".5004",".24007",".24013",".045"))
assert a1==1-a0 and 1-4*h0<Q(".040")


def global_ranks(upper):
    ranks = [(12,65),(18,60),(23,55),(27,50),(30,45),(33,40),(37,30)]
    v = Q("1.001")
    total = prev = Q(0)
    oldk = Q(1)
    gaps = []
    for r,j in ranks:
        e,k = Q(r,1000), Q(j,100)
        assert prev<e<a0 and 0<k<oldk
        total += (e-prev)*k
        prev, oldk = e,k
        c = 1-e
        a,A = (a0-e)/c,(a1-e)/c
        assert a<A<Q(1,2)
        l = cap*a0/(a0-e)
        n = 480
        args = (n,120,ceil(k*n),ceil(l*n),int(G*a),ceil(G*A),0,400)
        U = upper(args)
        coeff = v-(1+(v-1)*e)**4
        gap = (coeff*BLO-(v-1)*c**4*U)/v
        assert coeff>0 and gap>Q("0.000000005")
        gaps.append(gap)
        print("rank",e,"cap",k,"cumulative omission lower",total,"global gap >=",gap)
    assert total==Q(".0199")>a1*(1-4*h0)==Q(".019875888")
    print("global minimum gap >=",min(gaps),"disjoint-band margin",total-a1*(1-4*h0))


def all_orders(upper):
    assert 1-h1/(a0*a1)>Q(".0394") and 1-4*h0<Q(".0398")
    n = 504
    K,L = ceil(Q(".75")*n),ceil(cap*n)
    for k,l in ((K,L),(L,K)):
        U = upper((n,126,k,l,4996,5000,394,398))
        assert U<Q(".043649")<BLO

    a,k,l,m,M,d,E = map(Q,(".4919",".45",".0464",".0094",".040",".27942",".015"))
    b,c = 1-a,1-E
    start = Q(".012")
    assert (a0-E)/c>=a and (a1-start)/(1-start)<=Q(".4944")
    assert cap*a0/(a0-E)<=l and Q(".55")*a1/c<=d
    assert 4*(a0*a1-h1-a1*E)>m and 1-4*h0<M<l<k
    assert Q(".25")>3*d*d
    U = upper((n,126,ceil(n*k),ceil(n*l),4919,4944,94,400))

    def stop(x,u,y,v):
        live = (1-x)*(1-y)+k*retreat(x,u,l)+l*retreat(y,v,k)
        r = max(0,d*d-b*b*(1-y*y))
        return d*(M/4+(u*u/4+b*b*v*v)/2)-r*root(r)/3-a*a*max(0,1-l-live)**2/4

    fee = Q(".01275")
    prove_cells(stop,fee)
    W = (1-a/2)/4-a*b*m/2+fee
    assert 4*U<W<Q(1,3)
    bound = Q(up(c**4*U+E*c**3*W+(1-c**4-4*E*c**3)/12))
    assert bound<Q(".043727")<BLO
    print("one-root",up(W),"all-order",up(bound),"gap >=",BLO-bound)


def witnesses():
    h,q,w,z = map(Q,(".2401",".4405",".065",".002"))
    for p,bit,group in product(map(Q,(".4999",".5001")), (0,1), (0,1)):
        x,d,y,u = map(Q,[(".014",".19",".022",".325"),(".024",".24",".012",".314")][group])
        a = 1-p-bit*Q(".0002")
        b = 1-a
        r = ((a-x-y)*p+x*d+y*u-h)/(p-q)-z
        high = a-x-y-r-z
        f = h/b+z*(1-q/b)
        low = f-z*(b-q)/w
        assert min(r,high)>0 and a0<a<a1 and 0<b-q<w
        assert 0<d<Q(".55")*b<u<Q(".416")<Q(".44")<q<low<f<p<=b
        assert 2*d<b and Q(".012")<x and x+y>Q(".035")
        assert (x<=Q(".015"))==(not group)
        assert 1-low/a<cap and d>b/4
        assert high*p+(r+z)*q+x*d+y*u==w*low+(b-w)*f==h
        sig = h-high*p*p-(r+z)*q*q-x*d*d-y*u*u-w*low*low-(b-w)*f*f
        I = h*(1-p/b)
        D = p*(1-p-h/b)
        assert bool(I)==bool(bit) and 0<D<Q(1,64) and 0<=I<min(D/2,(1-p)*D,(1-p)**2/4)
        assert Q(".007576368")<sig<Q(".007636368")
        if not group:
            assert d<Q(".44")*Q(".497")
        print(("L" if p<Q(".5") else "H")+str(bit)+"L","extreme mass",x,
              "sigma",sig,"pivot I",I,"column cap",1-low/a)


if __name__=="__main__":
    main()
