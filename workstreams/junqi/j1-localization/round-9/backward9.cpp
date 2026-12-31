// Independent, reverse-direction propagation. Checked signed arithmetic.
// Input columns n F k l a A d D mode, in the units described in PROOF_DEPENDENCIES.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <string>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
using Z = __int128;
using Int = long long;
constexpr Int S = 10000000, G = 10000, inf = 100000000000000000LL;
constexpr Z bottom = -(Z(1)<<125);
string str(Z n) {
    if (n<0) return "-" + str(-n);
    if (n<10) return string(1, char(48+n));
    return str(n/10) + char(48+n%10);
}
Int ceiling(Z x, Z y) {
    assert(x>=0 && y>0);
    const Z q = (x+y-1)/y;
    assert(q<inf);
    return Int(q);
}
struct Input {
    Int n, F, k, l, a, A, d, D, mode;
    Int trim(Int i, Int m) const {
        if (!i) return inf;
        Int disc = i*i + (n-m)*(n-m) - n*n;
        if (disc<=0) return ceiling(S*(2*n-i), i);
        Z r = Z(S)*S*disc;
        Int w = Int(sqrt((long double)r));
        while (Z(w)*w>r) --w;
        while (Z(w+1)*(w+1)<=r) ++w;
        assert(Z(w)*w<=r && r<Z(w+1)*(w+1));
        return ceiling(S*(i-m)-w,m);
    }
    static Int price(Int i, Int cap, Int opp, Int width) {
        if (i>opp && width*(i-opp)>=cap*(i+opp)) return 0;
        if (width<=cap) return inf;
        if (width<2*cap) {
            Int left = width-cap;
            return ceiling(S*(left*left+cap*cap), 2*left*cap);
        }
        return ceiling(S*max(0LL,opp*width-i*(width-2*cap)),opp*width);
    }
    Z debit(Int i, Int j, Int alpha, Int beta) const {
        Int pool = 3*n/4;
        Int q = max(i,pool), r = max(pool-j-1,0LL);
        Z ans = Z(16)*j*beta*beta*r*r;
        for (Int t=j+2;t<=n;++t) {
            Int z = max(pool,t);
            ans += 48*max(0LL,beta*beta*z*(n-z)-alpha*alpha*q*(n-q));
        }
        return S*ans;
    }
    using Cell = array<Z,3>;
    void rates(Cell *out, Int i, Int j) const {
        const Int u=n-i-1, v=n-j-1, M=G*F*F;
        Int x=trim(i,l), y=trim(j,k);
        Int r=min((i+1)*S,i?l*x:S), s=min((j+1)*S,j?k*y:S);
        Int p=r*min(k,v+1), q=s*min(l,u+1);
        Int cost=ceiling(S*D*n*n,G);
        Int dead=0, joint=0;
        auto add = [&](Int m, Int b, Int w, Int penalty) {
            Int base=S*m*b-penalty;
            dead=max(dead,base);
            joint=max(joint,min(base+S*w,base+S*m));
        };
        add(n-2*k,i,v,0); add(n-2*l,j,u,0);
        add(n-k,i,v,k*r); add(n-l,j,u,l*s);
        add(n,i,v,k*r+cost); add(n,j,u,l*s+cost);
        Int fixed = min({
            S*(n*n-u*v)-S*d*n*n/G-joint,
            (u+1)*s+(v+1)*r+ceiling(Z(r)*s,S),
            p+l*s+S*max(0LL,l-u)*(v+1),
            q+k*r+S*max(0LL,k-v)*(u+1)});
        Int low = S*(G*(n*n-(u+1)*(v+1))-D*n*n)/G-1;
        Int g=price(j,l,k,u), h=price(i,k,l,v);
        Int f=min({x+y,x+g,y+h,price(i,2*k,l,v)+price(j,2*l,k,u)});
        const Z dx=debit(i,j,A,G-A), dy=debit(j,i,G-a,a);
        const bool padded = mode>=3;
        Int fill=padded?D:d;
        if (mode==2 || (mode==4 && k*2>=n)) fill=19*fill/20;
        for (Int w=1;w<=F;++w) {
            Int rem=D*w*w*n*n, E=fixed;
            if (f<inf) E=min(E,ceiling(Z(f)*rem,M));
            if (g<inf) E=min(E,p+ceiling(Z(g)*rem,M));
            if (h<inf) E=min(E,q+ceiling(Z(h)*rem,M));
            if (padded && u>2*l) E=min(E,p+ceiling(Z(l)*S*rem,(u-l)*M));
            if (padded && v>2*k) E=min(E,q+ceiling(Z(k)*S*rem,(v-k)*M));
            auto &rate = out[F-w];
            rate[2] = -Z(48)*n*n*(G-a)*a*fill*max(dead,low-E)*(2*w-1);
            if (mode==1) E+=ceiling(Z(6)*S*D*D*w*w*w*w*n*n,Z(5)*M*M);
            auto charge = [&](Int m, Int p0, Int p1, Z loss) {
                Z value = E>=0 ? Z(m+1)*p1*p1 : Z(m)*p0*p0;
                return (48*value*E-loss)*M;
            };
            rate[0]=charge(i,a,A,dx);
            rate[1]=charge(j,G-A,G-a,dy);
        }
    }
    Z solve() const {
        assert(n%4==0 && n>=4 && n<=512 && F>=1 && F<=160);
        assert(0<k && k<n && 0<l && l<n && 4300<a && a<=A && A<=5000);
        assert(0<=d && d<=D && D<=1000 && 1<=mode && mode<=4);
        vector<Cell> before(n*F), after(n*F);
        vector<Z> future((n+1)*(F+1));
        // At i, future holds both the next i-plane and the processed
        // portion of the present plane. Pull the best outgoing slope.
        for (Int i=n;i>=0;--i) {
            if (i) for(Int j=0;j<n;++j) rates(&before[j*F],i-1,j);
            for (Int j=n;j>=0;--j) {
                for (Int t=F;t>=0;--t) {
                    Int idx=j*(F+1)+t;
                    Z best=bottom;
                    if(i==n && j==n && t==F) best=0;
                    if (i<n) {
                        Z m=bottom;
                        for (Int r=max(0LL,j-1);r<=min(n-1,j);++r)
                            for (Int s=max(0LL,t-1);s<=min(F-1,t);++s)
                                m=max(m,after[r*F+s][0]);
                        best=max(best,m+future[idx]);
                    }
                    if (j<n) {
                        Z m=bottom;
                        for (Int s=max(0LL,t-1);s<=min(F-1,t);++s) {
                            if (i) m=max(m,before[j*F+s][1]);
                            if (i<n) m=max(m,after[j*F+s][1]);
                        }
                        best=max(best,m+future[idx+F+1]);
                    }
                    if (t<F) {
                        Z m=bottom;
                        for (Int r=max(0LL,j-1);r<=min(n-1,j);++r) {
                            if (i) m=max(m,before[r*F+t][2]);
                            if (i<n) m=max(m,after[r*F+t][2]);
                        }
                        best=max(best,m+future[idx+1]);
                    }
                    assert(bottom<best && best<-bottom);
                    future[idx]=best;
                }
            }
            before.swap(after);
        }
        return future.front();
    }
};
int main() {
    Input s;
    while (cin>>s.n>>s.F>>s.k>>s.l>>s.a>>s.A>>s.d>>s.D>>s.mode)
        cout<<str(s.solve())<<endl;
}
