"""H58. Proof reader for D, E, F, G, P and the first-hit stationarity test T."""
from contextlib import ExitStack
from fractions import Fraction as Q
from math import ceil, floor
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round-10"))
import focus10 as f
from focus10 import change

if not __debug__:
    raise RuntimeError("assertions required")


def forward_source():
    s = f.forward_source()
    for old, new in (("4*k==3*n", "2*k>n"), ("4*l==3*n", "2*l>n"),
                     ("(n+399)/400", "nested")):
        assert s.count(old)==(3 if new=="nested" else 2)
        s = s.replace(old,new)
    assert s.count("(61*n+99)/100")==3
    s = s.replace("(61*n+99)/100","cutoff")
    s = change(s, "ll eA,ll eB,ll n):i(i)", "ll eA,ll eB,ll n,ll nested,ll cutoff):i(i)")
    s = change(s, "ea,eb,n),B0(j,l,k,lb,ka,eb,ea,n)",
               "ea,eb,n,nested,cutoff),B0(j,l,k,lb,ka,eb,ea,n,nested,cutoff)")
    s = change(s, "4*k<=3*n && 0<l && 4*l<=3*n", "k<n && 0<l && l<n")
    s = change(s, "ea,eb,pay;", "ea,eb,pay,nested,cutoff,squared,tilt,stop;")
    s = change(s, ">>d.pay)", ">>d.pay>>d.nested>>d.cutoff>>d.squared>>d.tilt>>d.stop)")
    s = change(s, "dist[h]=i+j+t?b:0;",
               "dist[h]=(i<stop && j>stop)?-(wide(1)<<124):(i+j+t?b:0);")
    return change(s, "-mul*(2*(F-t)-1)*max(W,low-E)};", """-mul*(2*(F-t)-1)*max(W,low-E)};
            if (squared){
                assert(B==5004);
                ll L=max(0LL,min(E+S*(n-i)*(n-j),up(S*(G-d)*n*n,G)-W));
                r0[j*F+t][0]=(48-tilt)*B*B*(2*i+1)/2*wide(L)*span;
                r0[j*F+t][1]=(48+tilt)*B*B*(2*j+1)/2*wide(L)*span;
            }""")


def reverse_source():
    s = f.reverse_source()
    s = change(s, "pay, mode=3;", "pay, nested, cutoff, squared, tilt, stop, mode=3;")
    s = change(s, ">>s.pay)", ">>s.pay>>s.nested>>s.cutoff>>s.squared>>s.tilt>>s.stop)")
    s = change(s, "cap==3*(n/4) && 400*t>=n", "2*cap>n && t>=nested")
    s = change(s, "ceiling(61*n,100)", "cutoff")
    s = change(s, "100*t>=61*n", "t>=cutoff")
    s = change(s, "opp==3*(n/4)", "2*opp>n")
    s = change(s, "ceiling(n,400)", "nested")
    s = change(s, "future[idx]=best;", "future[idx]=(i<stop && j>stop)?-(Z(1)<<124):best;")
    return change(s, "rate[1]=charge(j,G-A,G-a,dy);", """rate[1]=charge(j,G-A,G-a,dy);
            if (squared) {
                Int live=E+S*(u+1)*(v+1);
                live=min(live,S*n*n-S*n*n*d/G-dead);
                Z step=Z(max(0LL,live))*(G-a)*(G-a)*M/2;
                rate[0]=(48-tilt)*step*(2*i+1);
                rate[1]=(48+tilt)*step*(2*j+1);
            }""")


# relative caps k,l,k0,l0,eA,eB, extra mass above cutoff, odd routing
D = ".800 .286 .025 .019 .032 .086 .005 .033"
E = ".800 .285 .025 .018 .028 .085 .011 .029"
F = ".800 .285 .025 .018 .028 .085 .0125 .029"
Gchart = ".7825 .285 .025 .0175 .0275 .085 .015 .028"
P = ".425 .425 .015 .026 .065 .038 0 0"
T = ".970 .300 .025 .020 .035 .090 .015 .036"


def certify(readers, name, spec, n, transpose=False, tilt=0, stop=0):
    k,l,k0,l0,ea,eb,extra,rho = map(Q, spec.split())
    a, b, d, mean = map(Q, ".4996 .5004 .0394 .0415".split())
    assert k+k0<1 and l<Q(".5") and a+b==1
    if k>Q(".5"):
        assert ea*b<rho*a and k>Q(".61") and 0<extra<ea
        I = (b*ea)**2/4
    else:
        assert k<Q(".5") and rho==extra==0
        I = Q(0)
    H0 = Q(".24007")-I
    assert 1-Q(".24013")/(a*b)>d and 1-4*H0<mean
    assert I<Q(".5")-2*H0 and I<a*a*Q(".4")**2/2
    assert n%4==0 and 0<=stop<=n and 0<=tilt<48
    assert (not tilt or 5*stop==2*n) and n<=400
    lam = Q(tilt,48)
    values = k,l,k0,l0,ea,eb
    if transpose:
        values = l,k,l0,k0,eb,ea
    K,L,U,V,X,Y = (ceil(n*v) for v in values)
    assert 0<K<n and 0<L<n and (max(K,L)*2>n)==bool(extra)
    assert 2*min(K,L)<n
    pay = floor(415*(1-(1+2*lam)*rho))
    cutoff = ceil(n*Q(".48" if name=="G" else ".49" if name in ("E","F") else ".61"))
    absolute = name not in ("D","E","F","G")
    args = (n,n//4,K,L,4996,5000,394,415,U,V,X,Y,pay,ceil(n*extra),cutoff,int(absolute),tilt,stop)
    forward, backward = readers
    for sp in readers:
        print(*args,file=sp.stdin,flush=True)
    value,den = map(int,forward.stdout.readline().split())
    assert den==48*n**4*10**12*10**7*(n//4)**2
    assert 20*den < 2**121
    assert value==int(backward.stdout.readline())
    psi = Q(value,den)
    base = Q(1,32) if absolute else f.profile(4996)
    raw = base-(a*b*d)**2/2+max(a*b*psi,psi/4)
    fee = (1+2*lam)*I*(Q(".5")-2*H0-I/2)
    top = Q(f.up(raw+fee))
    print(name, "transposed", int(transpose), *args,
          "psi", psi, "raw", raw, "fee", fee, "upper", f.up(top), flush=True)
    if name=="T":
        assert top<Q(".043644")
        # A stationary optimizer is impossible, uniformly over all orders.
        B, pad, gamma = map(Q, ".04372729 .000001 .0008".split())
        assert f.BLO>B and (1-Q(".0016")*lam)*(B-pad)-top>lam*gamma
        tau = Q(".001")
        gap = (tau*gamma-Q(1,8)*(6*(b*tau)**2+4*(b*tau)**3+(b*tau)**4))/(1+b*tau)**4
        print("derivative >", gamma, "C minus score >", min(gap,pad))
        assert min(gap,pad)>Q(".00000060")
    elif name=="control":
        assert raw>Q(".0439")
    else:
        target = Q(dict(D=".043682911168199",E=".043691290210101",F=".043715949367314",G=".043662369228060",P=".043515525194751")[name])
        assert top<=target<f.BLO


if __name__=="__main__":
    with TemporaryDirectory() as folder, ExitStack() as stack:
        def build(name, src):
            exe = Path(folder)/name
            cpp = exe.with_suffix(".cpp")
            cpp.write_text(src)
            subprocess.run(["g++","-std=c++17","-O3","-fsanitize=signed-integer-overflow",
                            "-fno-sanitize-recover=all",str(cpp),"-o",str(exe)],check=True)
            return stack.enter_context(subprocess.Popen([str(exe)], stdin=subprocess.PIPE,
                                                        stdout=subprocess.PIPE, text=True))

        readers = build("forward",forward_source()), build("reverse",reverse_source())
        for trans in (False,True):
            certify(readers,"T",T,400,trans,4,160)
        certify(readers,"control",T,400,False,0,160)
        certify(readers,"P",P,300)
        for trans in (False,True):
            certify(readers,"D",D,360,trans)
            certify(readers,"E",E,360,trans)
            certify(readers,"F",F,400,trans)
            certify(readers,"G",Gchart,400,trans)
        for sp in readers:
            sp.stdin.close()
            assert sp.wait()==0
    print("PASS H58. Twelve forward/reverse pairs. T excludes global attainment. D, E, F, G and P bound all orders.")
