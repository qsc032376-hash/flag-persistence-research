"""H62. Closed-cell bounds, independent incoming/outgoing propagation and tilt tests."""
from bisect import bisect_left
from fractions import Fraction as Q
from itertools import accumulate
from math import ceil, floor
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"round-11"))
import focus11 as prior
from focus11 import change

# Keep the inherited price tables. The signed tilt is charged to the whole
# pooled comparison, including both the splitting and inversion debits.
def forward_source():
    s=prior.forward_source()
    s=change(s, "nested,ll cutoff):i(i)", "nested,ll cutoff,ll cv):i(i)")
    s=change(s, "n,nested,cutoff),B0", "n,nested,cutoff,squared),B0")
    s=change(s, "ea,n,nested,cutoff);", "ea,n,nested,cutoff,squared);")
    s=change(s, "sort(pts.begin(),pts.end());", """
        if(cv<2)pts.push_back(min(l,2*k>n?114LL:9LL));
        sort(pts.begin(),pts.end());""")
    s=change(s, "ll r=i*i<=2*n*d", """
            if(cv<2 && 2*k>n && last>=114)h=min(h,9LL);
            if(cv<2 && 2*l>n && last>=9)h=min(h,114LL);
            ll r=i*i<=2*n*d""")
    # Unordered active width alpha is rounded up to h/n. The fraction
    # with internal degree <= d/n is at most the height below.
    s=change(s,"    ll price(ll w,", """
    ll active(ll h)const {
        ll sum=0;
        for(ll j=0;j<(ll)ret.size();++j){
            ll jump=ret[j][1]-(j+1<(ll)ret.size()?ret[j+1][1]:0);
            if(!jump)continue;
            ll d=ret[j][0],height=S*h;
            if(i>d){
                ll disc=i*i-2*h*d+d*d;
                height=disc>0 ? S*(h-d)-root(wide(S)*S*disc)
                               : S*h-S*max(0LL,i*i-h*d)/(h-d);
            }
            sum+=height*jump;
        }
        return sum;
    }
    ll price(ll w,""")
    s=change(s, "wide debit(ll i,ll j,ll a,ll b,ll n)", "wide debit(ll i,ll j,ll A,ll B,ll n)")
    s=change(s, "16*b*b*j*p*p+3*p*max(0LL,3*b*b*n*n-16*a*a*u*(n-u))",
             "wide(16)*B*j*p*p+3*p*max(0LL,3*B*n*n-16*A*u*(n-u))")
    s=change(s, "48*max(0LL,b*b*z*(n-z)-a*a*u*(n-u))",
             "48*max(0LL,B*z*(n-z)-A*u*(n-u))")
    s=change(s, "return q*S;", "return q*S/48;")
    s=change(s,"wide dx=debit(i,j,A,b,n),dy=debit(j,i,B,a,n);", """
        // One invocation per profile and orientation. Memoize active
        // costs for all lower widths at each installed radius.
        auto cost=[&](const Layer &X,ll i,ll v,int side){
            static ll table[2][400][400];
            static bool done[2][400];
            ll* dest=table[side][i];
            if(!done[side][i]){
                done[side][i]=true;
                for(ll h=i;h<=n;++h){
                    ll inc=X.active(h), extra=max(0LL,h-i-2)*S;
                    for(ll w=0;w<n;++w)dest[w]=max(dest[w],inc-extra*w);
                }
            }
            return dest[v];
        };
        if(squared!=1)fixed=min({fixed,P+cost(B0,j,U,1),Q+cost(A0,i,V,0)});
        ll AA=squared>=2 ? B : A;
        ll bb=squared>=2 ? B : b;
        ll aa=squared>=2 ? B : a;
        ll ax=(48-tilt)*AA*AA, bx=(48+tilt)*B*B;
        ll az=(48-tilt)*aa*aa, bz=(48+tilt)*bb*bb;
        wide dx=debit(i,j,ax,bz,n),dy=debit(j,i,bx,az,n);""")
    s=change(s,"48*A*A*(i+1),xm=48*a*a*i,yp=48*B*B*(j+1),ym=48*b*b*j",
              "ax*(i+1),xm=az*i,yp=bx*(j+1),ym=bz*j")
    s=change(s,"if (squared){","if (squared==3){")
    s=change(s,"dist[h]=(i<stop && j>stop)?", """
                    bool out=squared==3 ? (i<160 && j>160) : squared<2 ? false :
                             tilt ? (i<180 && j>120) :
                             ((i<120 && j>180) || (j<120 && i>180));
                    dist[h]=out?""")
    return change(s,"while(cin>>d.n", "if(cin>>d.n")


def reverse_source():
    s=prior.reverse_source()
    s=change(s, "Z debit(Int i, Int j, Int alpha, Int beta)", "Z debit(Int i, Int j, Int A0, Int B0)")
    s=change(s,"Z(16)*j*beta*beta*r*r","Z(16)*j*B0*r*r")
    s=change(s,"beta*beta*z*(n-z)-alpha*alpha*q*(n-q)", "B0*z*(n-z)-A0*q*(n-q)")
    s=change(s,"return S*ans;", "return S*ans/48;")
    s=change(s,"Int total=0, narrow=0, t1=0, t2=0;", """
            static bool done[2][400];
            static Int envelope[2][400][400];
            const int side=cap*2>n;
            Int *row=envelope[side][idx];
            vector<pair<Int,Int>> heights;
            Int total=0, narrow=0, t1=0, t2=0;""")
    s=change(s,"if(next==height) continue;", """
                if(squared<2){
                    if(side && t>=114) next=min(next,9LL);
                    if(!side && t>=9) next=min(next,114LL);
                }
                if(next==height) continue;
                heights.emplace_back(height-next,t);""")
    s=change(s,"return array<Int,4>{total,narrow,rem<0?inf:t1,half<0?inf:t2};", """
            if(!done[side][idx] && squared!=1){
                // Evaluate the support-height curve first, then take
                // each width's maximum over this finite list.
                vector<Int> curve;
                for(Int h=n;h>=idx;--h){
                    Int val=0;
                    for(auto [jump,cut]:heights) {
                        Int top=h*S;
                        if(idx>cut){
                            Int disc=(h-cut)*(h-cut)+idx*idx-h*h;
                            if(disc<=0)top=ceiling(Z(S)*((h-cut)*h-max(0LL,idx*idx-h*cut)),h-cut);
                            else {
                                Z target=Z(disc)*S*S;
                                Int lo=Int(sqrt((long double)target));
                                while (Z(lo)*lo>target)--lo;
                                while (Z(lo+1)*(lo+1)<=target)++lo;
                                assert(Z(lo)*lo<=target && Z(lo+1)*(lo+1)>target);
                                top=(h-cut)*S-lo;
                            }
                        }
                        val+=top*jump;
                    }
                    curve.push_back(val);
                }
                for(Int w=0;w<n;++w){
                    Int m=0;
                    for(Int t=0;t<=(n-idx);++t)
                        m=max(m,curve[t]-S*w*max(0LL,n-t-idx-2));
                    row[w]=m;
                }
                done[side][idx]=true;
            }
            return array<Int,5>{total,narrow,rem<0?inf:t1,half<0?inf:t2,squared==1?inf:row[free]};""")
    s=change(s,"const Z dx=debit(i,j,A,G-A), dy=debit(j,i,G-a,a);", """
        fixed=min({fixed,p+Y[4],q+X[4]});
        auto weight = [&](Int original, bool left) -> Int{
            Int side=squared>=2?G-a:original;
            return (left?48-tilt:48+tilt)*side*side;
        };
        const Z dx=debit(i,j,weight(A,true),weight(G-A,false));
        const Z dy=debit(j,i,weight(G-a,false),weight(a,true));""")
    s=change(s,"Int p1, Z loss)", "Int p1, Z loss, bool left)")
    s=change(s,"Z(m+1)*p1*p1 : Z(m)*p0*p0", "Z(m+1)*weight(p1,left) : Z(m)*weight(p0,left)")
    s=change(s,"(48*value*E-loss)", "(value*E-loss)")
    s=change(s,"charge(i,a,A,dx);", "charge(i,a,A,dx,true);")
    s=change(s,"charge(j,G-A,G-a,dy);", "charge(j,G-A,G-a,dy,false);")
    s=change(s,"if (squared) {", "if (squared==3) {")
    s=change(s,"future[idx]=(i<stop && j>stop)?", """
                    bool ok=true;
                    if(squared==2){
                        ok=tilt ? (i>=180 || j<=120)
                                : (max(i,j)<=180 || min(i,j)>=120);
                    }else if(squared==3) ok=(i>=160 || j<=160);
                    future[idx]=!ok?""")
    return change(s,"while (cin>>s.n","if (cin>>s.n")


def pooled(tilt):
    # Upper sum of max priorities using left endpoints and mass .5004.
    # Two representations via search and a layer integral in priority.
    n=65536
    p=[max(i,3*n//4)*(n-max(i,3*n//4)) for i in range(n)]
    left=[(48-tilt)*r for r in p]
    right=[(48+tilt)*r for r in reversed(p)]
    sums=list(accumulate(right,initial=0))
    total=0
    for a in left:
        k=bisect_left(right,a)
        total+=a*k+sums[-1]-sums[k]
    check=0
    k=0
    for a in reversed(left):
        while k<n and right[k]<=a:
            k+=1
        check+=a*k
    k=0
    for b in right:
        while k<n and left[n-1-k]<b:
            k+=1
        check+=b*k
    assert total==check
    return Q(total,48*n**4)*Q('.5004')**2


def run(folder):
    builds=[]
    for name,src in (("forward",forward_source()),("reverse",reverse_source())):
        file=Path(folder)/(name+".cpp")
        file.write_text(change(src, "n<=512", "n==400"))
        binary=file.with_suffix("")
        subprocess.run(["g++","-std=c++17","-O3","-fsanitize=signed-integer-overflow",
                        "-fno-sanitize-recover=all",str(file),"-o",str(binary)],check=True)
        builds.append(binary)
    a,b,d,M=map(Q,(".4996",".5004",".0394",".0415"))
    B=Q(".04372729")
    assert prior.f.BLO>B and a+b==1
    n=400
    center=Q(0)
    tilted=[]
    for tag,mode,tilt,tr in [('U',0,0,False),('U',0,0,True),
                             ('control-U',1,0,False),
                             ('center',2,0,False),('left',2,6,False),('right',2,6,True),
                             ('control-V',3,4,False)]:
        spec=(".800 .400 .025 .0175 .0325 .080 .49 .0075 .033" if mode<2 else
              ".800 .420 .030 .020 .035 .090 .49 .0125 .036")
        k,l,k0,l0,X,Y,cut,extra,rho=map(Q,spec.split())
        assert k+k0<1 and l<Q(".5") and k>Q(".5")
        assert 0<extra<X<rho*a/b and k0<cut<k
        assert Q(9,n)<Y and l0<Q(114,n)<l
        I=(b*X)**2/4
        H=Q(".24007")-I
        assert 1-Q(".24013")/(a*b)>d and 1-4*H<M
        assert I<Q(".5")-2*H and I<a*a*Q(".30")**2/2
        lam=Q(tilt,48)
        caps=(k,l,k0,l0,X,Y)
        if tr:
            caps=(l,k,l0,k0,Y,X)
        K,L,U,V,ea,eb=(ceil(n*z) for z in caps)
        pay=floor(415*(1-(1+2*lam)*rho))
        args=[n,n//4,K,L,4996,5000,394,415,U,V,ea,eb,pay,ceil(n*extra),ceil(n*cut),mode,tilt,0]
        given=" ".join(map(str,args))+"\n"
        results=[list(map(int,subprocess.check_output([exe],input=given,text=True).split()))
                 for exe in builds]
        value,den=results[0]
        assert den==48*n**4*10**12*10**7*(n//4)**2 and 20*den < 2**121
        assert results[1]==[value]
        psi=Q(value,den)
        fee=(1+2*lam)*I*(Q('.5')-2*H-I/2)
        base=prior.f.profile(4996) if mode<2 else Q(1,32)
        bonus=pooled(tilt) if mode==2 else Q(0)
        net=base-(a*b*d)**2/2+max(a*b*(psi+bonus),(psi+bonus)/4)+fee
        top=Q(prior.f.up(net))
        print(tag,int(tr),*args,"psi",psi,"priority",bonus,"fee",fee,"upper",prior.f.up(top),flush=True)
        if tag=="U":
            assert top<Q(".043718")<B
        elif tag.startswith("control"):
            assert top>prior.f.BLO
        elif tag=="center":
            center=top
            assert top<Q(".043721")
        else:
            tilted.append(top)
            assert (1-Q(".0016")*lam)*(B-Q(".000001"))-top>lam*Q(".0004")
    tau=Q(".0008")
    gain=(tau*Q(".0004")-Q(1,8)*(6*(b*tau)**2+4*(b*tau)**3+(b*tau)**4))/(1+b*tau)**4
    assert Q("1e-6")>gain>Q("1.9e-7")
    print("V derivative above .0004, gain lower",gain)
    cutoff=Q(".04372535")
    assert len(tilted)==2 and 0<center<cutoff
    delta=8*((1-Q(".0016")/8)*cutoff-max(tilted))
    assert delta>0
    sep=min(delta**2/(2*cutoff),prior.f.BLO-cutoff)
    assert sep>Q("1.94e-6")
    print("V centered entropy separation lower",sep)
    print("PASS H62 U all-order, V global, seven integer grid pairs including two controls")


if __name__=="__main__":
    with TemporaryDirectory() as folder:
        run(folder)
