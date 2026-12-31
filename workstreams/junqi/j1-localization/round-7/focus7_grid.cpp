// Signed supersolution with ordinary caps. Exact integer arithmetic only.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <string>
#ifdef NDEBUG
#error "enable assertions"
#endif
using namespace std;
using ll = long long;
using wide = __int128;
const ll S=10000000, G=10000, INF=100000000000000000LL;
string decimal(wide x) {
    if (x<0) return "-"+decimal(-x);
    return (x<10 ? "" : decimal(x/10))+char('0'+x%10);
}
ll up(wide x, ll y) {
    assert(y>0 && x>=0 && (x+y-1)/y<INF);
    return (x+y-1)/y;
}
ll root(wide x) {
    assert(x>=0);
    ll lo=0, hi=S*513;
    while(hi-lo>1) {
        ll m=(lo+hi)/2;
        if(wide(m)*m<=x) lo=m;
        else hi=m;
    }
    assert(wide(lo)*lo<=x && wide(lo+1)*(lo+1)>x);
    return lo;
}
ll trim(ll i,ll m,ll n) {
    if(!i) return INF;
    ll d=i*i-2*m*n+m*m;
    if(d<=0) return up(S*(2*n-i),i);
    return up((i-m)*S-root(wide(S)*S*d),m);
}
ll strip(ll i,ll k,ll l,ll v,ll r=1) {
    if(i>l && r*k*(i+l)<=v*(i-l)) return 0;
    if(2*r*k<=v) return up(S*max(0LL,v*l-i*(v-2*r*k)),v*l);
    if(v>r*k) return up(S*((v-r*k)*(v-r*k)+(r*k)*(r*k)),2*(v-r*k)*r*k);
    return INF;
}
wide debit(ll i,ll j,ll a,ll b,ll n) {
    ll p=max(0LL,3*n/4-j-1);
    ll u=max(3*n/4,i);
    wide q=16*b*b*j*p*p+3*p*max(0LL,3*b*b*n*n-16*a*a*u*(n-u));
    for(ll z=max(3*n/4,j+1)+1;z<=n;++z)
        q+=48*max(0LL,b*b*z*(n-z)-a*a*u*(n-u));
    return q*S;
}
using cell=array<wide,3>;
using row=vector<cell>;
struct Domain {
    ll n,F,k,l,a,A,d,D;
    wide denominator() const {return 48*wide(n)*n*n*n*G*G*G*S*F*F;}
    void fill(row &r0, ll i,ll j) const {
        const ll b=G-A, B=G-a, U=n-i-1,V=n-j-1;
        ll x=trim(i,l,n),y=trim(j,k,n);
        ll r=i?min((i+1)*S,l*x):S;
        ll s=j?min((j+1)*S,k*y):S;
        ll g=strip(j,l,k,U),h=strip(i,k,l,V);
        ll f=min({x+y,y+h,x+g,strip(i,k,l,V,2)+strip(j,l,k,U,2)});
        ll loss=up(S*n*n*D,G);
        ll W=max({0LL,S*(n-2*k)*i,S*(n-2*l)*j,S*(n-k)*i-k*r,S*(n-l)*j-l*s,
                  S*n*i-loss-k*r,S*n*j-loss-l*s});
        ll low=S*((G-D)*n*n-G*(n-i)*(n-j))/G-1;
        ll base=up(S*(G-d)*n*n,G)-S*U*V;
        ll high=base-max({S*((n-2*k)*i+min(V,n-2*k)),S*((n-2*l)*j+min(U,n-2*l)),
                          S*((n-k)*i+min(V,n-k))-k*r,S*((n-l)*j+min(U,n-l))-l*s,
                          S*(n*i+V)-k*r-loss,S*(n*j+U)-l*s-loss});
        ll P=min(k,V+1)*r,Q=min(l,U+1)*s;
        ll fixed=min({high,P+l*s+S*max(0LL,l-U)*(V+1),Q+k*r+S*max(0LL,k-V)*(U+1),
                      (U+1)*s+(V+1)*r+up(wide(r)*s,S)});
        wide dx=debit(i,j,A,b,n),dy=debit(j,i,B,a,n);
        ll xp=48*A*A*(i+1),xm=48*a*a*i,yp=48*B*B*(j+1),ym=48*b*b*j;
        ll span=G*F*F;
        wide mul=48*wide(n)*n*a*B*d;
        for(ll t=0;t<F;++t) {
            ll M=(F-t)*(F-t)*D*n*n;
            ll E=fixed;
            if(f<INF) E=min(E,up(wide(f)*M,span));
            if(g<INF) E=min(E,P+up(wide(g)*M,span));
            if(h<INF) E=min(E,Q+up(wide(h)*M,span));
            r0[j*F+t]={((E>=0?xp:xm)*wide(E)-dx)*span,((E>=0?yp:ym)*wide(E)-dy)*span,
                        -mul*(2*(F-t)-1)*max(W,low-E)};
        }
    }
    wide run() const {
        assert(4<=n && n<=512 && n%4==0 && 1<=F && F<=160);
        assert(0<k && k<n/2 && 0<l && l<n/2);
        assert(4300<a && a<=A && A<=5000);
        assert(0<=d && d<=D && D<=1000 && n*D<=G*min(k,l));
        const ll stride=F+1;
        row prev(n*F),cur(n*F);
        vector<wide> old((n+1)*stride),dist(old.size());
        for(ll i=0;i<=n;++i) {
            if(i<n) for(ll j=0;j<n;++j) fill(cur,i,j);
            else cur=prev;
            if(!i) prev=cur;
            for(ll j=0;j<=n;++j) {
                ll u=max(0LL,j-1)*F,v=min(n-1,j)*F;
                for(ll t=0;t<=F;++t) {
                    ll lo=max(0LL,t-1),hi=min(F-1,t),h=j*stride+t;
                    wide b=-(wide(1)<<125);
                    if(i)b=old[h]+max({prev[u+lo][0],prev[u+hi][0],prev[v+lo][0],prev[v+hi][0]});
                    if(j)b=max(b,dist[h-stride]+max({prev[(j-1)*F+lo][1],prev[(j-1)*F+hi][1],
                                                     cur[(j-1)*F+lo][1],cur[(j-1)*F+hi][1]}));
                    if(t)b=max(b,dist[h-1]+max({prev[u+t-1][2],prev[v+t-1][2],
                                                cur[u+t-1][2],cur[v+t-1][2]}));
                    dist[h]=i+j+t?b:0;
                }
            }
            swap(old,dist);
            swap(prev,cur);
        }
        return old.back();
    }
};
int main(){
    Domain d;
    while(cin>>d.n>>d.F>>d.k>>d.l>>d.a>>d.A>>d.d>>d.D)
        cout<<decimal(d.run())<<" "<<decimal(d.denominator())<<endl;
}
