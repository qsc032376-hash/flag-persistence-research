"""H53. Layered, shared, signed strip bounds in two opposing propagations."""
from contextlib import ExitStack
from math import ceil, floor
from itertools import product
from pathlib import Path
import inspect
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
R9 = HERE.parent / "round-9"
sys.path.insert(0, str(R9))
import tail9
from tail9 import change, grid, profile, up, Q, BLO, G, joint8
from five_class_certificate import data, bill

if not __debug__:
    raise RuntimeError("assertions required")

# Names in the proof. All six relative bounds are inclusive.
PROFILES = dict(A=(200, ".525 .10 .18 .04 .065 .13", ".043663"),
                B=(300, ".625 .30 .025 .020 .035 .090", ".043708"),
                C=(360, ".750 .286 .025 .019 .032 .086", ".043648"))


DISCOUNTED = dict(A=".043591272772100", B=".043689613490472", C=".043634553458249")


def forward_source():
    src = change(tail9.checker_source(), "n,F,k,l,a,A,d,D;", "n,F,k,l,a,A,d,D,ka,lb,ea,eb,pay;")
    src = change(src, "n*a*B*D;", "n*a*B*pay;")
    src = change(src, ">>d.d>>d.D)", ">>d.d>>d.D>>d.ka >>d.lb>>d.ea>>d.eb>>d.pay)")
    src = change(src, "struct Domain {", """
struct Layer {
    vector<array<ll,3>> ret;
    ll i;
    Layer(ll i,ll k,ll l,ll k0,ll l0,ll eA,ll eB,ll n):i(i){
        vector<ll> pts={min(l,l0),min(l,eA),l};
        if(4*k==3*n)pts.push_back(min(l,(n+399)/400));
        if(4*l==3*n)pts.push_back(min(l,(61*n+99)/100));
        sort(pts.begin(),pts.end());
        ll last=0;
        for(ll d:pts) if(d>last){
            ll h=min({k,last>=l0?eB:k,last>=eA?k0:k});
            if(4*k==3*n && last>=(n+399)/400)h=min(h,(61*n+99)/100);
            if(4*l==3*n && last>=(61*n+99)/100)h=min(h,(n+399)/400);
            ll r=i*i<=2*n*d-d*d? S*(i+1)-S*max(0LL,i*i-n*d)/(n-d)
                                : S*(i-d)-root(wide(S)*S*(i*i-2*n*d+d*d));
            ret.push_back({d,h,r});
            last=d;
        }
    }
    ll price(ll w,ll v,ll den)const {
        ll q=0,spent=0;
        for(ll j=0;j<(ll)ret.size();++j){
           ll h=min(w,ret[j][1])-(j+1<(ll)ret.size()?min(w,ret[j+1][1]):0);
           q+=h*ret[j][2];
           spent+=h*den;
        }
        if(!den)return q;
        if(spent>v)return INF;
        for(ll j=0;j<(ll)ret.size();++j){
           ll h=min(w,ret[j][1])-(j+1<(ll)ret.size()?min(w,ret[j+1][1]):0);
           ll d=ret[j][0];
           if(i>d && (v-spent)*(i-d)>=den*h*2*d){
               spent+=up(den*h*2*d,i-d);
               q-=h*ret[j][2];
           }
        }
        return q;
    }
};
struct Domain {""")
    return change(src, "wide dx=debit", """Layer A0(i,k,l,ka,lb,ea,eb,n),B0(j,l,k,lb,ka,eb,ea,n);
        ll AC=A0.price(n,0,0), BC=B0.price(n,0,0);
        P=min(P,A0.price(V+1,0,0)); Q=min(Q,B0.price(U+1,0,0));
        W=max({W,S*n*i-loss-AC,S*n*j-loss-BC});
        fixed=min({fixed,base+loss-max(S*(n*i+V)-AC,S*(n*j+U)-BC),
                   P+BC,Q+AC,P+B0.price(n,U,1),Q+A0.price(n,V,1),
                   A0.price(n,V,2)+B0.price(n,U,2)});
        wide dx=debit""")


def reverse_source():
    # Recompute layer heights by stepping through all integer thresholds.
    # Collect the successive drops where a stronger cap first applies.
    src = change((R9 / "backward9.cpp").read_text(), "d, D, mode;", "d, D, ka, lb, ea, eb, pay, mode=3;")
    src = change(src, "Int fill=padded?D:d;", "Int fill=padded?pay:d;")
    src = change(src, ">>s.D>>s.mode)", ">>s.D>>s.ka >>s.lb>>s.ea>>s.eb>>s.pay)")
    return change(src, "const Z dx=debit", """
        auto bounds=[&](Int idx, Int cap, Int opp, Int sm, Int os, Int own,
                        Int other, Int free) {
            Int height=cap, rem=free-cap, half=free-2*cap;
            Int total=0, narrow=0, t1=0, t2=0;
            for(Int t=1;t<=opp;++t) {
                Int next=t==opp ? 0 : cap;
                if(t>=os) next=min(next,other);
                if(t>=own) next=min(next,sm);
                if(cap==3*(n/4) && 400*t>=n) next=min(next,ceiling(61*n,100));
                if(opp==3*(n/4) && 100*t>=61*n) next=min(next,ceiling(n,400));
                if(next==height) continue;
                Int jump=height-next;
                Int disc=(n-t)*(n-t)+idx*idx-n*n;
                Int value;
                if (disc>0) {
                    Z rad=Z(S)*S*disc;
                    Int w=Int(sqrt((long double)rad));
                    while (Z(w)*w>rad) --w;
                    while (Z(w+1)*(w+1)<=rad) ++w;
                    assert(Z(w)*w<=rad && Z(w+1)*(w+1)>rad);
                    value=(idx-t)*S-w;
                } else {
                    value=ceiling(Z(S)*((idx+1)*(n-t)-max(0LL,idx*idx-n*t)),n-t);
                }
                assert(0<=value && value<=S*n);
                total+=jump*value;
                narrow+=max(0LL,min(free+1,height)-next)*value;
                auto trade=[&](Int den, Int &left) {
                    Int fee=(idx>t)?ceiling(den*jump*2*t,idx-t):inf;
                    if (fee>left) return value*jump;
                    left-=fee;
                    return 0LL;
                };
                t1+=trade(1,rem);
                t2+=trade(2,half);
                height=next;
            }
            return array<Int,4>{total,narrow,rem<0?inf:t1,half<0?inf:t2};
        };
        auto X=bounds(i,k,l,ka,lb,ea,eb,v), Y=bounds(j,l,k,lb,ka,eb,ea,u);
        p=min(p,X[1]); q=min(q,Y[1]);
        add(n,i,v,X[0]+cost); add(n,j,u,Y[0]+cost);
        fixed=min({fixed,S*(n*n-u*v)-S*d*n*n/G-joint,p+Y[0],q+X[0],
                   p+Y[2],q+X[2],X[3]+Y[3]});
        const Z dx=debit""")


def additional_layer(i,k,l,smallA,smallB,EA,EB,n):
    if 4*max(k,l)!=3*n:
        return data(i,k,l,smallA,smallB,EA,EB,n)
    # Independent lower envelope of permissible degree/height rectangles.
    from five_class_certificate import sret
    pairs = [(0,k), (smallB,EB), (EA,smallA), (l,0)]
    pairs += [(ceil(n*Q(".0025")),ceil(n*Q(".61"))) if k>l
              else (ceil(n*Q(".61")),ceil(n*Q(".0025")))]
    def height(d):
        return min(v for t,v in pairs if d>t)
    ret = [(d,height(d),sret(i,d,n)) for d in sorted({d for d,h in pairs})
           if 0<d<=l and height(d)>height(d+1)]
    def cost(v):
        return sum((min(h,v)-min(v,height(t+1)))*m for t,h,m in ret)
    return ret,cost


def oracle():
    src = change(inspect.getsource(joint8.audit), "*d*(2*w-1)", "*pay*(2*w-1)")
    src = change(src, "a,A,d,D = args", "a,A,d,D,ka,lb,ea,eb,pay = args")
    src = change(src, "low = S*", """rr,ra = data(i,k,l,ka,lb,ea,eb,n)
        ss,rb = data(j,l,k,lb,ka,eb,ea,n)
        p,q = min(p,ra(v+1)),min(q,rb(u+1))
        dead = max(dead,S*n*i-cost-ra(n),S*n*j-cost-rb(n))
        H = min(H, S*(n*n-u*v)-S*n*n*d//G+cost-max(S*(n*i+v)-ra(n),S*(n*j+u)-rb(n)),
                p+rb(n),q+ra(n),p+bill(ss,j,n,u,1),q+bill(rr,i,n,v,1),
                bill(ss,j,n,u,2)+bill(rr,i,n,v,2))
        low = S*""")
    src = change(src, "E = H", """E = H
            if u>2*l:
                E = min(E, p+(l*S*M+(u-l)*span-1)//((u-l)*span))
            if v>2*k:
                E = min(E, q+(k*S*M+(v-k)*span-1)//((v-k)*span))""")
    env = dict(vars(joint8), data=additional_layer, bill=bill)
    exec(src, env)
    return env["audit"]


def grids():
    slow = oracle()
    with TemporaryDirectory() as folder, ExitStack() as stack:
        def build(name, src):
            exe = Path(folder) / name
            cpp = exe.with_suffix(".cpp")
            cpp.write_text(src)
            subprocess.run(["g++","-std=c++17","-O3","-fsanitize=signed-integer-overflow",
                            "-fno-sanitize-recover=all",str(cpp),"-o",str(exe)],check=True)
            return stack.enter_context(subprocess.Popen([str(exe)],stdin=subprocess.PIPE,
                                                       stdout=subprocess.PIPE,text=True))
        forward = build("forward",forward_source())
        reverse = build("reverse",reverse_source())
        for name,(end,pars,goal) in PROFILES.items():
            for n in (24,44,end):
                k,l,ka,lb,ea,eb = [ceil(n*Q(x)) for x in pars.split()]
                assert 0<ka<=k<=3*n//4 and 0<lb<=l<n//2 and 0<ea<=n and 0<eb<=n
                assert (4*k==3*n)==(name=="C") and 4*l!=3*n
                rho = Q({"A":".066","B":".036","C":".033"}[name])
                orientations = ((k,l,ka,lb,ea,eb),(l,k,lb,ka,eb,ea))
                for sides, reserve in product(orientations,(Q(0),rho)):
                    args = (n,n//4,*sides[:2],4996,5000,394,415,*sides[2:],floor(415*(1-reserve)))
                    psi = grid(forward,args)
                    print(*args,file=reverse.stdin,flush=True)
                    back = int(reverse.stdout.readline())
                    assert psi == Q(back,48*n**4*G**3*10**7*(n//4)**2)
                    if n<end or "--full" in sys.argv:
                        assert slow(args)==psi
                    if n<end:
                        continue
                    z = Q(".4996")*Q(".5004")
                    K,L,K0,L0,EA,EB = map(Q,pars.split())
                    assert L<Q(".5") and K+K0<1
                    I = (Q(".5004")*EA)**2/4
                    assert 1-Q(".24013")/z>Q(".0394") and 1-4*(Q(".24007")-I)<Q(".0415")
                    U = up(profile(4996)-(z*Q(".0394"))**2/2+max(z*psi,psi/4))
                    H0 = Q(".24007")-I
                    assert EA*Q(".5004")<rho*Q(".4996") and I<Q(".5")-2*H0
                    fee = I*(Q(".5")-2*H0-I/2) if reserve else I/2
                    answer = up(Q(U)+fee)
                    print(name,*args,"psi",psi,"profile upper",profile(4996),"reserve",reserve,"clock",U,
                          "fee",fee,"all",answer,"gap >=",BLO-Q(answer),flush=True)
                    assert Q(answer)<Q(goal)<BLO
                    if reserve:
                        assert Q(answer)<=Q(DISCOUNTED[name])
                    else:
                        unreserved = {"A":".043662000269542", "B":".043706966261236", "C":".043647868159130"}
                        proper = {"A":".043529757685042", "B":".043668623736736", "C":".043615816938650"}
                        assert Q(answer)<=Q(unreserved[name]) and Q(U)<=Q(proper[name])
        for sp in (forward,reverse):
            sp.stdin.close()
            assert sp.wait()==0
    print("PASS H53 layered strips, 12 full forward and reverse grids, 24 small Python cross-checks.")


if __name__ == "__main__":
    grids()
