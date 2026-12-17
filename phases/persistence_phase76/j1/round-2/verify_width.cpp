// J1 aspect-balanced width certificate. Adapted from Junqi's e5-profile/verify_profile.cpp
// at commit 7c808e7; step threshold now ZERO, width bound 1/4.
// c++ -O3 -std=c++17 -Wall -Wextra -pedantic verify_width.cpp -o /tmp/j1-width
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <vector>

namespace {
using I = std::int64_t;
constexpr I S = 1000, R = 2*S; // degree units 1/R, area units 1/R^2
constexpr I m = 40, t0 = 0, k0 = 500;
constexpr I max_h = 960520, max_D = 39720;
constexpr I area_step = 4000;
constexpr std::array<I,15> den = {1,2,3,4,6,8,10,12,16,20,24,32,40,48,64};
constexpr I denominator = 2*R*R*R*R;
static_assert(t0==0 && k0*4==R && m*50==R && 3*area_step < m*k0);
static_assert(max_h*100000 == 24013*R*R && max_D*100000 == 993*R*R);

I ceil_div(I a, I b) {
    assert(a >= 0 && b > 0);
    return (a+b-1)/b;
}

I root(I a) {
    assert(a>=0);
    I k = static_cast<I>(std::sqrt(static_cast<double>(a)));
    while (k*k>a) --k;
    while ((k+1)*(k+1)<=a) ++k;
    assert(k*k<=a && a<(k+1)*(k+1));
    return k;
}

// Least possible dead-row mass at the indicated integral bound on d,
// rounded down. T is the squared A radius.
I least_dead(I T, I d) {
    return T<=2*S*d ? 0 : d+root(T-2*S*d+d*d);
}

I area_bound(I T, I V, I z, I dead_m) {
    I W=(S-dead_m)*std::min(V,ceil_div(z,m)); // hinge at d=m
    if (V*m>z) { // hinge at d=z/V
        I at_hinge=S*V;
        if (T*V>2*S*z) at_hinge-=z+root(T*V*V-2*S*z*V+z*z);
        W=std::max(W,at_hinge);
    }
    if (T<=2*S*m) // possible r=0
        W=std::max(W,S*V-std::max<I>(0,T*V-2*S*z)/(2*m));
    return W;
}

I step_bound(I T, I V, I dead_m, I dead_t) {
    I W=std::max((S-dead_t)*V,(S-dead_m)*std::min(V,k0));
    if (T<=2*S*m)
        W=std::max(W,S*V-std::max<I>(0,T-2*S*t0)*std::max<I>(0,V-k0)/(2*(m-t0)));
    return W;
}

using Row=std::array<I,S+1>;
using Table=std::vector<Row>;

// Bound live minus (11/5)y times missing on the stated slice of
// the largest remaining empty rectangle on inactive B columns.
void slice(Table &L, bool step, I lo, I hi, bool mixed) {
    const I holes=mixed ? R*R/100 : max_D;
    const I reserve=mixed ? R/5 : 0; // 0.04 times the price denominator 5R
    Row W;
    for (I i=0;i<=S;++i) {
        const I T=i*i, dead_m=least_dead(T,m), dead_t=least_dead(T,t0);
        assert(dead_t==i);
        for (I V=0;V<=S;++V) {
            W[V]=area_bound(T,V,hi,dead_m);
            if (step) W[V]=std::min(W[V],step_bound(T,V,dead_m,dead_t));
            assert(W[V]>=0 && W[V]<=S*V);
        }
        Row bound;
        I best=0;
        for (I v=0;v<=S;++v) {
            best=std::max(best,W[v]+m*(S-v+1));
            bound[v]=std::min(max_h,best);
        }
        for (I d:den) {
            const I c=ceil_div(m*(d+1)*(d+1),2*d);
            best=0;
            for (I v=0;v<=S;++v) {
                best=std::max(best,W[v]-c*v);
                const I j=S-v;
                const I price=std::max<I>(0,11*j-reserve);
                const I fee=ceil_div(holes*std::max<I>(0,5*R-price*d),5*R*d);
                bound[v]=std::min(bound[v],best+c*(v+1)+fee);
            }
        }
        for (I v=0;v<=S;++v) {
            const I j=S-v;
            const I price=std::max<I>(0,11*j-reserve);
            const I extra=ceil_div(holes*std::max<I>(0,reserve-11*j),5*R);
            L[i][j]=std::max(L[i][j],bound[v]+extra-(price*lo)/(5*R));
        }
    }
}

I verify(bool step, bool mixed) {
    Table L(S+1);
    for (auto &row:L) row.fill(std::numeric_limits<I>::min());
    if (step) {
        slice(L,true,0,area_step,mixed);
        slice(L,true,area_step,2*area_step,mixed);
        slice(L,true,2*area_step,3*area_step,mixed);
        slice(L,true,3*area_step,m*k0,mixed);
    } else {
        for (I j=0;j<4;++j) slice(L,false,j*2000,(j+1)*2000,mixed);
    }
    Row score{};
    for (I i=0;i<=S;++i) for (I j=0;j<=S;++j) {
        if (!i && !j) continue;
        const I l=L[std::max<I>(0,i-1)][std::max<I>(0,j-1)];
        assert(0<=l && l<=max_h+1600);
        const I horizontal=i ? score[j]+l*(2*i-1) : -1;
        const I vertical=j ? score[j-1]+l*(2*j-1) : -1;
        score[j]=std::max(horizontal,vertical);
    }
    const I fills=mixed ? (R*R/100)*(R*R/100)/25 : 0;
    const I num=score[S]+S*S*S*S-(S*S-max_h)*(S*S-max_h)+fills;
    if (mixed) std::cout << "with internal originals, ";
    std::cout << (step ? "step" : "area") << "  " << num << "/" << denominator << '\n';
    assert(num*100000<4370*denominator);
    return num;
}
} // namespace

int main() {
    const auto step=verify(true,false);
    if (step!=1397400425507LL) return 1;
    const auto mixed_step=verify(true,true);
    if (mixed_step!=1397781101547LL) return 1;
}
