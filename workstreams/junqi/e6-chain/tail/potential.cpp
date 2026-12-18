// Two-tail fixed comparison. The support vertices and mesh check use
// the construction of ../../e6-next/paired/potential.cpp.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
using I = int64_t;
constexpr I S=1000000, D=31300, M=40000;
constexpr int T=700, F=80, H=25*F;
static_assert(M%F == 0);
struct Case{I K,L,K0,L0,J,E,aspect;};

I up(I a, I b) { assert(0 <= a && 0 < b); return (a+b-1)/b; }
I root(I n) {
    assert(n >= 0 && n <= S*S);
    I lo=0, hi=S+1;
    while (hi > lo+1) {
        I m=(lo+hi)/2;
        (m*m <= n ? lo : hi)=m;
    }
    return lo;
}

struct Vertex {
    I default_size, enlarged_size, weak, active, strong;
};
struct State {
    I x, fee;
    vector<Vertex> vertices;
    // The exact support coordinates satisfy a_lo <= active <= a_hi
    // and s_lo <= strong <= s_hi.
    void add(I a_lo, I a_hi, I s_lo, I s_hi) {
        assert(0 <= a_lo && a_lo <= a_hi && a_hi <= S);
        assert(0 <= s_lo && s_lo <= s_hi && s_hi <= a_hi);
        vertices.push_back({S-a_lo, S-s_lo, a_hi-s_lo, a_hi, s_hi});
    }
    // K is the opposite side's cap, bounding degrees at live vertices here.
    State(int p,I K) {
        x=root(S*S*p/T);
        I d=x*x-K*K;
        I z=x*x-2*S*K+K*K;
        if (!x) fee=0;
        else if (z <= 0) {
            fee=max(up(S*S,x),up(S*(S+root(S*S-x*x)+1),x)-S);
        } else {
            fee=up(S*(x-K-root(z)),K);
        }
        // Convex support reduction, including the strong-only line.
        add(x,x,x,x);
        add(S,S,S,S);
        if (x <= K) {
            add(x,x,0,0);
            add(S,S,0,0);
            return;
        }
        if (z > 0) {
            add(S,S,K+root(z),min(S,K+root(z)+1));
            return;
        }
        add(K+d/(2*K),K+up(d,2*K),K,K);
        if (2*d <= 3*K*(S-K))
            add(K+2*d/(3*K),K+up(2*d,3*K),K/3,up(K,3));
        if (d <= K*(S-K))
            add(K+d/K,K+up(d,K),0,0);
        I c=(S-K)*K*K;
        I lo=max({I(0),K-up(c,d),3*K-up(4*c,d)});
        I hi=max({I(0),K-c/d,3*K-4*c/d});
        add(S,S,lo,hi);
    }
};

// Exceptional row and column data are J,E. Opposite ordinary caps determine
// the strong thresholds. Query only affine products on the outer hull.
I active_upper(const State& A,const State& B,I K,I L,I K0,I L0,I J,I E) {
    I ans=S-D;
    for(int i : {0,1}) for(int j : {0,1}) {
        array<I,9> mid{};
        for(const auto& a:A.vertices) for(const auto& b:B.vertices) {
            I u=i?a.enlarged_size:a.default_size;
            I v=j?b.enlarged_size:b.default_size;
            I row=K*a.weak, col=L*b.weak;
            if (A.x>3*J && K>K0)
                row=K0*a.weak+(K-K0)*up(A.x*(a.active-A.x),A.x-2*J);
            if (B.x>3*E && L>L0)
                col=L0*b.weak+(L-L0)*up(B.x*(b.active-B.x),B.x-2*E);
            I base=u*v+E*a.strong+J*b.strong+(i?0:row)+(j?0:col);
            I err=K0*(i?a.strong:a.active)+(K-K0)*J+
                  L0*(j?b.strong:b.active)+(L-L0)*E-D*S;
            for(int l=0;l<=8;l++) mid[l]=max(mid[l],8*base+l*err);
        }
        for(auto q:mid) ans=min(ans,up(q,8*S));
    }
    return ans;
}

// Role of the first (row) side is to bound the inactive opposite rectangle.
struct Joint {
    I rate=0, fixed=0;
    I split=0, bonus=0;
    Joint(I x,I y,I a0,I a1,I L0,I L,I E){
        I c=0;
        if(E==0 || (y>2*E && (S-x)*(y-2*E)>=L*y)){
            for (I q : {1,2,3,4,5,6,7,8,9,10,12,16,20,24,32,40,48,60})
                if (L0*(q+1)*(q+1)<=2*q*(S-x)) c=up(S,q);
        }
        if(c) {
            rate=max(c,a0);
            fixed=max(I(0),a1-rate)*up(E*L,S);
            split=c;
            bonus=max(I(0),a0-c)*up((S-y)*L0,S)+max(I(0),a1-c)*up(E*L,S);
        }
    }
    I apply(I m,I val)const{
        if(!rate) return val;
        return min({val,rate*m+fixed,split*m+bonus});
    }
};

// Unit of each entry is 1/(2 T H S), where a normalized fill step has mass 1/H.
// The array is streamed in coordinate order. A predecessor entry is retained
// until the last directed difference requiring it has been checked.
void check(Case c) {
    const auto [K,L,K0,L0,J,E,aspect] = c;
    assert(0 < K0 && K0 <= K && K < S/2 && 0 < L0 && L0 <= L && L < S/2);
    assert(0 <= J && J <= S && 0 <= E && E <= S);
    assert(4541 <= aspect && aspect <= 5459);
    I wa=up(S*aspect,10000-aspect), wb=up(S*(10000-aspect),aspect);
    vector<State> rows,cols,rows0,cols0;
    for (int p=0;p<=T;p++) {
        rows.emplace_back(p,L);rows0.emplace_back(p,L0);
        cols.emplace_back(p,K);cols0.emplace_back(p,K0);
    }
    constexpr I absent=-1000000000000000LL;
    vector<vector<I>> table(T+1,vector<I>(F+1,absent));
    for (int i=0;i<=T;i++) for (int j=0;j<=T;j++) {
        const auto &a=rows[max(0,i-1)], &b=cols[max(0,j-1)];
        const auto &a0=rows0[max(0,i-1)], &b0=cols0[max(0,j-1)];
        I cap=active_upper(a,b,K,L,K,L,0,0);
        cap=min(cap,active_upper(a0,b0,K,L,K0,L0,J,E));
        I product=(S-a.x)*(S-b.x);
        Joint ca(a.x,b.x,a.fee,a.fee,L,L,0), cb(b.x,a.x,b.fee,b.fee,K,K,0);
        Joint ca0(a.x,b.x,a0.fee,a.fee,L0,L,E), cb0(b.x,a.x,b0.fee,b.fee,K0,K,J);
        I row_extra=max(I(0),a.fee-a0.fee)*up(L*E,S);
        I col_extra=max(I(0),b.fee-b0.fee)*up(K*J,S);
        for (int f=0;f<=F;f++) {
            I m=M-(M/F)*max(0,f-1);
            I rcost=min(a.fee*m,a0.fee*m+row_extra);
            I ccost=min(b.fee*m,b0.fee*m+col_extra);
            I cost=ca0.apply(m,cb0.apply(m,ca.apply(m,cb.apply(m,rcost+ccost))));
            I live=min({cap,up(product+cost,S),S-a.x+up(rcost,S),S-b.x+up(ccost,S)});
            assert(live>=0 && live<=S-D);
            I debit=max(I(0),S-M-live);
            I needA=i ? table[j][f]+H*up(wa*live,S) : absent;
            I needB=j ? table[j-1][f]+H*up(wb*live,S) : absent;
            I needF=f ? table[j][f-1]-2*T*debit : absent;
            I phi=(i+j+f==0) ? 0 : max({needA,needB,needF});
            assert(phi>=needA && phi>=needB && phi>=needF);
            assert(-100000000000000LL<phi && phi<100000000000000LL);
            if (!i && !j) assert(phi>=0);
            table[j][f]=phi;
        }
    }
    cout<<K<<' '<<L<<' '<<K0<<' '<<L0<<' '<<J<<' '<<E<<' '
        <<aspect<<' '<<table[T][F]<<'/'<<2*T*H*S<<'\n';
}

int main() {
    for(int p : {4640,4800,5000,5150}) check({250000,290000,250000,40000,0,19000,p});
    for(int p : {4850,5000,5050}) check({420000,255000,420000,40000,0,24000,p});
    for(int p : {5000,5100,5250}) check({400000,250000,400000,40000,0,5000,p});
    for(int p : {4541,4560,4700,5000}) check({250000,250000,40000,40000,10000,10000,p});
}
