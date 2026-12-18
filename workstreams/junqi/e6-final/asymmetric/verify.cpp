// Integer potential verifier. Each of the three directed inequalities applies
// at every labelled state giving those counters. No order is constructed.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using I = int64_t;
constexpr I S=1000000;
constexpr I L=40000, M=40000; // column omission cap and total omission cap
struct Case {
    I row_cap, lower, aspect, internal;
    int T,F;
    I variance=0; // row variance ceiling in units S when used
};
// aspect is the numerator of the row mass over 10000.
constexpr Case nodes[] = {
    {400000,31300,4541,0,880,80},
    {500000,31300,4650,0,880,80},
    {500000,31300,4800,0,880,80},
    {550000,31300,5000,0,880,80},
    {700000,31300,5000,0,880,80},
    {700000,31300,5200,0,880,80},
    {700000,31300,5400,0,880,80},
    {700000,31300,5459,0,880,80},
    {1000000,36000,5000,0,1280,100},
    {1000000,36000,5150,0,880,80},
    {1000000,36000,5300,0,880,80},
    {1000000,39480,5000,40000,1700,160},
    {1000000,34700,5300,0,880,80,9800},
    {1000000,34700,5350,0,880,80,9800},
    {1000000,33200,5350,0,880,80,7300},
    {1000000,33200,5400,0,880,80,7300},
    {1000000,32300,5400,0,880,80,4200},
    {1000000,32300,5430,0,880,80,4200},
    {1000000,31600,5430,0,880,80,2200},
    {1000000,31600,5450,0,880,80,2200},
    {1000000,31300,5450,0,880,80,700},
    {1000000,31300,5459,0,880,80,700},
    {1000000,31300,4541,0,880,80,64},
    {1000000,31300,4542,0,880,80,64},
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
    State(int p,int T,I K) {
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
I active_upper(const State& A,const State& B,I K,I D) {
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
    I K=c.row_cap, D=c.lower;
    int T=c.T, F=c.F;
    assert(K<=S && M%F==0);
    I wa=up(S*c.aspect,10000-c.aspect), wb=up(S*(10000-c.aspect),c.aspect);
    I H=25*F;
    vector<State> rows,cols;
    for (int p=0;p<=T;p++) {
        rows.emplace_back(p,T,L);
        cols.emplace_back(p,T,K);
    }
    constexpr I absent=-1000000000000000LL;
    vector<vector<I>> table(T+1,vector<I>(F+1,absent));
    for (int i=0;i<=T;i++) for (int j=0;j<=T;j++) {
        const auto &a=rows[max(0,i-1)], &b=cols[max(0,j-1)];
        I cap=active_upper(a,b,K,D);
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
        I tail=S;
        if (c.variance) {
            I step=10000, k0=M+root(25*c.variance*S)+1;
            tail=0;
            for (I p=S-b.x; p>0; p-=step) {
                I e=0, k=p>k0 ? up(c.variance*S*S,(p-M)*(p-M)) : L;
                I d=a.x*a.x-2*k*S;
                if (k<L && d>0)
                    e=min(p*(k+root(d+k*k))/S, (p-k0)*d/(2*S*(L-k)));
                tail=max(tail,p-e+up(144*min(S-b.x,S-b.x-p+step),1000));
            }
        }
        for (int f=0;f<=F;f++) {
            I m=M-(M/F)*max(0,f-1);
            I live=min({cap,up(product+m*rate,S),
                        S-a.x+up(m*a.fee,S), S-b.x+up(m*b.fee,S)});
            if (col_price) live=min(live,up(product+col_price*m+col_fixed,S));
            if (row_price) live=min(live,up(product+row_price*m+row_fixed,S));
            live=min(live,tail+up(m,5));
            I extra=up(c.internal*m,S);
            I debit=max(I(0),S-M-live)-extra;
            I needA=i ? table[j][f]+H*up(wa*(live+extra),S) : absent;
            I needB=j ? table[j-1][f]+H*up(wb*(live+extra),S) : absent;
            I needF=f ? table[j][f-1]-2*T*debit : absent;
            I phi=(i+j+f==0) ? 0 : max({needA,needB,needF});
            assert(phi>=needA && phi>=needB && phi>=needF);
            assert(-100000000000000LL<phi && phi<100000000000000LL);
            if (!i && !j) assert(phi>=0);
            table[j][f]=phi;
        }
    }
    cout<<K<<' '<<D<<' '<<c.aspect<<' '<<c.internal<<' '<<T<<' '<<F
        <<' '<<c.variance<<' '<<table[T][F]<<'/'<<2*T*H*S<<'\n';
}
int main() {
    for (auto c:nodes) check(c);
}
