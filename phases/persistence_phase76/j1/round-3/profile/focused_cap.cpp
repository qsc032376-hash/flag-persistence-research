// Exact upper bound on a weighted internal score minus the fill debit.
// All radii, degrees and state rewards use scale S.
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
struct Config {
    const char* label;
    I k, d, m, wa, wb, target;
};
constexpr Config cases[] = {
    {"focused",195000,31300,40000,S,S,191480},
    {"core",160000,18000,25000,S,S,186000},
    {"cut",150000,30000,32000,832010,1202160,210900},
};

constexpr int T = 1600, F = 100;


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
    State(int p,I K) {
        x=root(S*S*p/T);
        I d=x*x-K*K;
        I z=x*x-2*S*K+K*K;
        if (!x) fee=0;
        else if (z <= 0) {
            fee=up(S*(S+root(S*S-x*x)+1),x)-S;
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

// Return the smallest upper from the eight separate maximizations.
I active_upper(const State& A,const State& B,I K,I D) {
    I ans=S;
    for(int i : {0,1}) for(int j : {0,1}) {
        I plain=0, holes=0;
        for (const auto& a : A.vertices) for (const auto& b : B.vertices) {
            I u=i ? a.enlarged_size : a.default_size;
            I v=j ? b.enlarged_size : b.default_size;
            I base=u*v+K*((i?0:a.weak)+(j?0:b.weak));
            plain=max(plain,base);
            holes=max(holes,base+K*((i?a.strong:a.active)+(j?b.strong:b.active))-D*S);
        }
        ans=min(ans,up(min(plain,holes),S));
    }
    return ans;
}

bool run(const Config& c) {
    I K=c.k, D=c.d, M=c.m;
    assert(K<=S/5 && M%F==0);
    I divisor=gcd(M,S*F);
    I height=S*F/divisor, width=M/divisor;

    vector<State> sides;
    for (int p=0;p<=T;p++) sides.emplace_back(p,K);
    vector<array<I,F+1>> best(T+1);
    constexpr I bad=-1000000000000000LL;
    // Order blocks by their starts. At i,j,f starts at least
    // i-1, j-1, f-1 complete blocks of those respective kinds have passed.
    for (int i=0;i<=T;i++) for(int j=0;j<=T;j++) {
        const auto &a=sides[max(0,i-1)], &b=sides[max(0,j-1)];
        I cap=active_upper(a,b,K,D);
        I prod=(S-a.x)*(S-b.x);
        I rate=a.fee+b.fee;
        for (int f=0;f<=F;f++) {
            I m=M-(M/F)*max(0,f-1);
            I live=min(cap,up(prod+m*rate,S));
            I debit=max(I(0),S-M-live);
            I next=bad;
            if (i) next=max(next,best[j][f]+height*up(c.wa*live,S));
            if (j) next=max(next,best[j-1][f]+height*up(c.wb*live,S));
            if (f) next=max(next,best[j][f-1]-width*2*T*debit);
            if (i+j+f==0) next=0;
            assert(next > bad/2);
            best[j][f]=next;
        }
    }
    I denom=2*T*height*S;
    cout << c.label << " (scale " << S << ") k=" << K << ", D=" << D << ", M=" << M
         << ", weights " << c.wa << " " << c.wb << ", blocks " << T << " " << T << " " << F << "\n";
    cout << "weighted upper " << best[T][F] << "/" << denom << "\n";
    I ceiling=up(best[T][F]*100,denom/S);
    cout << "ceiling in 1e-8 units " << ceiling << "\n";
    cout << "margin to target in 1e-8 units " << c.target*100-ceiling << "\n";
    return ceiling<c.target*100;
}
int main(int argc, char**) {
    bool ok=true;
    if (argc==1) for (const auto& c : cases) ok=run(c) && ok;
    for (I d=0;d<=60000;d+=5000) {
        Config c{"joint",160000,d,d+5000,argc==1 ? S : 800000,argc==1 ? S : 1250000,300000};
        ok=run(c) && ok;
    }
    return ok ? 0 : 1;
}
