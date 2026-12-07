// Independent verifier of the positive LII bins. All counts scale by 10^9.
// Input consists of lower time, lower live density, upper defect and upper cut size.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>

using Int = std::int64_t;
using Wide = __int128;
constexpr Int R = 1000000000;
constexpr Int budget = 10000000;
struct Interval { Int lo, hi; };
struct Box { Interval a, x, y; };
struct Query { Int t, live, defect, q; };

Int floor_pos(Wide a, Wide b) {
    assert(a >= 0 && b > 0);
    return static_cast<Int>(a / b);
}
Int ceil_div(Wide a, Wide b) {
    assert(b > 0);
    return static_cast<Int>(a > 0 ? (a + b - 1) / b : a / b);
}
Int prod_hi(Int a, Int b) { return ceil_div(Wide(a) * b, R); }
Int ratio_hi(Int a, Int b) { return ceil_div(Wide(a) * R, b); }

// Four items suffice. Evaluate the dual at the greedy threshold, retaining
// exact numerators until the final comparison. Array entries are (weight,cap).
Wide allocate(std::array<std::pair<Int,Int>,4> items, Int available) {
    std::sort(items.rbegin(), items.rend());
    Wide result = 0;
    for (auto [weight, cap] : items) {
        if (weight <= 0 || available == 0) break;
        const Int take = std::min(available, cap);
        result += Wide(weight) * take;
        available -= take;
    }
    return result;
}

bool certify_box(Query q, Box b, Int defect, Int min_product, int depth, Int &seen) {
    if (++seen > budget || depth > 42) return false;
    const auto [al, au] = b.a;
    const auto [xl, xu] = b.x;
    b.y.hi = std::min(b.y.hi, xu); // x >= y by symmetry
    const auto [yl, yu] = b.y;
    const Wide maxxy = Wide(xu) * yu;
    if (xl > xu || yl > yu || xl + yl > R || maxxy < Wide(min_product)*R) return true;

    const Int r = au-xl, s = R-al-yl;
    const Int k = xu <= al
        ? floor_pos(Wide(al-xu)*R, yu) + floor_pos(Wide(R-al-yu)*R, xu)
        : floor_pos(Wide(std::max<Int>(0,R-xu-yu))*R, xu);
    const Int c = ratio_hi(xu,yl), cp = std::min(R,ratio_hi(yu,xl));
    const Int low_b = floor_pos(Wide(std::max<Int>(0,R-au-yu))*R, 2*xu);
    const Int high_b = ratio_hi(s,2*xl), ratio = ratio_hi(r,xl);
    const std::array<Int,4> caps = {prod_hi(xu,yu),prod_hi(r,yu),prod_hi(xu,s),prod_hi(r,s)};
    const Int mass = caps[0];
    // Twice R^2 times the real base - K L - t, using integer-scale inputs.
    const Wide offset = Wide(R)*R - Wide(xl)*xl - Wide(yl)*yl
                      - 2*Wide(k)*q.live - 2*Wide(R)*q.t;
    const Int th_cap = std::min<Int>(100*R,ceil_div(Wide(defect)*R*R,Wide(yu)*yu));
    auto bound = [&](Int c1, Int c2, Int c3, Int eta, Int theta) {
        std::array<std::pair<Int,Int>,4> items = {{
            {k-R-eta,caps[0]}, {c1+eta-theta,caps[1]},
            {c2+eta,caps[2]}, {c3+2*eta,caps[3]}
        }};
        const Wide area = allocate(items,defect);
        const Wide linear = offset + 2*area + 2*Wide(eta)*(mass-q.live);
        if (linear >= 0) return false;
        // ceil the positive tangent separately to keep intermediates small.
        const Wide tangent = Wide(theta)*yu;
        return -linear > ceil_div(tangent*tangent,Wide(R)*R);
    };

    for (Int tau : {0,4,3,2,1}) {
        const Int down = floor_pos(Wide(tau)*low_b,4), up = ceil_div(Wide(tau)*high_b,4);
        const Int c1 = std::max(k-R,ceil_div(k,2)+c-R-down);
        for (int model=0; model<(tau==0 ? 1 : 2); ++model) {
            const Int c2 = k+cp-R+(model==0 ? prod_hi(up,ratio) : up);
            const Int c3 = ceil_div(3*Wide(k),2)-R+(model==0 ? 0 : up);
            const Int balance = mass<q.live ? std::clamp<Int>(std::max(c1,c2)-c3,0,100*R) : 0;
            for (Int multiple : {0,1,2,4,8}) {
                if (multiple && !balance) break;
                const Int eta = std::min<Int>(100*R,multiple*balance);
                const Int theta = std::clamp<Int>(c1+eta-std::max({Int(0),k-R-eta,c2+eta,c3+2*eta}),0,th_cap);
                if (bound(c1,c2,c3,eta,theta) || (theta && bound(c1,c2,c3,eta,0)))
                    return true;
            }
        }
    }
    auto &split = (xu-xl >= yu-yl) ? b.x : b.y;
    const Int mid = (split.lo+split.hi)/2;
    if (mid == split.lo) return false;
    Box left=b;
    ((xu-xl>=yu-yl) ? left.x : left.y).hi=mid;
    split.lo=mid;
    return certify_box(q,left,defect,min_product,depth+1,seen)
        && certify_box(q,b,defect,min_product,depth+1,seen);
}

int main() {
    Query q;
    while (std::cin >> q.t >> q.live >> q.defect >> q.q) {
        // Bounds used in the proof of representability of all intermediates.
        if (q.q < R/2 || q.q > 590000000 || q.live <= 21000000 ||
            q.live > R/4 || q.defect < 0 || q.defect >= 9000000 ||
            q.t < 0 || q.t > R/2) return 2;
        Int seen=0;
        bool proved=true;
        for (int j=0; j<64 && proved; ++j) {
            auto cut = [&](int i) { return R-q.q+(2*q.q-R)*i/64; };
            const Interval a{cut(j),cut(j+1)};
            const Int distance=std::max({Int(0),R/2-a.hi,a.lo-R/2});
            const Int defect=q.defect-floor_pos(Wide(distance)*distance,R);
            if (defect<0) continue;
            const Int min_product=q.live-2*defect;
            const Interval x{floor_pos(Wide(min_product)*R,R-a.lo),a.hi};
            const Interval y{floor_pos(Wide(min_product)*R,a.hi),R-a.lo};
            proved=certify_box(q,{a,x,y},defect,min_product,0,seen);
        }
        std::cout << proved << ' ' << seen << std::endl;
    }
}
