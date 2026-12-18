// Junqi's two-cap proof, adapted from e6-final/asymmetric/verify.cpp
// at 493f3c09b895a5b62d545f48b1582b6080b1e2f4. Both caps now vary.
// At every node verify all directed predecessor inequalities.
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
constexpr int T=800, F=80, H=25*F;
static_assert(M%F==0);
struct Case { I K,L,aspect; };
constexpr Case nodes[] = {
    {240000,130000,4650},{240000,130000,5000},{240000,130000,5400},
    {400000,100000,4890},{400000,100000,5100},{400000,100000,5400},
    {160000,160000,4541},{160000,160000,4770},{160000,160000,5000}
};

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

// Use the 36 fixed active support inequalities of the proof.
I active_upper(const State& A,const State& B,I K,I L) {
    I ans=S;
    for(int i : {0,1}) for(int j : {0,1}) {
        array<I,9> mid{};
        for (const auto& a : A.vertices) for (const auto& b : B.vertices) {
            I u=i ? a.enlarged_size : a.default_size;
            I v=j ? b.enlarged_size : b.default_size;
            I base=u*v+K*(i?0:a.weak)+L*(j?0:b.weak);
            I err=K*(i?a.strong:a.active)+L*(j?b.strong:b.active)-D*S;
            for(int l=0;l<=8;l++) mid[l]=max(mid[l],8*base+l*err);
        }
        for(auto q:mid) ans=min(ans,up(q,8*S));
    }
    return ans;
}


// Unit of each entry is 1/(2 T H S), where a normalized fill step has mass 1/H.
// The array is streamed in coordinate order. A predecessor entry is retained
// until the last directed difference requiring it has been checked.
void check(Case c) {
    const I K=c.K, L=c.L;
    assert(K<=400000 && L<=160000 && K>0 && L>0);
    I wa=up(S*c.aspect,10000-c.aspect), wb=up(S*(10000-c.aspect),c.aspect);
    vector<State> rows,cols;
    for (int p=0;p<=T;p++) {
        rows.emplace_back(p,L);
        cols.emplace_back(p,K);
    }
    constexpr I absent=-1000000000000000LL;
    vector<vector<I>> table(T+1,vector<I>(F+1,absent));
    for (int i=0;i<=T;i++) for (int j=0;j<=T;j++) {
        const auto &a=rows[max(0,i-1)], &b=cols[max(0,j-1)];
        I cap=min(S-D,active_upper(a,b,K,L));
        I product=(S-a.x)*(S-b.x), rate=a.fee+b.fee;
        I col_price=0, row_price=0;
        for (I q : {1,2,3,4,5,6,7,8,9,10,12,16,20,24,32,40,48,60}) {
            if (L*(q+1)*(q+1)<=2*q*(S-a.x)) col_price=up(S,q);
            if (K*(q+1)*(q+1)<=2*q*(S-b.x)) row_price=up(S,q);
        }
        if (col_price) rate=min(rate,max(a.fee,col_price));
        if (row_price) rate=min(rate,max(b.fee,row_price));
        I col_fixed=col_price ? max(I(0),a.fee-col_price)*up(L*(S-b.x),S) : 0;
        I row_fixed=row_price ? max(I(0),b.fee-row_price)*up(K*(S-a.x),S) : 0;
        for (int f=0;f<=F;f++) {
            I m=M-(M/F)*max(0,f-1);
            I live=min({cap,up(product+m*rate,S),
                        S-a.x+up(m*a.fee,S), S-b.x+up(m*b.fee,S)});
            if (col_price) live=min(live,up(product+col_price*m+col_fixed,S));
            if (row_price) live=min(live,up(product+row_price*m+row_fixed,S));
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
    cout<<K<<' '<<L<<' '<<c.aspect<<' '<<table[T][F]<<'/'<<2*T*H*S<<'\n';
}
int main() {
    for (auto c:nodes) check(c);
}
