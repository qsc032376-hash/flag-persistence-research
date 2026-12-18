// Verify a supplied potential. A two-bit pointer specifies an equality
// defining each value. Verify ALL four oriented inequalities, no path search.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>

using I = std::int64_t;
using Wide = __int128;
constexpr I n = 110, width = n+1;
constexpr I large = 426777, small = 73224, half = 500000;
constexpr I step = width*width;

// Upper numerator in units of (10^6 n)^(-2). The two inner differences
// are rounded down, separately from the two complementary factors.
I credit(I x, I y, I g, I d) {
    I u = large*(n-x), v = half*(n-y);
    I inner_a = (large-1)*std::max<I>(0, g-x);
    I inner_b = std::max<I>(0, (small-1)*n+(large-1)*d-half*y);
    return u*v-inner_a*inner_b;
}

void decimal(Wide x) {
    if (x >= 10) decimal(x/10);
    std::cout.put('0'+x%10);
}

int main() {
    std::ios::sync_with_stdio(false);
    std::vector<Wide> value(width*step);
    int remaining = 0, byte = 0;
    I checked = 0;
    for (I g=n; g>=0; --g)
    for (I d=n; d>=0; --d)
    for (I x=n; x>=0; --x)
    for (I y=n; y>=0; --y) {
        if (x+y+g+d == 4*n) continue;
        if (remaining == 0) {
            byte = std::cin.get();
            if (byte < 0) return 1;
            remaining = 8;
        }
        const int pointer = byte & 3;
        remaining -= 2;
        byte >>= 2;
        I prev[4] = {std::max<I>(0,g-1), std::max<I>(0,d-1),
                     std::max<I>(0,x-1), std::max<I>(0,y-1)};
        const I current[4] = {g,d,x,y};
        const I addr = d*step+x*width+y;
        const I shift[4] = {0,step,width,1};
        const I weight[4] = {2*small*large*n,2*small*large*n,
                             large*large*(2*x+1),half*half*(2*y+1)};
        auto right = [&](int a) {
            I old = prev[a];
            prev[a] = current[a];
            I upper = credit(prev[2],prev[3],prev[0],prev[1]);
            if (a >= 2 && !prev[0]) upper += small*small*n*n;
            prev[a] = old;
            return value[addr+shift[a]] + Wide(weight[a])*upper;
        };
        if (current[pointer] == n) return 2;
        Wide lhs = right(pointer);
        for (int a=0; a<4; ++a) if (current[a]<n) {
            if (lhs < right(a)) return 3;
            ++checked;
        }
        value[addr] = lhs;
    }
    if (byte || std::cin.get() != EOF) return 4;
    std::cout << checked << ' ';
    decimal(value[0]);
    std::cout << '\n';
}
