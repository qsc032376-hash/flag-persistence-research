"""H63. Six retained ceilings, pair of exact propagations and Python checks."""
from contextlib import ExitStack
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"round-10"))
from focus10 import forward_source, reverse_source, grid, oracle, profile, up, BLO

F = Q
lo, hi = F(".014"), F(".021")
theta, high, cap = F(".288"), F(".485"), F(".501")
aspect, fill = F(".478"), F(".027")
U = F(".043517")
ends = (4780, 4860, 4930, 5000)


def arithmetic():
    s = F(".080")
    assert (high-s)/(1-s) > F(".4")
    assert theta-s > 1-2*high+s
    # Aggregate form. Up to .002 extra medium mass after low tags.
    h0, eta = F(".24007"), F(".002")
    for d in (lo,lo+eta,hi):
        r = h0 - F(".24")*d - (high-F(".24"))*min(d-lo,eta)
        c = 1-d
        assert r > max(cap*c*aspect,(1-fill)*c*c/4)
    # Chosen table entries need only these last two lower bounds.
    v = F("1.30")
    assert v > (1+(v-1)*hi)**4
    gap = ((v-(1+(v-1)*hi)**4)*BLO - (v-1)*(1-hi)**4*U)/v
    assert U<BLO and gap>F("1.02e-5")
    print("H63 denominator-adjusted gap",gap)


def ceilings():
    with TemporaryDirectory() as tmp, ExitStack() as stack:
        def build(name,source):
            cpp=Path(tmp)/(name+".cpp")
            cpp.write_text(source)
            exe=cpp.with_suffix("")
            subprocess.run(["g++","-std=c++17","-O3","-fsanitize=signed-integer-overflow",
                            "-fno-sanitize-recover=all",str(cpp),"-o",str(exe)],check=True)
            return stack.enter_context(subprocess.Popen([str(exe)],stdin=subprocess.PIPE,
                                                        stdout=subprocess.PIPE,text=True))
        f=build("forward",forward_source())
        r=build("backward",reverse_source())
        slow=oracle()
        best=0
        for a,A in zip(ends,ends[1:]):
            for d1,d2 in [(high,theta),(theta,high)]:
                for n in (48,80,280):
                    # Monotone in total removed mass, round all caps upward.
                    k=max(fill,1-(d1-hi)/((1-Q(a,10000))*(1-hi)))
                    l=max(fill,1-(d2-hi)/(Q(A,10000)*(1-hi)))
                    K,L=ceil(n*k),ceil(n*l)
                    assert max(K,L)*2<n and n*270<=10000*min(K,L)
                    args=(n,n//4,K,L,a,A,0,270,K,L,n,n,270)
                    psi=grid(f,args)
                    print(*args,file=r.stdin,flush=True)
                    assert psi==Q(int(r.stdout.readline()),48*n**4*10**19*(n//4)**2)
                    if n<280:
                        assert psi==slow(args)
                        continue
                    z=Q(a,10000)*(1-Q(a,10000))
                    top=Q(up(profile(a)+max(z*psi,psi/4)))
                    assert top<U
                    best=max(top,best)
                    print("cell",*args,"psi",psi,"upper",up(top),flush=True)
        for proc in (f,r):
            proc.stdin.close()
            assert proc.wait()==0
        print("PASS 6 retained ceilings, both directions, 12 small Python checks, max",up(best))


if __name__=="__main__":
    arithmetic()
    ceilings()
